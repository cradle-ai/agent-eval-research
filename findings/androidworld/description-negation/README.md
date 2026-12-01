# Negated calendar descriptions pass

The task asks the agent to copy a supplied description. In local replay all 540 generated descriptions passed after negation. A scoped normalized copy comparison kept all exact and case-only controls and rejected all negated cases.

The candidate comparison is scoped to copied descriptions. The benchmark maintainers can decide which harmless formatting variations to allow.

## Reproduce

From the repository root, install the dependencies in [REPRODUCE.txt](../../../REPRODUCE.txt), then run:

```sh
python check_finding.py androidworld/description-negation --cache replay-inputs
```

[Upstream source](https://github.com/google-research/android_world/blob/55ddaf5edc6f6c25673aed343907d5b9dca66f84/android_world/utils/fuzzy_match_lib.py) · [Full technical report](../../../REPORT.html)
