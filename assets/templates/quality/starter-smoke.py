"""Browser smoke and accessibility starter (Playwright for Python). Adapt the URL and selectors.

Run: python starter-smoke.py http://localhost:5000
Checks: the page loads, no console errors, every input has a label, images have alt text, no horizontal scroll at 375 px.
"""
import sys

from playwright.sync_api import sync_playwright

url = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:5000'
problems = []
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={'width': 375, 'height': 800})
    errors = []
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
    page.goto(url)
    if errors:
        problems.append(f'console errors: {errors[:3]}')
    unlabeled = page.eval_on_selector_all(
        'input:not([type=hidden]):not([type=submit])',
        'els => els.filter(e => !e.labels.length && !e.getAttribute("aria-label")).length')
    if unlabeled:
        problems.append(f'{unlabeled} input(s) without a label')
    if page.eval_on_selector_all('img:not([alt])', 'els => els.length'):
        problems.append('images without alt text')
    if page.evaluate('document.documentElement.scrollWidth > window.innerWidth'):
        problems.append('horizontal scroll at 375 px')
    browser.close()
print('PASS' if not problems else 'FAIL: ' + '; '.join(problems))
sys.exit(1 if problems else 0)
