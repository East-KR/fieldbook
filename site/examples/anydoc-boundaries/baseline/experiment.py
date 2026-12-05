from pathlib import Path
from docx import Document
from pptx import Presentation
from pptx.util import Inches
from openpyxl import Workbook
import json,hashlib,time,sys,importlib.metadata,zipfile,re
ROOT=Path(__file__).resolve().parent
INPUT=ROOT/'inputs';INPUT.mkdir(exist_ok=True)
OUT=ROOT/'outputs';OUT.mkdir(exist_ok=True)
doc=Document();doc.add_heading('Fieldbook 합성 안내',0);doc.add_heading('1. 읽기 순서',1)
doc.add_paragraph('DOC_START 먼저 본문을 읽어요.');doc.add_paragraph('다음은 합성 표예요. 외부 문서는 사용하지 않았어요.')
t=doc.add_table(rows=4,cols=3)
for row,values in zip(t.rows,[['품목','수량','비고'],['노트','2','A | B'],['펜','3','보통'],['묶음 안내','','']]):
 for cell,value in zip(row.cells,values):cell.text=value
t.cell(3,0).merge(t.cell(3,2));doc.add_paragraph('DOC_END 표 다음 본문이에요.');doc.add_paragraph('목록 하나',style='List Bullet');doc.save(INPUT/'sample.docx')
prs=Presentation();slide=prs.slides.add_slide(prs.slide_layouts[6])
def textbox(slide,x,y,w,h,text):
 shape=slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h));shape.text=text;return shape
textbox(slide,.5,.25,9,.6,'읽기 순서 시험')
textbox(slide,5.3,1.3,4,1,'RIGHT_SECOND 오른쪽 설명')
textbox(slide,.5,1.3,4,1,'LEFT_FIRST 왼쪽 설명')
table=slide.shapes.add_table(3,2, Inches(.5),Inches(3),Inches(8),Inches(1.5)).table
for row,values in zip(table.rows,[['단계','결과'],['준비','완료'],['변환','확인']]):
 for cell,value in zip(row.cells,values):cell.text=value
slide.notes_slide.notes_text_frame.text='NOTES_ONLY 발표자 메모예요.'
s2=prs.slides.add_slide(prs.slide_layouts[6]);textbox(s2,.5,.5,9,1,'SLIDE_TWO 두 번째 장');textbox(s2,.5,2,9,1,'다음 장 본문');prs.save(INPUT/'sample.pptx')
wb=Workbook();ws=wb.active;ws.title='매출';ws.merge_cells('A1:C1');ws['A1']='첫 시트 묶음';ws.append(['품목','수량','금액']);ws.append(['노트',2,1000]);ws.append(['펜',None,500]);ws.append(['합계','=SUM(B3:B4)','=SUM(C3:C4)'])
ws2=wb.create_sheet('재고');ws2.append(['SKU','재고']);ws2.append(['N-01',8]);ws2.append(['P-02',6]);wb.save(INPUT/'sample.xlsx')
# 합성 XLSX의 수식에 고정 캐시를 넣어 두 도구가 같은 저장값을 읽게 해요.
xp=INPUT/'sample.xlsx'
with zipfile.ZipFile(xp) as z:parts={n:z.read(n) for n in z.namelist()}
xml=parts['xl/worksheets/sheet1.xml'].decode()
xml=xml.replace('<f>SUM(B3:B4)</f><v></v>','<f>SUM(B3:B4)</f><v>2</v>').replace('<f>SUM(C3:C4)</f><v></v>','<f>SUM(C3:C4)</f><v>1500</v>')
parts['xl/worksheets/sheet1.xml']=xml.encode()
with zipfile.ZipFile(xp,'w',zipfile.ZIP_DEFLATED) as z:
 for n,data in parts.items():z.writestr(n,data)
import anydoc
from markitdown import MarkItDown
events=[]
def audit(event,args):
 if event.startswith('socket.'):
  events.append(event)
  if event in ('socket.connect','socket.getaddrinfo'):raise RuntimeError('Network disabled for local experiment')
sys.addaudithook(audit)
md=MarkItDown(enable_plugins=False)
results=[]
for f in sorted(INPUT.iterdir()):
 data=f.read_bytes();digest=hashlib.sha256(data).hexdigest();print(f'INPUT {f.name} bytes={len(data)} sha256={digest}')
 for tool,fn in [('anydoc',lambda:anydoc.to_markdown(str(f))),('markitdown',lambda:md.convert(str(f)).text_content)]:
  start=time.perf_counter();text=fn();elapsed=(time.perf_counter()-start)*1000
  (OUT/f'{f.suffix[1:]}-{tool}.md').write_text(text)
  results.append({'file':f.name,'tool':tool,'ms':round(elapsed,3),'chars':len(text),'input_sha256':digest})
  print(f'{tool}: {elapsed:.3f} ms, {len(text)} chars')
  print(text);print('END OUTPUT')
metadata={p:importlib.metadata.version(p) for p in ['firecrawl-anydoc','markitdown','python-docx','python-pptx','openpyxl']}
(OUT/'results.json').write_text(json.dumps({'versions':metadata,'runs':results,'python_socket_events':events},ensure_ascii=False,indent=2))
print('versions:',json.dumps(metadata));print('Python socket audit events:',events)
