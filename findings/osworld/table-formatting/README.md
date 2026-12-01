# Changed table formatting still gets full credit

The task asks to preserve the source format. The grader accepted the restyled table with 36-point magenta text and rejected an altered cell value.

This test uses the published reference DOCX and document comparator. The other table behaviors remain outside this case.

## Reproduce

From the repository root, install the dependencies in [REPRODUCE.txt](../../../REPRODUCE.txt), then run:

```sh
python check_finding.py osworld/table-formatting --cache replay-inputs
```

[Upstream source](https://github.com/xlang-ai/OSWorld/blob/98c0c7082d428ab7c713446b7e740b9c502374d9/evaluation_examples/examples/multi_apps/81c425f5-78f3-4771-afd6-3d2973825947.json) · [Full technical report](../../../REPORT.html)
