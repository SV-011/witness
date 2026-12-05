#!/usr/bin/env python3
"""Verify the witness chain: replay, and the record's digest against entry 1.
Standard library only. Prints WITNESS CHAIN REPLAY: MATCH on success."""
import json, hashlib, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def canon(o): return json.dumps(o, sort_keys=True, separators=(',', ':')).encode()
es = [json.loads(l) for l in open(os.path.join(HERE, 'chain.jsonl')) if l.strip()]
prev, v = 'GENESIS', 'MATCH'
for e in es:
    if e['prev'] != prev or e['hash'] != hashlib.sha256(e['prev'].encode() + canon(e['content'])).hexdigest(): v = 'NON_MATCH'
    prev = e['hash']
ok = v == 'MATCH'
print(('PASS' if ok else 'FAIL'), f'witness chain replay {v} ({len(es)} entries)')
for e in es:
    c = e['content']
    if c.get('act') == 'WITNESS_RECORD':
        data = open(os.path.join(HERE, 'records', c['record']), 'rb').read()
        good = hashlib.sha256(data).hexdigest() == c['sha256'] and hashlib.md5(data).hexdigest() == c['md5'] and len(data) == c['size']
        print(('PASS' if good else 'FAIL'), 'record digest matches chain entry:', c['record']); ok &= good
print('WITNESS CHAIN REPLAY:', 'MATCH' if ok else 'NON_MATCH')
sys.exit(0 if ok else 1)
