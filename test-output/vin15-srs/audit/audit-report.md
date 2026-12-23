# SRS audit report

Source: `VIN15-SRS-pilot.docx`

```
imported VIN15-SRS-pilot.docx -> audit
paragraphs 36 | tables 16 (UC tables 5) | images 3
registers: 20 BR, 33 MSG | catalog: 5 UC | files: 7
```
## Summary

The document under audit is evidence, not the standard: findings marked Standards apply to any SRS; findings marked Convention only say that the file differs from the layout inferred from it, and the author decides.

| Check | Errors | Warnings | Basis |
|---|---|---|---|
| UC specs (uc-fpt) | 0 | 8 | Standards (UC practice: one primary actor, secondary = external objects, Description form, flows); layout is a convention |
| BR/MSG references (srs-br-msg) | 0 | 0 | Standards (every cited id registered, unique ids); message-type vocabulary is a convention |
| Screen specs (srs-screen-spec) | 0 | 0 | Convention inferred from this document (screen layout); UC mapping is a standard traceability rule |
| Overall tables (srs-overall) | 0 | 1 | Standards (consistent names and ids across sections); table layouts are conventions |
| NFR (srs-nfr) | 0 | 0 | Standards (unique ids, 'shall', measurable); id prefixes are a convention |
| Catalog vs section 2 (cross-check) | 0 | 0 | Standards (traceability between catalog and specs) |
| Word structure: empty heading paragraphs | 0 | 0 | Document hygiene |


## UC specs (uc-fpt): PASS - 2 UC(s), 0 error(s), 3 warning(s)

WARN (8, grouped by kind):
- **8 x** Alternative Flow '...' is a failure but cites no message (MSGnn) for what the user sees
  - e.g. 2.1.1 Extract Acceptance Letter Data, 2.1.2 Submit Internship Registration, 2.1.3 Review Internship Registration, ... (5 units)

## BR/MSG references (srs-br-msg): see output

## Screen specs (srs-screen-spec): PASS - 3 screen(s) (3 group headings skipped), 0 error(s), 0 warning(s)

## Overall tables (srs-overall): PASS - 0 error(s), 1 warning(s)

WARN (1, grouped by kind):
- screen spec 'internship review' missing from the authorization matrix

## NFR (srs-nfr): see output

## Catalog vs section 2: 5 catalog UCs, 5 specs
