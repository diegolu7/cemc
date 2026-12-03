"""Check the generated launch artifact before deploying to GitHub Pages."""
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from xml.etree import ElementTree

root = Path('dist')
origin = 'https://cualesmicuil.com.ar'

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.canonical = None
        self.robots = None
        self.headings = 0
        self.analytics_scripts = []
        self.gtm_fallbacks = []
        self.forms_masked = []

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == 'h1':
            self.headings += 1
        if tag == 'link' and attrs.get('rel') == 'canonical':
            self.canonical = attrs['href']
        if tag == 'meta' and attrs.get('name') == 'robots':
            self.robots = attrs['content']
        if tag == 'script' and attrs.get('src') == '/assets/analytics.js':
            self.analytics_scripts.append(attrs.get('data-gtm'))
        if tag == 'iframe' and attrs.get('src', '').startswith('https://www.googletagmanager.com/ns.html'):
            self.gtm_fallbacks.append(attrs['src'])
        if tag == 'form':
            self.forms_masked.append(attrs.get('data-clarity-mask', '').lower() == 'true')
        for key in ('href', 'src'):
            if attrs.get(key, '').startswith('/') and not attrs[key].startswith('//'):
                self.links.append(urlsplit(attrs[key]).path)

expected = set()
for file in root.rglob('*.html'):
    html = file.read_text(encoding='utf-8')
    page = Page()
    page.feed(html)
    assert page.headings == 1, file
    assert page.analytics_scripts == ['GTM-MM8TP63F'], file
    assert page.gtm_fallbacks == ['https://www.googletagmanager.com/ns.html?id=GTM-MM8TP63F'], file
    assert all(page.forms_masked), file
    assert page.canonical.startswith(origin + '/'), file
    assert 'chatgpt.site' not in html, file
    for link in page.links:
        destination = root / link.lstrip('/')
        if destination.is_dir():
            destination /= 'index.html'
        assert destination.is_file(), (file, link)
    for payload in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        json.loads(payload)
    if 'noindex' not in page.robots.split(','):
        path = file.relative_to(root).parent.as_posix()
        url = origin + ('/' if path == '.' else f'/{path}/')
        assert page.canonical == url, file
        expected.add(url)

entries = [element.text for element in ElementTree.parse(root / 'sitemap.xml').findall('.//{*}loc')]
assert len(entries) == len(set(entries)) and set(entries) == expected
assert f'Sitemap: {origin}/sitemap.xml' in (root / 'robots.txt').read_text()
assert (root / '404.html').is_file()
print(f'{len(expected)} URLs canónicas verificadas.')
