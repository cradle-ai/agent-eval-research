# Valid arithmetic can fail and a negative share can pass

The archived Canon response correctly explained 58 of 1,949 items, about 2.98%. The grader awarded zero and the human rater marked success. In both tested versions, adding correct supporting counts failed and a negative share of the same magnitude passed across all 13 categories.

AgentRewardBench supplied the archived run and human label. The historical grader's exact chart precision is unavailable. The checks exercise both rounded and unrounded chart inputs.

## Reproduce

From the repository root, install the dependencies in [REPRODUCE.txt](../../../REPRODUCE.txt), then run:

```sh
python check_finding.py workarena/dashboard-percentages --cache replay-inputs
```

[Upstream source](https://github.com/ServiceNow/WorkArena/blob/ea8462dc96001c0a37d0ecc4e626f9c1339ee85f/src/browsergym/workarena/tasks/dashboard.py) · [Full technical report](../../../REPORT.html)
