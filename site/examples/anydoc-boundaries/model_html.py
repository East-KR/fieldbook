"""Minimal escaped HTML alternative for this table-only synthetic model.

This is a Fieldbook proof of concept, not an AnyDoc-provided HTML exporter.
It does not support lists, rich text, assets, links, styles, or other block types.
"""
from pathlib import Path
import json,html,argparse
def render(blocks):
    parts=[]
    for b in blocks:
        if b['kind']=='table':
            rows=[]
            for row in b['grid']:
                cells=[]
                for s in row:
                    if s['kind']=='covered':continue
                    cells.append(f'<td rowspan="{int(s["row_span"])}" colspan="{int(s["col_span"])}">'+render(s['blocks'])+'</td>')
                rows.append('<tr>'+''.join(cells)+'</tr>')
            parts.append('<table>'+''.join(rows)+'</table>')
        elif b['kind'] in ['paragraph','heading']:parts.append('<p>'+html.escape(b.get('text',''))+'</p>')
    return ''.join(parts)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('model',type=Path);p.add_argument('out',type=Path);args=p.parse_args()
    body=render(json.loads(args.model.read_text()))
    args.out.write_text('<!doctype html><meta charset="utf-8"><title>AnyDoc model table proof</title><style>body{font:17px/1.6 system-ui;background:white;color:#243344;padding:30px}table{border-collapse:collapse;margin:12px 0}td{border:1px solid #bcc7d2;padding:12px}p{margin:8px 0}</style><h1>AnyDoc 문서 모델을 HTML로 그린 실험</h1><p>Fieldbook의 최소 exporter예요. Office 원본 화면이나 AnyDoc 공식 HTML 출력이 아니에요.</p>'+body)
