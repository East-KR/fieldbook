"""Verify this fixture's observations, including known losses; not a general score."""
from pathlib import Path
import json,argparse,re
def verify(out):
    result=json.loads((out/'result.json').read_text());obs=result['observations']
    assert result['source']['docx']['table_count']==2
    assert result['source']['docx']['nested_table_count']==1
    visual=['A_TL','B_TR','C_BL','D_BR'];reverse=['D_BR','B_TR','C_BL','A_TL']
    assert obs['anydoc']['reverse_order']==reverse
    assert obs['anydoc']['visual_order']==visual
    assert obs['markitdown']['reverse_order']==obs['markitdown']['visual_order']==visual
    positions=lambda name:sorted(result['source']['slides'][name]['creation'],key=lambda x:x['text'])
    assert positions('creation-reverse.pptx')==positions('creation-visual.pptx')
    print('PASS: same slide text/coordinates; creation-order-only difference isolated')
    model=json.loads((out/'docx-document-model.json').read_text())
    tables=[];spans=[]
    def walk(blocks):
        for b in blocks:
            if b['kind']=='table':
                tables.append(b)
                for row in b['grid']:
                    for slot in row:
                        if slot['kind']=='origin':
                            spans.append((slot['row_span'],slot['col_span']));walk(slot['blocks'])
    walk(model)
    assert len(tables)==2 and (2,1) in spans and (1,3) in spans
    intermediate=(out/'docx-mammoth-intermediate.html').read_text()
    assert intermediate.count('<table>')==2 and 'rowspan="2"' in intermediate and 'colspan="3"' in intermediate
    for tool in ['anydoc','markitdown']:
        assert all(n==1 for n in obs[tool]['nested_tokens'].values())
        assert obs[tool]['markdown_has_spans'] is False
        x=obs[tool]['xlsx'];assert x['cache_fresh']['has_30']
        assert x['cache_stale']['has_999'] and not x['cache_stale']['has_30']
        assert not x['cache_missing']['has_30'] and not x['cache_missing']['has_999']
        assert all(not s['has_formula'] for s in x.values())
    assert obs['anydoc']['pipe_escaped'] and not obs['markitdown']['pipe_escaped']
    assert all(f['formula']=='=SUM(B3:B4)' and f['expected_sum']==30 for f in result['source']['formulas'].values())
    assert not result['python_socket_events'] and result['model_calls']==0
    for file in ['nested-merge.docx','creation-reverse.pptx','creation-visual.pptx','formula-caches.xlsx']:
        hashes=[r['input_sha256'] for r in result['runs'] if r['file']==file]
        assert len(hashes)==2 and len(set(hashes))==1
    print('PASS: source/model retain nested table and spans; final Markdown loses them')
    print('PASS: both converters preserve stale 999, fresh 30, and missing-cache absence')
    print('PASS: same SHA256 per tool; Python socket events 0; model calls 0')
    print('These PASS checks confirm reproducible observations, including failures in output fidelity.')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('out',type=Path);verify(p.parse_args().out)
