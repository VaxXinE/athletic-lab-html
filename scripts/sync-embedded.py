"""Synchronize canonical V2.7 sources into the standalone HTML. Standard library only."""
import argparse
import base64
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser()
parser.add_argument('--check', action='store_true', help='Fail if generated HTML differs')
args = parser.parse_args()
path = ROOT / 'index.html'
original = path.read_text(encoding='utf-8')
html = original
for name, begin, end in [('theme.css', '/* BEGIN EMBEDDED theme.css */', '/* END EMBEDDED theme.css */'),
                         ('backup-crypto.js', '// BEGIN EMBEDDED backup-crypto.js', '// END EMBEDDED backup-crypto.js'),
                         ('extension.js', '// BEGIN EMBEDDED extension.js', '// END EMBEDDED extension.js'),
                         ('planner.js', '// BEGIN EMBEDDED planner.js', '// END EMBEDDED planner.js'),
                         ('lifecycle.js', '// BEGIN EMBEDDED lifecycle.js', '// END EMBEDDED lifecycle.js'),
                         ('hardening.js', '// BEGIN EMBEDDED hardening.js', '// END EMBEDDED hardening.js'),
                         ('coaching.js', '// BEGIN EMBEDDED coaching.js', '// END EMBEDDED coaching.js'),
                         ('motion.js', '// BEGIN EMBEDDED motion.js', '// END EMBEDDED motion.js')]:
    start = begin + '\n'
    if html.count(start) != 1 or html.count(end) != 1:
        raise SystemExit('Missing or duplicate marker: ' + name)
    a = html.index(start) + len(start)
    b = html.index(end, a)
    source = (ROOT / 'src' / name).read_text(encoding='utf-8')
    if not source.endswith('\n'):
        source += '\n'
    html = html[:a] + source + html[b:]
if html.count('<script>') != 1 or html.count('</script>') != 1:
    raise SystemExit('Unexpected script boundary')
script = html.split('<script>', 1)[1].split('</script>', 1)[0]
digest = base64.b64encode(hashlib.sha256(script.encode('utf-8')).digest()).decode('ascii')
html, n = re.subn(r"script-src 'sha256-[A-Za-z0-9+/=]+'", "script-src 'sha256-" + digest + "'", html)
if n != 1:
    raise SystemExit('Unexpected CSP boundary')
if args.check:
    if html != original:
        raise SystemExit('Generated index.html is stale. Run sync-embedded.py.')
    print('Embedded source and CSP hash match.')
else:
    path.write_text(html, encoding='utf-8')
    print('Standalone index.html synchronized.')
