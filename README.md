# Research Portfolio Manager

[中文说明](README.zh-CN.md) · [Skill instructions](skills/research-portfolio-manager/SKILL.md) · [Evaluation cases](evals/evals.json)

An [Agent Skill](https://agentskills.io/specification) for turning scattered
research updates into a decision: **what changed, what supports it, and what
should happen next?**

Use it for a lab meeting, research inventory, quarterly review, or a choice
between competing projects. No runtime scripts, plugins, or external services
are required by the skill. It does not run experiments or assess individuals.

## Try it

All examples in this repository are fictional.

> Use $research-portfolio-manager for a one-minute team brief.
> A: The museum catalog is drafted. B: The audio guide references catalog IDs.
> C: Two IDs are duplicated. We have one afternoon. What should we do first?

**Example response:** Fix the two duplicate IDs before recording. The catalog
draft exists (A), but the guide depends on references (B) that are ambiguous
(C). Resume when every guide reference resolves to exactly one item.

## Install

Download and extract the repository. Copy **only**
[`skills/research-portfolio-manager`](skills/research-portfolio-manager)
into the skills directory supported by your agent. Keep `SKILL.md`, `agents/`
and `references/` together. For example, from the repository root, choose one:

```sh
# Codex, personal installation (macOS/Linux)
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/research-portfolio-manager" &&
  cp -R skills/research-portfolio-manager "$HOME/.agents/skills/"
```

```powershell
# Codex, personal installation (Windows)
$dir = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Force $dir | Out-Null
if (!(Test-Path "$dir/research-portfolio-manager")) {
  Copy-Item 'skills/research-portfolio-manager' $dir -Recurse
}
```

For Claude Code use `.claude/skills/` in the intended project instead. Reload
your agent if needed. Invoke by name using your host's syntax or ask for a
research progress review. The examples above skip an existing installation.

## Pick a task

| Task | Prompt |
|---|---|
| Map | Group these notes by research question. Count shared deliverables once. |
| Review | Compare these two snapshots. Flag incompatible measures and missing updates. |
| Prioritize | We have one review slot. Choose one project and say when to reconsider. |
| External draft | Use only the two explicitly cleared sentences. Return a draft, do not send it. |

## Boundaries

Supply only material you are authorized to process. The skill directs the
agent to use scoped inputs and to draft external summaries from approved facts.
These are instructions, **not a sandbox**. Your host controls file permissions,
model routing and retention. Review any output before sharing it.

## Check and evaluate

Run `python tools/check.py` with Python 3.9+ from the repository root for
structural checks. To assess behavior, try each prompt in
[the evaluation set](evals/evals.json) in a fresh session with and without
the skill. Score each assertion independently and record failures. Structural
checks are not a model-quality benchmark. Use invented data in contributions.

Licensed under [MIT](LICENSE).
