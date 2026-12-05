from pathlib import Path
from playwright.sync_api import sync_playwright
import json,sys
target=Path(sys.argv[1]).resolve()
root=Path(sys.argv[2]).resolve()
(root/'logs').mkdir(parents=True,exist_ok=True)
(root/'shots').mkdir(exist_ok=True)
out={'stages':[],'pageErrors':[],'consoleErrors':[],'consoleWarnings':[],'network':[]}
with sync_playwright() as p:
    b=p.chromium.launch()
    page=b.new_page(viewport={'width':1360,'height':900},device_scale_factor=1)
    page.on('pageerror',lambda e:out['pageErrors'].append(str(e)))
    page.on('console',lambda m:out['consoleErrors'].append(m.text) if m.type=='error' else None)
    page.on('console',lambda m:out['consoleWarnings'].append(m.text) if m.type=='warning' else None)
    def block(route):
        out['network'].append(route.request.url)
        route.abort()
    page.route('http://**/*',block)
    page.route('https://**/*',block)
    page.goto(target.as_uri())
    page.wait_for_function('window.Lab !== undefined')
    def settle():
        page.evaluate('() => new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))')
    for n in range(1,6):
        page.get_by_role('button',name='다음 단계',exact=True).click()
        settle()
        texts={k:page.locator('#'+k).inner_text() for k in ['json','a2ui']}
        # Playwright pierces open shadow roots; inner_text does not reliably do so.
        texts['a2ui_shadow']=page.locator('#a2ui').evaluate("e=>{const walk=n=>[...n.childNodes].map(x=>x.nodeType===3?x.textContent:(x.shadowRoot?walk(x.shadowRoot):walk(x))).join(' ');return walk(e).replace(/\\s+/g,' ').trim()}")
        out['stages'].append({'stage':n,'texts':texts,'state':page.evaluate('Lab.states()')})
        if n in [2,4,5]:page.screenshot(path=str(root/f'shots/stage-{n}.png'),full_page=True)
    page.locator('#json input').fill('입력한 메모')
    page.locator('#a2ui input').fill('입력한 메모')
    settle()
    out['afterEdit']=page.evaluate('Lab.states()')
    out['inputCounts']={k:page.locator('#'+k+' input').count() for k in ['json','a2ui']}
    for k in ['json','a2ui']:
        assert '입력한 메모' in page.locator('#'+k).inner_text()
    assert all(out['afterEdit'][k]['note']=='입력한 메모' for k in ['json','a2ui'])
    assert all('json-render로 답변을 그리면?' in out['stages'][1]['texts'][k] for k in ['json','a2ui'])
    page.screenshot(path=str(root/'shots/twoway.png'),full_page=True)
    out['validation']=page.evaluate('Lab.validation()')
    out['records']=page.evaluate('Lab.records')
    inputs=page.evaluate('Lab.inputs')
    try:
        page.evaluate('Lab.setBody(42)');settle()
        out['dynamicNumber']={'state':page.evaluate('Lab.states()'),'errors':page.evaluate('Lab.errors'),'pageErrors':out['pageErrors'][:]}
        out['dynamicNumber']['text']={k:page.locator('#'+k).inner_text() for k in ['json','a2ui']}
    except Exception as e:out['dynamicNumber']={'error':str(e)}
    page.evaluate('Lab.unknown()');settle()
    out['unknownRender']={k:page.locator('#'+k).inner_text() for k in ['json','a2ui']}
    page.screenshot(path=str(root/'shots/unknown.png'),full_page=True)
    assert not out['pageErrors'],out['pageErrors']
    assert not out['network'],out['network']
    b.close()
(root/'logs/result.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(root/'logs/inputs.json').write_text(json.dumps(inputs,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False,indent=2))
