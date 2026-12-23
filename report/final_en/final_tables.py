"""Render the final tables from archived results. Run with Python 3.10+."""
import csv
import json
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DATA = ROOT / 'juliet_full/analysis/deadfree'

def fmt(v, scale=1):
    if v is None:
        return '--'
    return str((Decimal(str(v))*scale).quantize(Decimal('0.001'), rounding=ROUND_HALF_UP))

quality = {r['key']:r for r in json.loads((DATA/'deadfree_quality.json').read_text())['methods']}
with (DATA/'latency_deadfree.csv').open() as f:
    timing = {r['quality_key']:r for r in csv.DictReader(f) if r['role']=='primary'}
rows = []
for group, names in [
    ('Hosted', ['DeepSeek','Jev']), ('Local', ['Qwen','Intern']),
    ('Fine-tuning and read-out', ['readout_l4d','lora_L1','lora_L3','lora_l4d','lora_l4d_opt']),
    ('Transfer and static analysis', ['vulnllmr','linevul','grep_v0','cppcheck','infer','codeql','clang_sa']),
    ('Execution references', ['asan_lsan','dynamic_enhanced'])]:
    rows.append(r'\midrule\multicolumn{10}{l}{\emph{'+group+r'}}\\')
    labels = dict(zip('readout_l4d lora_L1 lora_L3 lora_l4d lora_l4d_opt vulnllmr linevul grep_v0 cppcheck infer codeql clang_sa asan_lsan dynamic_enhanced'.split(), ['Frozen Qwen L4-D','Unit LoRA L1','Unit LoRA L3','FT L4-D (full)','FT L4-D (pruned)','VulnLLM-R','LineVul','grep','Cppcheck','Infer','CodeQL','Clang SA','ASan/LSan','Enhanced']))
    for name in names:
        keys = [name] if name in labels else [k for k in quality if k.startswith(name.lower()+'_') and quality[k]['role']=='primary']
        for k in keys:
            r=quality[k]
            assert r['n']==2656 and r['tp']+r['fn']==r['tn']+r['fp']==1328
            line=[labels.get(k, name+' '+k.split('_')[-1].replace('l4d','L4-D')),str(r['fp']),str(r['fn'])]
            # Recompute from integer counts to avoid rounding a four-decimal export twice.
            tp, fp, tn, fn = (r[m] for m in ('tp', 'fp', 'tn', 'fn'))
            pos = 2*tp/(2*tp+fp+fn)
            neg = 2*tn/(2*tn+fp+fn)
            metrics = [tp/(tp+fp) if tp+fp else None, tp/(tp+fn), pos, (pos+neg)/2]
            assert abs(metrics[-1]-r['macro_f1']) < 0.000051
            line.extend(map(fmt, metrics))
            line.append('['+', '.join(map(fmt,r['macro_f1_ci']))+']')
            line.extend([fmt(timing[k][m]) if k in timing else '--' for m in ['median_s','p90_s']])
            rows.append(' & '.join(line)+r' \\')
(HERE/'tables/df_rows.tex').write_text('\n'.join(rows)+'\n')
ids={p['pair_id'] for p in json.loads((ROOT/'splits/test_pairs_180.json').read_text())['pairs']}
judgments=[json.loads(l) for l in (ROOT/'runner/runs/secvul_judge/judge_results.jsonl').read_text().splitlines()]
assert len(ids)==180
rows=[]
for key,name in [('deepseek-flash_off','DeepSeek Flash'),('deepseek-pro_off','DeepSeek Pro'),('mimo-flash_off','MiMo Flash'),('minimax-m3.1-flash_default','MiniMax M3.1 Flash'),('qwen3-vl-4b_default','Qwen3-VL-4B')]:
    cells=[]
    for mode in ('off','on'):
        data=[r for r in judgments if r['pair_id'] in ids and r['arm']==key+'_context_'+mode]
        assert len(data)==len({r['pair_id'] for r in data})==(110 if key.startswith('qwen') else 180)
        cells.extend([sum(r['strict_verdict']=='pass' for r in data),sum(r['verdict'] in ('equivalent','valid_alternative') for r in data)])
    rows.append(' & '.join(map(str,[name,len(data)]+cells))+r' \\')
(HERE/'tables/repair_rows.tex').write_text('\n'.join(rows)+'\n')
