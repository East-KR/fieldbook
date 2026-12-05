from pathlib import Path
import pypdfium2 as pdfium,json,importlib.metadata
r=Path(__file__).resolve().parent;doc=pdfium.PdfDocument(r/'outputs/library.pdf');result={'pypdfium2':importlib.metadata.version('pypdfium2'),'pages':[]}
for i in range(len(doc)):
    page=doc[i];tp=page.get_textpage();text=tp.get_text_range()
    result['pages'].append({'page':i+1,'size_points':page.get_size(),'text':text})
    page.render(scale=0.9).to_pil().save(r/f'shots/pdf-{i+1}.png')
    tp.close();page.close()
doc.close();(r/'outputs/pdf-proof.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
