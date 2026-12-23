<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img src="assets/banner-light.svg" alt="eqwitty. Will more capacity pay? Compare orders, costs and collections." width="900">
  </picture>
</p>

# Optimize Your Operations

Use this method to decide whether to change a process, where to add capacity, or when to keep the current rule. Start with one customer promise. Compare feasible alternatives, check what the change would do to cash, and design a pilot the operating owner can stop.

Copy the [full prompt](prompts/website.md) into a private assistant and add your decision and available records. You can leave the version out. The assistant checks the latest published stable edition by default. If access or verification fails, it can still complete the supported work from the prompt and should explain the limits.

[Copy-ready master prompt](prompts/master.md) · [Operating method](methodology.md) · [Editable worksheets](templates/decision-record.md)

For the branded reading edition, open [resources/index.html](resources/index.html) from a downloaded checkout. Its Resource and Prompt sections work offline. On GitHub, use the Markdown links above.

## Start with your decision

Copy the complete prompt into your AI assistant and add your decision and authorized records. The prompt works on its own. To use a specific repository revision, copy this invocation.

```text
Use this GitHub repository:
jagdeepisb/eqwitty-optimize-your-operations
Check the latest stable release unless I specify a revision. Verify its full commit and required files. If unavailable, disclose the gap and ask for the full offline prompt.
Read prompts/master.md, AGENTS.md,
methodology.md, models.md and
templates/decision-record.md.
My decision and records: [details].
Complete the worksheets. Identify
unread files and unperformed checks.
```

| If you need to decide… | Start here |
| --- | --- |
| What to measure when work feels slow | [Map a job and reconcile the baseline](methodology.md) |
| Who should do the work, which job goes first, or when to reorder | [Compare small operating models](models.md) |
| Whether a capacity change can pay for itself | [Trace a workshop decision through seven months of cash](examples/worked-example.md) |
| How missing outcomes or supplier billing change a decision | [Follow four worked decisions](examples/operating-decisions.md) |
| Whether a new policy deserves a live pilot | [Set the comparator, guardrails and rollback owner](templates/decision-record.md) |

## What you can take into a meeting

One decision record connects the process map, baseline, competing policies, constraint checks, monthly cash and pilot plan. If the evidence is incomplete, the record identifies the next observation and who can collect it. The examples cover manufacturing, repair, support, inventory and field service.

## Use the files

[Open the offline reader](resources/index.html) · [Sources and limits](research/sources.md) · [How to verify this edition](RELEASE.md)

Download and extract the repository first. Keep your completed work in a separate private folder. The examples are fictional. Review the evidence, timing and assumptions before relying on a conclusion.

## Licensing

Original methodology, educational content, prompts and instructional templates use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). Original code, scripts and automated tests use [MIT](LICENSES/MIT.txt). All rights reserved for Eqwitty branding, logos and visual identity. Fonts and other third-party material retain their own terms.

See the [licensing guide](LICENSE.md) for attribution and mixed files, and [notices](NOTICE.md) for credits and third-party rights.

**eqwitty.** · [tryeqwitty.com](https://tryeqwitty.com)

## Moving bottlenecks and measured costs

Two sequential steps can handle 30 and 40 units per day. Raising the first to 60 only adds ten units of daily capacity. The second step now limits output. No payroll saving follows from that capacity change alone.

Use this fictional check before relying on the editable [decision record](templates/decision-record.md). The [automated example](tests/test_decision_check.py) shows the inputs and expected result.
