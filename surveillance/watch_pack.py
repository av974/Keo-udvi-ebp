"""Contrôle en lecture seule des distributions PACK V15.9.2-FINALE."""
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile

URL = 'https://codeload.github.com/av974/KEO-UDVI-EBP-PACK/zip/refs/heads/main'
MASTER = '65e67e76a59fe92ed54729ffcf44d0b4c254bfe28fe0f14fc4a9f76e73fc7ee3'
# Distributions historiques conservées telles quelles, avec leur maître d'origine.
MASTER_V1590 = '859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162'
MASTER_V1591 = '6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46'
HISTORIQUES = {
    'corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip': MASTER_V1590,
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip': MASTER_V1590,
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-22.zip': MASTER_V1591,
}
ROOT = 'KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md'
# Référence : distribution V15.9.2-FINALE du 2026-12-29.
# Toute nouvelle distribution doit être examinée avant mise à jour de cette liste.
DISTRIBUTIONS = {
    'KEO-UDVI-EBP_maitre-master.zip':
        '9b70d5fe893b8fd9926a80ed648b9ef991389adac4e5d93c2db83eda884b79cf',
    'corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip':
        '1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333',
    'iZqojhNDhmHpdXZN.zip':
        'ef65cd45e6859f6d2e96f6932d3e6fc3f72b5b3c7fdb6342231f13d4e989788c',
    'keo-agent-orchestration-workflows-agents.zip':
        '226648289052767837ca73030e0f9ac9a7addb2d0e5b6913492eb5b5f710cccc',
    'keo-custom-instructions-instructions-personnalisees.zip':
        'acabb4a82dba53680ca12ef33fd17127f5853dd440c4acbfb059e992b483bbad',
    'keo-memoire-knowledge-connaissances.zip':
        'ae7ade5f4790a109ded157970ceb61fed95e91be42d8f21093cf814117a77e56',
    'keo-plugins-briques-plugins.zip':
        '01bc609f7e8755dda29daf84eb45ecdf9105f858b26062e7934b5021c069bf46',
    'keo-skill-competence-skills.zip':
        '79932ebc014f45d75191ef4dcb1b1ef1e3fe89aaaab936080fe4ced4644e732b',
    'mcp/KEO-Kit-MCP.zip':
        'abdfa89b9c61779c18d712aff7d7349260d159fab67e225e5c90ab62bebfa2dd',
    'mcp/KEO-Local.mcpb':
        '33da42205d1d73dc5ba535a5fdf74bdfd75e896966b870c546e54ee7ce852a1b',
    'mcp/KEO-Plugin-MCP.zip':
        '39f686479d090d786f83c64ca57f1b3e3611561b8e9847418891690970e1845c',
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-29.zip':
        'd25d4990d0f324201f914d31a58abc595299db5f021b27a225eb136e09268c42',
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-22.zip':
        '84d133a73b05a53199a652a1f713a0153daef7f3aede57f3ce47b87bb5a970a9',
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip':
        'b0fdc3c39bc2f4b2e1b028a7b39b42ae6621b08b5f9080636c4375e847637d49',
}


def inspect_zip(data, depth=0, master=MASTER):
    if depth > 5:
        raise ValueError("Imbrication excessive")
    copies = 0
    checked = set()
    with ZipFile(BytesIO(data)) as archive:
        for item in archive.infolist():
            path = item.filename.split('/', 1)[-1] if not depth else item.filename
            if not path.lower().endswith(('keo-udvi-ebp.md', '.zip', '.mcpb')):
                continue
            if item.file_size > 10_000_000 or path in checked:
                raise ValueError("Taille ou doublon inattendu")
            checked.add(path)
            contents = archive.read(item)
            digest = sha256(contents).hexdigest()
            if path.lower().endswith('.md'):
                if digest != master:
                    raise ValueError("Copie du maître divergente")
                copies += 1
            else:
                if not depth and DISTRIBUTIONS.get(path) != digest:
                    raise ValueError("Nouvelle archive ou empreinte modifiée, revue requise")
                expected = master if depth else HISTORIQUES.get(path, master)
                copies += inspect_zip(contents, depth + 1, expected)
    if not depth and (not ({ROOT} | set(DISTRIBUTIONS)) <= checked or copies != 14):
        raise ValueError("Inventaire PACK incomplet ou changé")
    return copies


def main():
    limit = 24_000_000
    with urlopen(URL, timeout=45) as response:
        data = response.read(limit + 1)
    if len(data) > limit:
        raise ValueError("Téléchargement trop volumineux")
    copies = inspect_zip(data)
    print(f"PACK : {len(DISTRIBUTIONS)} archives conformes, {copies} copies du maître contrôlées")


if __name__ == '__main__':
    main()
