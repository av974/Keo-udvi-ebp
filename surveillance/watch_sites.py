"""Tester les points publics sans exécuter de contenu externe."""
from urllib.request import Request, urlopen
from urllib.parse import urlparse

checks = {
    'Archive historique': 'https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-ARCHIVE/main/README.md',
    'Site source': 'https://raw.githubusercontent.com/av974/Keo-udvi-ebp-site/main/index.html',
    'GitHub Pages': 'https://av974.github.io/Keo-udvi-ebp-site/',
    'Assistant Lovable': 'https://keo-gentle-support-guide.lovable.app/',
}
blocked = False
failed = []
for title, url in checks.items():
    try:
        with urlopen(Request(url, headers={"User-Agent": "KEO-Health/1.0 (+https://github.com/av974/Keo-udvi-ebp)"}), timeout=16) as reply:
            if urlparse(reply.url).netloc != urlparse(url).netloc or reply.status != 200:
                raise ValueError('destination ou réponse inattendue')
            if b'keo' not in reply.read(262144).lower():
                raise ValueError('mention KEO absente')
        print(title, 'accessible')
    except (OSError, ValueError) as error:
        print(title, type(error).__name__, getattr(error, 'code', ''))
        if title == 'Assistant Lovable' and getattr(error, 'code', None) == 403:
            blocked = True
        else:
            failed.append(title)
if failed:
    raise SystemExit('À vérifier : ' + ', '.join(failed))

if blocked:
    raise SystemExit(3)
