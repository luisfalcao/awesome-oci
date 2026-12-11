#!/usr/bin/env python3
"""Validate the bilingual catalog and check external links on demand."""
import argparse
import concurrent.futures
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / 'README.md', ROOT / 'README.pt-BR.md']
LINK = re.compile(r'\]\(([^)\s]+)\)|(?:href|src)="([^"]+)"')

def links(text):
    return [a or b for a, b in LINK.findall(text)]

def check_remote(url):
    for method in ('HEAD', 'GET'):
        try:
            req = urllib.request.Request(url, method=method, headers={'User-Agent': 'awesome-oci-link-check/1.0'})
            with urllib.request.urlopen(req, timeout=15) as response:
                return None if response.status < 400 else (url, response.status)
        except urllib.error.HTTPError as exc:
            if method == 'GET':
                return (url, exc.code)
        except OSError as exc:
            if method == 'GET':
                return (url, str(exc))
    return (url, 'unreachable')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--external', action='store_true')
    args = parser.parse_args()
    errors = []
    external = set()
    catalogs = []
    for page in PAGES:
        text = page.read_text(encoding='utf-8')
        anchors = set(re.findall(r'<a name="([^"]+)"></a>', text))
        catalog = [url for url in links(text) if url.startswith('https://')]
        catalogs.append(set(catalog))
        for url in links(text):
            if url.startswith('#') and url[1:] not in anchors:
                errors.append(f'{page.name}: invalid anchor {url}')
            elif url.startswith('https://'):
                external.add(url)
            elif not url.startswith(('#', 'mailto:')) and not (ROOT / url).exists():
                errors.append(f'{page.name}: missing {url}')
    if catalogs[0] != catalogs[1]:
        errors.append('English and Portuguese link sets differ')
    if args.external:
        # Hosted badges and account consoles may reject automated requests.
        exclusions = ('https://img.shields.io/', 'https://awesome.re/', 'https://cloud.oracle.com/', 'https://www.youtube.com/', 'https://github.com/luisfalcao/awesome-oci/actions/')
        targets = sorted(url for url in external if not url.startswith(exclusions))
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
            for result in pool.map(check_remote, targets):
                if result:
                    url, status = result
                    if status == 404 or status == 410:
                        errors.append(f'{url}: {status}')
                    else:
                        print(f'WARNING: manual verification needed: {url}: {status}')
    for error in errors:
        print(f'ERROR: {error}')
    print(f'Catalog: {len(external)} distinct external URLs; {len(errors)} errors')
    raise SystemExit(bool(errors))

if __name__ == '__main__':
    main()
