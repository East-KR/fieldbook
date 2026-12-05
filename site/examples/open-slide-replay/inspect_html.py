from pathlib import Path
from urllib.parse import urlparse,unquote
from playwright.sync_api import sync_playwright
import mimetypes,json
r=Path(__file__).resolve().parent;base=r/'outputs/html';proof={'pages':[],'external_requests':[],'errors':[]}
with sync_playwright() as p:
    b=p.chromium.launch();page=b.new_page(viewport={'width':1440,'height':900})
    def route(rt):
        u=urlparse(rt.request.url)
        if u.hostname!='export.local':proof['external_requests'].append(rt.request.url);rt.abort();return
        f=(base/unquote(u.path).lstrip('/')).resolve()
        if not f.is_relative_to(base) or not f.is_file():rt.fulfill(status=404,body='missing');return
        rt.fulfill(path=str(f),content_type=mimetypes.guess_type(f.name)[0] or 'application/octet-stream')
    page.route('**/*',route);page.on('pageerror',lambda e:proof['errors'].append(str(e)))
    page.goto('https://export.local/library.html',wait_until='networkidle')
    assert page.locator('.os-page').count()==5
    for n in range(1,6):
        active=page.locator('.os-page:visible');assert active.count()==1
        proof['pages'].append({'page':n,'text':active.inner_text(),'gradient':active.locator('[data-proof="gradient"]').evaluate('(x)=>getComputedStyle(x).backgroundImage') if n==4 else None})
        if n in [2,4,5]:page.screenshot(path=str(r/f'shots/html-{n}.png'))
        if n<5:page.keyboard.press('ArrowRight');page.wait_for_timeout(80)
    button=page.locator('.os-page:visible [data-proof="counter"]');before=button.inner_text();button.click();after=button.inner_text()
    proof['counter']={'before':before,'after':after,'react_handler_preserved':before!=after}
    b.close()
assert not proof['errors']
(r/'outputs/html-proof.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'pages':len(proof['pages']),'counter':proof['counter'],'external_requests':proof['external_requests'],'errors':proof['errors']},ensure_ascii=False,indent=2))
