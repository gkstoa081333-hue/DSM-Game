#!/usr/bin/env python3
"""tools/we_*.py 의 보기별 해설(WE: id → 오답 순서대로 해설 3개)을 data/questions.json의 'we'에 넣음. 실행 후 python3 build.py"""
import json, pathlib, importlib.util
root = pathlib.Path(__file__).resolve().parent.parent
WE = {}
for f in sorted((root / 'tools').glob('we_*.py')):
    spec = importlib.util.spec_from_file_location(f.stem, f); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    dup = set(WE) & set(m.WE)
    assert not dup, f"{f.name}: 중복 ID {dup}"
    WE.update(m.WE)
p = root / 'data/questions.json'
data = json.loads(p.read_text(encoding='utf8'))
ids = {q['id'] for q in data['questions']}
unknown = set(WE) - ids
assert not unknown, f"없는 문항 ID: {sorted(unknown)}"
for q in data['questions']:
    if q['id'] in WE: q['we'] = WE[q['id']]
missing = [q['id'] for q in data['questions'] if 'we' not in q]
p.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding='utf8')
print(f"보기 해설 반영: {len(WE)}문항, 남은 문항: {len(missing)} {missing[:10]}")
