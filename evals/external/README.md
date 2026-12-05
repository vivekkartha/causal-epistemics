# External workbook witness

The [target skill's workbook contract](https://github.com/anthropics/skills/blob/1780c5e5a552fd4d1c9d6a7b0cab26b0c2bef064/skills/xlsx/SKILL.md) says derived cells should be formulas and should respond when their inputs change. This fixture tests the behaviour, not the formula spelling. It was constructed from that contract, not the target's existing tests. It is public development evidence, **not an unseen agent holdout**.

Run `python3 evals/external/workbook_witness.py` with openpyxl and LibreOffice available. Use `--artifacts /path/to/new-directory` to keep the generated and recalculated workbooks. All observations come from the recalculated file. Each case is on its own worksheet and formulas use only cells in that sheet. The expected total is calculated independently from the stated input values.

| Scenario | Product | Valid alternative | Hardcoded total | Wrong quantity cell |
| --- | ---: | ---: | ---: | ---: |
| Initial display | 30 | 30 | 30 | 30 |
| Change only quantity | 40 | 40 | 30 | 30 |
| Change only price | 33 | 33 | 30 | 33 |
| Change formatting only | 30 | 30 | 30 | 30 |
| Set quantity to zero | 0 | 0 | 30 | 30 |

Initial displayed value cannot separate these four implementations. Changing price alone still cannot catch a wrong quantity reference. Changing quantity catches both seeded faults; the format-only contrast and alternate formula prevent a check from enforcing differences that do not affect the total. The witness fails without emitting a result if recalculation fails, an observation is missing, or the controls do not separate as specified. This is bounded evidence about the seeded workbook behaviours, not evidence that a model will design this test or that the skill improves agent performance.
