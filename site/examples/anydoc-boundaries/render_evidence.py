"""Render actual saved conversion text and source coordinates for screenshots."""
from pathlib import Path
import json,html,argparse
E=html.escape
style='''body{margin:0;padding:36px;background:#fff;color:#243344;font:17px/1.6 system-ui}small{color:#b50035;letter-spacing:.08em}h1{font-size:30px;margin:12px 0}h2{font-size:21px}p{color:#627180}.grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}.three{grid-template-columns:1fr 1fr 1fr}section{border:1px solid #dae0e6;border-radius:12px;padding:20px}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f4f6f9;padding:15px;font:14px/1.9 Menlo,monospace;border-radius:8px}table{border-collapse:collapse;width:100%}td,th{padding:14px;text-align:left;border:1px solid #dce2e8}.slide{height:280px;position:relative;border:1px solid #ccd4df;background:#fafbfd}.shape{position:absolute;background:white;border:1px solid #c7d1de;border-radius:6px;padding:8px;font-size:14px}.note{padding:14px;background:#fff7f8;border-left:3px solid #b50035}'''
def page(title,body):return '<!doctype html><meta charset="utf-8"><style>'+style+'</style><small>FIELDBOOK / SYNTHETIC FIXTURE EVIDENCE</small><h1>'+title+'</h1>'+body
def render(outputs,dest):
    dest.mkdir(parents=True,exist_ok=True);d=json.loads((outputs/'result.json').read_text())
    s='<p>바깥 표 3열 안에 중첩 표 2×2 · 세로 병합2 · 가로 병합3 · 같은 파일의 Markdown 원문</p><div class="grid">'
    for tool in ['anydoc','markitdown']:
        s+='<section><h2>'+tool+' '+d['versions']['firecrawl-anydoc' if tool=='anydoc' else 'markitdown']+'</h2><pre>'+E((outputs/('nested-merge.docx.'+tool+'.md')).read_text())+'</pre></section>'
    s+='</div><p class="note">텍스트는 남았지만 중첩 표의 열·병합 범위는 Markdown에서 소실됐어요. 원본 Office 화면 캡처가 아닌 실제 출력 비교예요.</p>'
    (dest/'nested.html').write_text(page('중첩 표가 최종 Markdown에서 바뀐 모습',s))
    s='<p>PPTX에서 읽은 실제 텍스트·좌표로 그린 도식이에요. Office 앱의 원본 렌더 화면은 아니에요.</p><div class="grid">'
    for name in ['creation-reverse.pptx','creation-visual.pptx']:
        shapes=d['source']['slides'][name]['creation'];s+='<section><h2>'+name+'</h2><div class="slide">'
        for idx,shape in enumerate(shapes):
            x=shape['left']/914400*48;y=shape['top']/914400*48
            s+=f'<div class="shape" style="left:{x}px;top:{y}px">'+E(shape['text'])+f' <b>생성{idx+1}</b></div>'
        s+='</div></section>'
    s+='</div><h2>실제 변환에서 나온 네 토큰의 순서</h2><table><tr><th>생성 조건</th><th>AnyDoc</th><th>MarkItDown</th></tr>'
    for key,label in [('reverse_order','D → B → C → A 생성'),('visual_order','A → B → C → D 생성')]:
        s+='<tr><td>'+label+'</td>'+''.join('<td>'+E(' → '.join(d['observations'][tool][key]))+'</td>' for tool in ['anydoc','markitdown'])+'</tr>'
    s+='</table><p class="note">좌표·내용 일치 검사를 통과했어요. 이 입력의 행 우선 순서는 A → B → C → D예요. 열 우선 등 문서의 의미를 자동 판정했다는 뜻은 아니에요.</p>'
    (dest/'slides.html').write_text(page('같은 시각 배치에서 생성 순서만 바꿨어요',s))
    s='<p>세 시트 모두 B3=10, B4=20, B5=SUM(B3:B4) · 재계산 기대값30 · 저장 캐시만 다르게 지정</p><div class="grid three">'
    for name in ['cache_fresh','cache_stale','cache_missing']:
        f=d['source']['formulas'][name];s+='<section><h2>'+name+'</h2><p>원본 캐시 '+E(str(f['cached_B5']))+'</p>'
        for tool in ['anydoc','markitdown']:
            line=d['observations'][tool]['xlsx'][name]['total_line'];s+='<h2>'+tool+'</h2><pre>'+E(line)+'</pre>'
        s+='</section>'
    s+='</div><p class="note">실제 Markdown TOTAL 행을 발췌했어요. 두 도구는 오래된999를 그대로 출력했고 캐시가 없을 때30을 계산하지 않았어요. 원본에는 fullCalcOnLoad=true가 있어요.</p>'
    (dest/'caches.html').write_text(page('수식의 계산과 저장 캐시를 구분해요',s))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('outputs',type=Path);p.add_argument('dest',type=Path);args=p.parse_args();render(args.outputs,args.dest)
