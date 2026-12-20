"""Tester les points publics sans exécuter de contenu externe."""
from urllib.request import urlopen
from urllib.parse import urlparse

checks = {
    'Archive historique': 'https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-ARCHIVE/main/README.md',
    'Site source': 'https://raw.githubusercontent.com/av974/Keo-udvi-ebp-site/main/index.html',
    'GitHub Pages': 'https://av974.github.io/Keo-udvi-ebp-site/',
    'Assistant Lovable': 'https://keo-gentle-support-guide.lovable.app/',
}
failed = []
for title, url in checks.items():
    try:
        with urlopen(url, timeout=16) as reply:
            if urlparse(reply.url).netloc != urlparse(url).netloc or reply.status != 200:
                raise ValueError('destination ou réponse inattendue')
            if b'keo' not in reply.read(262144).lower():
                raise ValueError('mention KEO absente')
        print(title, 'accessible')
    except (OSError, ValueError) as error:
        print(title, type(error).__name__, getattr(error, 'code', ''))
        failed.append(title)
if failed:
    raise SystemExit('À vérifier : ' + ', '.join(failed))
