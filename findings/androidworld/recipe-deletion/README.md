# Matching recipe deletions can lose credit

In 1,280 of 2,048 generated states restricted to eight affected ingredient slots, leaving matching recipes untouched passed and removing them failed. In the tested repair sweep, all 87 retained slots rejected the unchanged state and accepted correct removal.

The underlying defects were reported in [issue 365](https://github.com/google-research/android_world/issues/365) and [issue 366](https://github.com/google-research/android_world/issues/366). Cradle measured the conditional impact and tested a repair policy.

## Reproduce

From the repository root, install the dependencies in [REPRODUCE.txt](../../../REPRODUCE.txt), then run:

```sh
python check_finding.py androidworld/recipe-deletion --cache replay-inputs
```

[Upstream source](https://github.com/google-research/android_world/blob/55ddaf5edc6f6c25673aed343907d5b9dca66f84/android_world/task_evals/single/recipe.py) · [Full technical report](../../../REPORT.html)
