"""Contrôle en lecture seule des distributions PACK V15.9.2-FINALE."""
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile

URL = 'https://codeload.github.com/av974/KEO-UDVI-EBP-PACK/zip/refs/heads/main'
MASTER = '96162e0e415c310c92af7062db05a1599b5a230e713c688c90352f6bea4f52b8'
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
        '0ec99986d3cfef7849e15743a449543c6529e971de466c6741b76dcb38032674',
    'corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip':
        '1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333',
    'iZqojhNDhmHpdXZN.zip':
        '1343bf18756ec4831eefb41460096f30fcf902adfbc5f41b26d1a7fe08a889ba',
    'keo-agent-orchestration-workflows-agents.zip':
        '16ae0e6d089173699848a41e97c8a5795c12718d4b7928af91775775ab2c61f5',
    'keo-custom-instructions-instructions-personnalisees.zip':
        'e30167fab6e567b080ec7d3b3bf8e89b6a391be57649b9426259de74afabf356',
    'keo-memoire-knowledge-connaissances.zip':
        '87901af9fe4bbbccd75e802b9ef1aee93bb35a1b875a5a646a6f71963d824b25',
    'keo-plugins-briques-plugins.zip':
        'b72791902004735f65d0b952ff4f8b1015856b2429b48fd944ca63ddf445d7bd',
    'keo-skill-competence-skills.zip':
        '65407b76d8688d9fe77dea0421f983d66af091b4cad37f6014777a83ba235ad7',
    'mcp/KEO-Kit-MCP.zip':
        'dfc6117a68ed5d8db6d40f315bbb6b5b10288e37c253a9e5a2147ca670d175a0',
    'mcp/KEO-Local.mcpb':
        'e8825d7ea8ef76d49d4e6aa7200d6f5ed41994b844f0ed8607e3029e9f34ad6a',
    'mcp/KEO-Plugin-MCP.zip':
        'd12f00477feea46e4022229360cdee2daa70ff05740c3faa539a12b35ada8df5',
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-29.zip':
        'a5dfe9e19ef159f78e9223e6a10e8aa6aed12b6db65c9209ae3753958847fedc',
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
