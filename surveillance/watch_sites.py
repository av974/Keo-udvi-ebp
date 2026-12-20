"""Tester les points publics sans exécuter de contenu externe."""
import time
from urllib.request import Request, urlopen
from urllib.parse import urlparse

checks = {
    'Archive historique': 'https://raw.githubusercontent.com/av974/KEO-UDVI-EBP-ARCHIVE/main/README.md',
    'Site source': 'https://raw.githubusercontent.com/av974/Keo-udvi-ebp-site/main/index.html',
    'GitHub Pages': 'https://av974.github.io/Keo-udvi-ebp-site/',
    'Assistant Lovable': 'https://keo-gentle-support-guide.lovable.app/',
}
def fetch(url):
    req = Request(url, headers={"User-Agent": "KEO-Health/1.0 (+https://github.com/av974/Keo-udvi-ebp)"})
    for attempt in range(3):
        try:
            return urlopen(req, timeout=10)
        except OSError as exc:
            code = getattr(exc, 'code', None)
            if attempt == 2 or code not in (None, 500, 502, 503, 504):
                raise
            delay = 3 * (attempt + 1)
            if hasattr(exc, 'headers'):
                retry = exc.headers.get("Retry-After")
                exc.close()
                if retry:
                    if not retry.isdigit() or int(retry) > 15:
                        raise
                    delay = max(delay, int(retry))
            print("Nouvel essai après", code or type(exc).__name__)
            time.sleep(delay)


blocked = False
failed = []
for title, url in checks.items():
    try:
        with fetch(url) as reply:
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
