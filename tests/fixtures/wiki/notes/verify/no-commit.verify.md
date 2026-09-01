---
verifies: wiki/clean.md
audited: 2026-09-01
auditor: fresh session
batch: fixture-a
---

An audit record that names a real page but never says which state of it was
read. Nothing can make this record expire, so it certifies `wiki/clean.md`
forever, including every version of it nobody has audited yet.

| Check | Verdict | Evidence |
| --- | --- | --- |
| no primary sources | pass | `raw/clean-source.txt` is primary |
