from pathlib import Path
import json,argparse
def verify(root):
    d=json.loads((root/'result.json').read_text())
    def data(r):return json.loads(r['result']['content'][0]['text'])
    assert len(d['hook_events'])==7
    assert {e['harness'] for e in d['hook_events']}=={'claude_code','codex_cli'}
    assert d['before_approval']==[]
    assert d['review_edit']['draft']!=d['review_edit']['approved']
    assert data(d['client_claude'][2])['returned']==data(d['client_codex'][1])['returned']==1
    assert {k:len(v) for k,v in d['cli_scope'].items()}=={'project-a':2,'project-b':1,'project-c':2}
    b=d['project_b_mcp'];assert data(b[1])['returned']==0 and data(b[2])['returned']==1
    assert data(b[4])['returned']==1 and data(b[5])['returned']==0
    assert d['after_delete_attempt']['id']==data(b[3])['id']
    assert d['failures']['delete_command']['code']==0
    assert all(d['failures'][k]['code']!=0 for k in ['wrong_trace','approve_again','approve_rejected'])
    assert d['after_supersede'][2]['result']['isError']
    assert d['after_supersede'][4]['error']['code']==-32000
    assert d['physical_store']=={'memory_rows':4,'superseded_rows':1,'mode':'0o600'}
    assert d['model_calls']==d['evaluator_calls']==0
    print('PASS: 7 normalized events from synthetic Claude/Codex hook payloads')
    print('PASS: draft hidden, edited approval visible to both test MCP clients')
    print('PASS: B default query0; explicit A query1/direct ID readable; scope is a filter')
    print('PASS: same-remote clone C CLI2 but MCP path lookup0; nested A path1')
    print('PASS: unsupported CLI delete prints help/exit0 and leaves memory unchanged')
    print('PASS: replacement hides old memory but DB keeps 4 rows, 1 superseded, mode0600')
    print('PASS: real evaluator/model calls0; automatic learning and actual agent-app recall untested')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('run',type=Path);verify(p.parse_args().run)
