"""Execute both 13.2 examples; test-only dependency: Django 5.2.x (not bundled)."""
import contextlib
import io
import json
from pathlib import Path
from django.conf import settings
from django.http import HttpRequest
if not settings.configured:
    settings.configure(DEFAULT_CHARSET='utf-8')
root = Path(__file__).resolve().parents[1]
course = json.loads((root/'src/data/course.json').read_text())
topic = next(t for s in course['sections'] for t in s['topics'] if t['id']=='13.2')
real = next(b['code'] for b in topic['blocks'] if b['t']=='code' and 'from django.utils.html import format_html' in b['code'])
simulation = next(b['code'] for b in topic['blocks'] if b['t']=='code' and 'class HttpRequest:' in b['code'])
authoring = (root/'content/s13_django.py').read_text()
assert real in authoring and simulation in authoring
cases = [
    ('Madina','Madina'),
    ('<script>alert(1)</script>','&lt;script&gt;alert(1)&lt;/script&gt;'),
    ('<b>Ali</b>','&lt;b&gt;Ali&lt;/b&gt;'),
    ('A & B','A &amp; B'),
    ('"Ali"', '&quot;Ali&quot;'),
    ("O'zbekiston", 'O&#x27;zbekiston'),
    ('oʻzgaruvchi, gʻoya, toʻplam, maʼlumot','oʻzgaruvchi, gʻoya, toʻplam, maʼlumot'),
    ('',''),
]
count = 0
for code in (real, simulation):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code,'13.2-example','exec'),ns)
    for value, expected in cases + [(None, 'mehmon')]:
        request = HttpRequest() if code==real else ns['HttpRequest']()
        request.GET = {} if value is None else {'ism': value}
        content = ns['salom'](request).content
        if isinstance(content, bytes): content=content.decode()
        assert content == f'<h1>Salom, {expected}!</h1>', (value, content)
        count += 1
print(f'{count} Django HTML escaping cases passed (real view + runnable simulation)')
