# A correct table passes in the wrong section

The task explicitly requires placing the table in Main Results. The grader awarded full credit for all four tested placements in other sections and for a document with only the table. An altered cell failed.

This test runs the published document comparator on controlled DOCX artifacts. It covers this OSWorld task revision.

## Reproduce

From the repository root, install the dependencies in [REPRODUCE.txt](../../../REPRODUCE.txt), then run:

```sh
python check_finding.py osworld/table-placement --cache replay-inputs
```

[Upstream source](https://github.com/xlang-ai/OSWorld/blob/98c0c7082d428ab7c713446b7e740b9c502374d9/evaluation_examples/examples/multi_apps/00fa164e-2612-4439-992e-157d019a8436.json) · [Full technical report](../../../REPORT.html)
