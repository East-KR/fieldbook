from pathlib import Path
from urllib.parse import urlparse,unquote
from playwright.sync_api import sync_playwright
import json,mimetypes,zipfile
root=Path(__file__).resolve().parent;dist=root/'project/dist';out=root/'outputs';out.mkdir(exist_ok=True)
(root/'shots').mkdir(exist_ok=True)
proof={'page_errors':[],'external_requests':[],'slides':[]}
with sync_playwright() as p:
    b=p.chromium.launch();page=b.new_page(viewport={'width':1440,'height':1000},accept_downloads=True)
    page.on('pageerror',lambda e:proof['page_errors'].append(str(e)))
    def route(r):
        u=urlparse(r.request.url)
        if u.hostname!='open-slide.local':proof['external_requests'].append(r.request.url);r.abort();return
        path=(dist/unquote(u.path).lstrip('/')).resolve()
        if not path.is_relative_to(dist):r.abort();return
        if not path.is_file():
            if '.' in path.name:r.fulfill(status=404,body='missing');return
            path=dist/'index.html'
        r.fulfill(path=str(path),content_type=mimetypes.guess_type(path.name)[0] or 'application/octet-stream')
    page.route('**/*',route)
    page.goto('https://open-slide.local/s/library',wait_until='networkidle')
    for n in range(1,6):
        page.get_by_role('button',name=f'Go to page {n}',exact=True).click()
        page.wait_for_timeout(180)
        frame=page.locator('main:visible').last
        proof['slides'].append({'page':n,'text':frame.inner_text(),'elements':frame.locator('[data-proof]').evaluate_all('(xs)=>xs.map(x=>({id:x.dataset.proof,tag:x.tagName,text:x.textContent,rect:{x:x.getBoundingClientRect().x,y:x.getBoundingClientRect().y,w:x.getBoundingClientRect().width,h:x.getBoundingClientRect().height},background:getComputedStyle(x).backgroundImage}))')})
        if n in [1,2,3,4]:frame.screenshot(path=str(root/f'shots/source-{n}.png'))
    counter=page.locator('[data-proof="counter"]:visible').last;counter.click();counter.click();assert 'COUNT_2' in counter.inner_text()
    proof['live_counter']=counter.inner_text();page.locator('main:visible').last.screenshot(path=str(root/'shots/live-state.png'))
    for name,filename in [('Export as HTML','library-html'),('Export as PPTX','library.pptx'),('Export as image PPTX','library-image.pptx')]:
        page.get_by_role('button',name='Download',exact=True).click()
        with page.expect_download(timeout=60000) as info:page.get_by_role('menuitem',name=name,exact=True).click()
        d=info.value;target=out/(filename+('.zip' if name.endswith('HTML') and d.suggested_filename.endswith('.zip') else '.html') if name.endswith('HTML') else filename)
        d.save_as(target);proof[name]={'suggested':d.suggested_filename,'saved':target.name,'bytes':target.stat().st_size}
        page.wait_for_timeout(150)
    # Use the framework's print preparation, then Chromium's actual PDF backend.
    # Do not open the native print dialog or alter an OS printing preference.
    page.evaluate('window.print=()=>{window.fieldbookPrintRequested=true}')
    page.get_by_role('button',name='Download',exact=True).click()
    page.get_by_role('menuitem',name='Export as PDF',exact=True).click()
    page.wait_for_function('window.fieldbookPrintRequested===true',timeout=30000)
    assert page.locator('#os-print-root .os-print-frame').count()==5
    proof['print_frames']=page.locator('#os-print-root .os-print-frame').evaluate_all('(xs)=>xs.map(x=>({text:x.innerText,gradient:getComputedStyle(x.querySelector("[data-proof=gradient]")||x).backgroundImage}))')
    page.pdf(path=str(out/'library.pdf'),prefer_css_page_size=True,print_background=True)
    page.evaluate('window.dispatchEvent(new Event("afterprint"))')
    page.wait_for_timeout(100)
    b.close()
(out/'browser-proof.json').write_text(json.dumps(proof,ensure_ascii=False,indent=2)+'\n')
for f in out.glob('*.zip'):
    with zipfile.ZipFile(f) as z:z.extractall(out/'html')
print(json.dumps({k:v for k,v in proof.items() if k not in ['slides','print_frames']},ensure_ascii=False,indent=2))
