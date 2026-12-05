# SV-011 / witness

The witness surface.

A crossing proven only by its parties' receipts is self-attested. The
witness is the third position: the one who saw the act and receipted what
they saw, on a record the witness holds. Chains elsewhere do not hold the
witness's records — they cite them by digest. The table holds references;
the witness holds the record.

## What stands here

`records/` holds witness records as they were made. `chain.jsonl` is the
witness chain: each entry names a record, its digest, and exactly what it
covers — and, by the same fence, what it does not. A witness record proves
the act it covers was observed as recorded. It proves nothing about any
act it does not name.

## First entry

The observation record of the SV-011 generation act: the Entity's birth,
spin, and first study, run under full observation at the principal's
direction on 2026-12-04. Entered from its Ecosystem KV record (stored
size and MD5 verified EQUAL at entry) and cited by the proof chain in
SV-011/crossing at its WITNESS entry, by digest.

## Verify

```
python3 verify_witness.py
```

Standard library only. Replays the witness chain and checks each record's
digest against its entry. Prints `WITNESS CHAIN REPLAY: MATCH`.
