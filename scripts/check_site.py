"""Exercise the local static site without writing anything into the repository."""
import argparse
import json
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT/'docs/site'), **kwargs)

    def log_message(self, *args):
        pass


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--browser', help='Optional Chromium executable')
    args = parser.parse_args()
    output = args.output_dir.resolve()
    if output.is_relative_to(ROOT):
        raise ValueError('Screenshot output must be outside the repository')
    output.mkdir(parents=True, exist_ok=True)
    catalog = json.loads((ROOT/'docs/site/capability-index.json').read_text(encoding='utf-8'))
    expected = len(catalog['skills'])
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    Thread(target=server.serve_forever, daemon=True).start()
    results = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, executable_path=args.browser)
            for width, height in [(1440,960), (768,1024), (375,812), (390,844), (430,932)]:
                page = browser.new_page(viewport={'width':width,'height':height}, device_scale_factor=1)
                # The UI checks do not require fetching hundreds of MB of media.
                page.route('**/*.mp4', lambda route: route.abort())
                errors = []
                page.on('pageerror', lambda error: errors.append(str(error)))
                for locale, theme in [('zh','light'), ('en','light'), ('zh','dark'), ('en','dark')]:
                    page.goto(f'http://127.0.0.1:{server.server_port}/', wait_until='domcontentloaded')
                    page.evaluate('(s)=>{document.documentElement.dataset.theme=s.theme;window.setLang(s.locale)}', {'locale':locale,'theme':theme})
                    page.wait_for_function('(n)=>document.querySelectorAll("#libGrid .lib-card").length===n', arg=min(9, expected))
                    cards = page.locator('#libGrid .lib-card')
                    def check_pages(rows, count):
                        seen = []
                        while True:
                            seen.extend(cards.locator('.lib-id').all_text_contents())
                            require(cards.evaluate_all("(rows,n)=>rows.every(r=>r.querySelectorAll('.lib-links a').length===n)", count), 'Missing links')
                            if page.locator('#libNext').is_disabled():
                                break
                            require(len(seen) < len(rows), 'Unexpected page count')
                            page.locator('#libNext').evaluate('b=>b.click()')
                        require(seen == [r['id'] for r in rows], 'Paged catalog mismatch')

                    check_pages(catalog['skills'], 5)
                    for value, arms in [('generic',None),('single',1),('dual',2)]:
                        page.locator('#fPlat').select_option(value)
                        check_pages([r for r in catalog['skills'] if r['arm_count']==arms], 5)
                    page.locator('#fPlat').select_option('ex001')
                    check_pages([r for r in catalog['skills'] if 'ex001' in r['platforms']], 5)
                    page.locator('#libReset').click()
                    page.locator('#fDomain').select_option('transfer')
                    page.locator('#fAction').select_option('plan-transfer')
                    check_pages([r for r in catalog['skills'] if 'plan-transfer' in r['capabilities']], 5)
                    require(page.locator('#criterion').inner_text(), 'Missing acceptance criteria')
                    page.locator('#libReset').click()
                    page.locator('#fQuery').fill('抓住')
                    require('sim-grasp-geometric' in cards.locator('.lib-id').all_text_contents(), 'Alias search failed')
                    page.locator('#libReset').click()
                    for tab in ('scenes','experience','variants','observations','embodiments'):
                        page.locator(f'.lib-tab[data-tab="{tab}"]').click()
                        rows = catalog[tab]
                        check_pages(list(rows.values()) if isinstance(rows,dict) else rows, 1)
                    page.locator('.lib-tab[data-tab="skills"]').click()
                    require(cards.count()==min(9, expected), 'Skill tab count mismatch')
                    page.locator('#library .container').screenshot(path=str(output/f'library-{width}-{locale}-{theme}.png'))
                    require(not page.evaluate('document.documentElement.scrollWidth > window.innerWidth'), 'Horizontal overflow')
                    require(not errors, f'JavaScript errors: {errors}')
                    page.screenshot(path=str(output/f'check-{width}-{locale}-{theme}.png'), full_page=True)
                    results.append(dict(width=width, locale=locale,theme=theme,cards=expected,
                                        scene_count=len(catalog['scenes']),experience_count=len(catalog['experience'])))
                page.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
