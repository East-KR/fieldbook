"""Convert exactly the same synthetic bytes with both pinned Python packages."""
from pathlib import Path
import argparse,json,sys,hashlib,importlib.metadata,platform,re,zipfile
from xml.etree import ElementTree as ET

def dump_blocks(blocks):
    out=[]
    for b in blocks:
        d={'kind':b.kind}
        if b.content:d['text']=''.join(i.text or '' for i in b.content)
        if b.table:
            d['header_rows']=b.table.header_rows;d['grid']=[]
            for row in b.table.grid:
                line=[]
                for slot in row:
                    c={'kind':slot.kind}
                    if slot.cell:c.update(col_span=slot.cell.col_span,row_span=slot.cell.row_span,blocks=dump_blocks(slot.cell.blocks))
                    else:c.update(origin_row=slot.origin_row,origin_col=slot.origin_col)
                    line.append(c)
                d['grid'].append(line)
        out.append(d)
    return out

def compare(inputs,out):
    import anydoc,mammoth
    from markitdown import MarkItDown
    from pptx import Presentation
    from openpyxl import load_workbook
    out.mkdir(parents=True,exist_ok=True)
    events=[]
    def audit(event,args):
        if event.startswith('socket.'):
            events.append(event)
            if event in ['socket.connect','socket.getaddrinfo']:raise RuntimeError('Network blocked in synthetic comparison')
    sys.addaudithook(audit)
    md=MarkItDown(enable_plugins=False);runs=[];texts={}
    for path in sorted(inputs.iterdir()):
        if path.suffix not in ['.docx','.pptx','.xlsx']:continue
        data=path.read_bytes();digest=hashlib.sha256(data).hexdigest()
        assert not (path.name in ['sample.docx','sample.pptx','sample.xlsx']),'Use the new boundary fixtures, not an unrelated directory'
        for tool,convert in [('anydoc',lambda:anydoc.to_markdown_bytes(data,ocr='reject')),('markitdown',lambda:md.convert(str(path)).text_content)]:
            text=convert();texts[path.name,tool]=text
            (out/(path.name+'.'+tool+'.md')).write_text(text)
            runs.append({'file':path.name,'tool':tool,'input_sha256':digest,'output_chars':len(text)})
            print('\nFILE',path.name,'TOOL',tool);print(text)
        if path.suffix=='.docx':
            model=dump_blocks(anydoc.to_document(data).blocks)
            (out/'docx-document-model.json').write_text(json.dumps(model,ensure_ascii=False,indent=2)+'\n')
            with path.open('rb') as f:raw_html=mammoth.convert_to_html(f).value
            (out/'docx-mammoth-intermediate.html').write_text(raw_html)
    norm=lambda s:s.replace('\\_','_')
    observations={}
    for tool in ['anydoc','markitdown']:
        d=norm(texts['nested-merge.docx',tool])
        order=lambda name:re.findall(r'[ABCD]_(?:TL|TR|BL|BR)',norm(texts[name,tool]))
        x=norm(texts['formula-caches.xlsx',tool])
        sheets={}
        for name in ['cache_fresh','cache_stale','cache_missing']:
            segment=x.split('## '+name,1)[1].split('\n## ',1)[0]
            sheets[name]={'total_line':next((line for line in segment.splitlines() if 'TOTAL' in line),None),'has_formula':'SUM(B3:B4)' in segment,'has_30':bool(re.search(r'\b30(?:\.0)?\b',segment)),'has_999':bool(re.search(r'\b999(?:\.0)?\b',segment))}
        observations[tool]={'nested_tokens':{t:d.count(t) for t in ['NEST_BEFORE','INNER_KEY','CODE_A','NEST_AFTER']},'pipe_escaped':'A \\| B' in d,'markdown_has_spans':bool(re.search(r'rowspan|colspan',d,re.I)),'reverse_order':order('creation-reverse.pptx'),'visual_order':order('creation-visual.pptx'),'xlsx':sheets}
    structures={}
    for name in ['creation-reverse.pptx','creation-visual.pptx']:
        prs=Presentation(inputs/name)
        shapes=[{'text':s.text,'left':s.left,'top':s.top} for s in prs.slides[0].shapes if s.has_text_frame]
        structures[name]={'creation':shapes,'geometric_row_major':[s['text'] for s in sorted(shapes,key=lambda s:(s['top'],s['left']))]}
    formulas={}
    wb_f=load_workbook(inputs/'formula-caches.xlsx',data_only=False);wb_v=load_workbook(inputs/'formula-caches.xlsx',data_only=True)
    for ws in wb_f:
        formulas[ws.title]={'B3':ws['B3'].value,'B4':ws['B4'].value,'formula':ws['B5'].value,'cached_B5':wb_v[ws.title]['B5'].value,'expected_sum':ws['B3'].value+ws['B4'].value,'merged':[str(m) for m in ws.merged_cells.ranges]}
    with zipfile.ZipFile(inputs/'nested-merge.docx') as z:xml=ET.fromstring(z.read('word/document.xml'))
    ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    docx_source={'table_count':len(xml.findall('.//w:tbl',ns)),'nested_table_count':len(xml.findall('.//w:tc/w:tbl',ns)),'gridSpan_values':[e.attrib for e in xml.findall('.//w:gridSpan',ns)],'vMerge_values':[e.attrib for e in xml.findall('.//w:vMerge',ns)]}
    result={'python':platform.python_version(),'versions':{p:importlib.metadata.version(p) for p in ['firecrawl-anydoc','markitdown','python-docx','python-pptx','openpyxl','mammoth','markdownify','pandas']},'runs':runs,'observations':observations,'source':{'docx':docx_source,'slides':structures,'formulas':formulas},'python_socket_events':events,'model_calls':0,'timings':'not measured in boundary comparison'}
    (out/'result.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print('\nOBSERVATIONS');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('inputs',type=Path);p.add_argument('out',type=Path);args=p.parse_args();compare(args.inputs,args.out)
