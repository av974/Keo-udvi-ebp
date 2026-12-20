"""Rapport GitHub Actions. Aucune donnée fournie par les services dans le résumé."""
import os
import subprocess
import sys
from pathlib import Path
from datetime import datetime, timezone

root = Path(__file__).resolve().parents[1]
mode = sys.argv[1] if len(sys.argv) > 1 else 'local'
if mode not in ('local', 'rapide', 'complet'):
    sys.exit('Modes : local, rapide, complet')
tasks = [('Documents', 'controle.py'), ('Maître, 90 fiches et configurations', 'surveillance/watch_core.py')]
if mode != 'local':
    tasks.append(('Serveur MCP', 'surveillance/watch_mcp.py'))
if mode == 'complet':
    tasks[-1] += ('--full',)
    tasks.extend([('Archives PACK', 'surveillance/watch_pack.py'),
                  ('Sites et dépôt historique', 'surveillance/watch_sites.py')])
lines = ['## KEO · ' + mode + ' · ' + datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
         '', '| Contrôle | Résultat |', '|---|---|']
failed = False
for title, *args in tasks:
    print('Contrôle :', title, flush=True)
    try:
        code = subprocess.run([sys.executable, *args], cwd=root, timeout=360 if '--full' in args else 110).returncode
    except subprocess.TimeoutExpired:
        code = 1
        print('Délai dépassé')
    if code == 3 and title in ('Serveur MCP', 'Sites et dépôt historique'):
        failed = True
        print('::error::' + title + ' - accès Lovable refusé (HTTP 403), vérification externe nécessaire')
        lines.append('| ' + title + ' | ⚠️ Lovable non vérifié (HTTP 403) |')
        continue
    ok = code == 0
    failed |= not ok
    lines.append('| ' + title + ' | ' + ('✅ Réussi' if ok else '❌ À vérifier dans le journal') + ' |')
lines.extend(['', 'Contrôle technique uniquement. Aucun avis clinique.'])
report = '\n'.join(lines)
print(report)
if os.getenv('GITHUB_STEP_SUMMARY'):
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a', encoding='utf8') as out:
        print(report, file=out)
sys.exit(int(failed))
