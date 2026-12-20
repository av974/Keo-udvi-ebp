"""Contrôle en lecture seule des distributions PACK V15.9.0-FINALE."""
from hashlib import sha256
from io import BytesIO
from urllib.request import urlopen
from zipfile import ZipFile

URL = 'https://codeload.github.com/av974/KEO-UDVI-EBP-PACK/zip/refs/heads/main'
MASTER = '859b4e1110a772dba8bbac5143b9f026b3bb18c0c3f782a3e56727a97227e162'
ROOT = 'KEO-UDVI-EBP_maitre-master/KEO-UDVI-EBP_maitre-master/keo-udvi-ebp.md'
# Référence observée au commit 9e4dd847c953417378661d3d582c0bd58f097f82.
# Toute nouvelle distribution doit être examinée avant mise à jour de cette liste.
DISTRIBUTIONS = {
    'KEO-UDVI-EBP_maitre-master.zip':
        'dc97ff6f51ec1ae26202b399afe5fece09f614b7a412baec48071ba6c151fef9',
    'corrige/KEO-UDVI-EBP_pack-corrige-2026-12-16.zip':
        '1adfa70a97039c0a7f28cb57461d23f477e63832706b6169c26cdf0fe5643333',
    'iZqojhNDhmHpdXZN.zip':
        '18e5fa676f892e4939c5026009a58c8a1247f55215e86ce7e07867403eba5bf9',
    'keo-agent-orchestration-workflows-agents.zip':
        '26dc8369b76c7155d4df244113e04ac2377079f5ef025c966950695dd9ba4344',
    'keo-custom-instructions-instructions-personnalisees.zip':
        'd1d1c1aa49ff9f29ec0d91c03a84afa5bdf26af7b725f2adf5d1ca9633265ef5',
    'keo-memoire-knowledge-connaissances.zip':
        '254cc49099cd9f74a9de5b299eabf1cae158161453d0c8e514ce9f862f3a38f3',
    'keo-plugins-briques-plugins.zip':
        'a6544ed89945f0ad05393c7502b51e333b8501da2a37c29fcd7aaf6245991258',
    'keo-skill-competence-skills.zip':
        '712bad1f8a889f707e4d81a336dc36a42f60b579b65cc0ddae0c0eb4d5a5eb54',
    'mcp/KEO-Kit-MCP.zip':
        '36dacc94e89457b5828830af733921311e497febc3c8b85e7e3ede227672c190',
    'mcp/KEO-Local.mcpb':
        'b2765f7e5e411b386cb073e91f3378348e509780250aeef09ca7aac2761ab569',
    'mcp/KEO-Plugin-MCP.zip':
        '0ee86fc92409e94bdf62d1af12c1e732c13c66c1c7449554e9a77638ad0457fc',
    'plugin/KEO-UDVI-EBP_plugin-claude-code-2026-12-19.zip':
        'b0fdc3c39bc2f4b2e1b028a7b39b42ae6621b08b5f9080636c4375e847637d49',
}


def inspect_zip(data, depth=0):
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
                if digest != MASTER:
                    raise ValueError("Copie du maître divergente")
                copies += 1
            else:
                if not depth and DISTRIBUTIONS.get(path) != digest:
                    raise ValueError("Nouvelle archive ou empreinte modifiée, revue requise")
                copies += inspect_zip(contents, depth + 1)
    if not depth and (not ({ROOT} | set(DISTRIBUTIONS)) <= checked or copies != 12):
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
