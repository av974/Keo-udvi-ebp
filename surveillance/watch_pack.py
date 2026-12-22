"""Contrôle en lecture seule des distributions PACK V15.9.1-FINALE."""
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile

URL = 'https://codeload.github.com/av974/KEO-UDVI-EBP-PACK/zip/refs/heads/main'
MASTER = '6ba1368f089900a0b29c188a6ed81290a316c1a5baf641646c2c7215fd822f46'
# Distributions historiques conservées telles quelles : maître V15.9.0-FINALE.
MASTER_V1590 = '859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162'
HISTORIQUES = {
    'corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip',
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip',
}
ROOT = 'KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md'
# Référence : distribution V15.9.1-FINALE du 2026-12-22.
# Toute nouvelle distribution doit être examinée avant mise à jour de cette liste.
DISTRIBUTIONS = {
    'KEO-UDVI-EBP_maitre-master.zip':
        '5be8116ceff5247057b5ae6004db06c691e0d902b6f77d16c35d9543b57fc2bb',
    'corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip':
        '1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333',
    'iZqojhNDhmHpdXZN.zip':
        'e6d65a23c8a301899d27e58868c25de7c221f814d7bab2d23892933cf839eb5b',
    'keo-agent-orchestration-workflows-agents.zip':
        'fbae56ea277bce40c9a4a19c5803a3e4a15e30b8a2d6ba03d14caeff55b1ba8f',
    'keo-custom-instructions-instructions-personnalisees.zip':
        'd4c31ac1c50e06093421dd6d5550d60c4a2fb2579c521595ed930e592b45aa8f',
    'keo-memoire-knowledge-connaissances.zip':
        'f04543f67e8b3b1a01338345699c09c1a2ea10d4dfae4eb15a17da0deb5a7b8c',
    'keo-plugins-briques-plugins.zip':
        '4af98cb8fa97812e5c44cd3caa3b9cbcf9a088fbe05ff6b39ed405b7c36bc62b',
    'keo-skill-competence-skills.zip':
        '1dc659f7e5f12338b84ad8c27e2a3537dfb9306bdd65de5430858e6661d113c0',
    'mcp/KEO-Kit-MCP.zip':
        '380b408be8270e9f931e92424693a1a75472883c6ca47a7628a476c583c38866',
    'mcp/KEO-Local.mcpb':
        '1adb173fad43ae8ebcc458cfa793177b515b421d7b6f916464699006ea1f1bed',
    'mcp/KEO-Plugin-MCP.zip':
        '6c345a6fe1d41f3849b18edba01352f95a1dfc005158dc3973841295c4d7b3c0',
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
                expected = MASTER_V1590 if not depth and path in HISTORIQUES else master
                copies += inspect_zip(contents, depth + 1, expected)
    if not depth and (not ({ROOT} | set(DISTRIBUTIONS)) <= checked or copies != 13):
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
