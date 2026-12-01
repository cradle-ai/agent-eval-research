# Cradle Research

We build and test training environments for AI agents.

## When a better agent answer gets a worse score

In an archived WorkArena run, an agent correctly calculated a dashboard share and got zero reward. In a separate AndroidWorld experiment, a grader accepted 540 calendar entries whose main clause was reversed. This audit also covers recipe deletion and OSWorld document grading.

- [Read the research report](REPORT.html)
- [Reproduce the results](REPRODUCE.txt)
- [Inspect the evidence and pinned sources](results.json)

Archived scores and human judgments come from AgentRewardBench. The additional replay cases are controlled experiments. See the report for prior work, exact denominators, and limits.

## Findings

- [Finite series pass a repeat-forever task](findings/androidworld/repeat-forever/)
- [Negated calendar descriptions pass](findings/androidworld/description-negation/)
- [Matching recipe deletions can lose credit](findings/androidworld/recipe-deletion/)
- [Valid arithmetic can fail and a negative share can pass](findings/workarena/dashboard-percentages/)
- [A correct table passes in the wrong section](findings/osworld/table-placement/)
- [Changed table formatting still gets full credit](findings/osworld/table-formatting/)

Run `python check_finding.py all --cache replay-inputs` to verify all six findings. [The original release remains available at v1.0.0](https://github.com/cradle-ai/agent-eval-research/releases/tag/v1.0.0).

## Citation

Vismay Shrouty, Cradle Research. *When a Better Agent Answer Gets a Worse Score* (2026).
