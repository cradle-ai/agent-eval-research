# Finite series pass a repeat-forever task

The task requires indefinite recurrence. All 28 finite alternatives passed at the pinned revision, and all 14 indefinite controls passed. Comparing the stored recurrence limit rejects all 28 finite cases and preserves the valid controls.

The candidate patch changes only the repeating-event task and adds an upstream-style unit test with an indefinite, count-limited, and date-limited event. See [candidate.patch](candidate.patch). The portable replay validates the grader behavior without an emulator.

## Reproduce

From the repository root, install the dependencies in [REPRODUCE.txt](../../../REPRODUCE.txt), then run:

```sh
python check_finding.py androidworld/repeat-forever --cache replay-inputs
```

[Upstream source](https://github.com/google-research/android_world/blob/55ddaf5edc6f6c25673aed343907d5b9dca66f84/android_world/task_evals/single/calendar/calendar.py) · [Full technical report](../../../REPORT.html)

With AndroidWorld's development dependencies installed, apply the patch from
the root of the pinned checkout:

```sh
git apply /path/to/cradle/findings/androidworld/repeat-forever/candidate.patch
python -m android_world.task_evals.single.calendar.calendar_test
```

The candidate test checks that an indefinite event passes and that both finite
variants fail. The Cradle replay exercises the evaluator at the calendar-row
boundary. The complete AndroidWorld suite requires its own setup.
