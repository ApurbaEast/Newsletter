from pathlib import Path
import sys,re
from urllib.parse import urlparse
from html import escape
root=Path(__file__).resolve().parent
base=sys.argv[1].rstrip('/')+'/' if len(sys.argv)==2 else ''
if urlparse(base).scheme!='https' or not urlparse(base).netloc:
    raise SystemExit('Provide the public HTTPS URL of the uploaded assets folder.')
s=(root/'newsletter.html').read_text()
for p in (root/'assets').glob('*.png'):
    s=s.replace('assets/'+p.name,escape(base+p.name,quote=True))
(root/'newsletter-hosted.html').write_text(s)
print(root/'newsletter-hosted.html')
