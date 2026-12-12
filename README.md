![Final Polish. A proofreader rescues a zero mistakenly displayed as a missing score.](docs/final-polish.svg)

# Final Polish

An Agent Skill for reviewing a real task, making the smallest useful improvement, and checking it against the original goal. It includes practical prompts, a tested score-formatting example, and a ready-to-install skill.

[Install](#install) · [Try it](#try-it) · [Skill](skills/final-polish/SKILL.md) · [AGENTS.md](integrations/AGENTS.md) · [Download](https://github.com/detasar/final-polish/releases/latest/download/final-polish.zip)

Two views repeat a score rule. Share it without losing **zero**. The input is a number or `null`, which means missing.

| Approach | Score `8` | Score `0` | Missing `null` |
| --- | --- | --- | --- |
| Both original views use `score === null ? '—' : String(score)` | `8` | `0` | `—` |
| Tempting helper uses `String(score \|\| '—')` | `8` | `—` | `—` |
| Shared helper uses `String(score ?? '—')` | `8` | `0` | `—` |

Zero catches the shortcut that the ordinary case misses. Both views can use the shared helper without changing their layout. [Executable example](examples/score.mjs).

## Install

For Codex with the Skills CLI

```sh
npx skills add detasar/final-polish --skill final-polish -a codex
```

Or manually copy this repository's `skills/final-polish` folder to `~/.agents/skills/final-polish`, with `SKILL.md` directly inside. Inspect an existing installation before replacing it. Skill users need no runtime or dependencies.

For an archive, download [final-polish.zip](https://github.com/detasar/final-polish/releases/latest/download/final-polish.zip) and [SHA256SUMS.txt](https://github.com/detasar/final-polish/releases/latest/download/SHA256SUMS.txt) into the same directory. Run `shasum -a 256 -c SHA256SUMS.txt` there, then extract the verified `final-polish` folder into `~/.agents/skills/`.

**Recommended after installation** · Copy the ready-to-merge [AGENTS.md section](integrations/AGENTS.md) into `~/.codex/AGENTS.md` for personal use across projects, or into a project's `AGENTS.md` for that project only. It invokes `$final-polish` before substantive handoffs with a material simplification or correctness risk, skips routine tasks, and avoids repeated passes. Merge the section into your existing instructions. Running the skill never changes rules for you.

## Try it

Copy this into Codex after installation, with the two score views available.

> Use $final-polish to share the score formatting in the table and card views. Scores are numbers or null for missing. Preserve the approved layout and accessibility. Check 8, 0, and null before and after, and show what you verified.

Final Polish works across code, UI, research, writing, slides, and workflows. It recovers the goal from relevant inputs, compares simpler options, and verifies the smallest authorized improvement. Review-only requests stay read-only. Keeping the original is a valid result.

Explore the [complete skill](skills/final-polish/SKILL.md) and [practice prompts with checkable expectations](examples/practice.md).

Türkçe başlangıç · `$final-polish ile son rötuş yap. Amacı ve sınırları koru, sadeleştir ve sonucu doğrula.`

## What did the replies prove?

A fictional pilot report has 40 invitations and 12 replies received by Friday, with no purchase data.

**Before** · “The campaign proved demand. Response was strong.”

**After** · “By Friday, 12 of 40 invitees had replied (30%). Purchases are unmeasured. Decide whether to test a paid pilot.”

The rewrite preserves the audience count and deadline while removing an unsupported conclusion. Check `12 / 40 = 0.30` against the supplied counts. This establishes a response rate for that reporting window. It does not verify the input counts or establish market demand.

<details>
<summary>Maintainer checks and packaging</summary>

Node.js runs the score example. Python 3.9+ builds the archive using only its standard library.

```sh
node examples/score.mjs
python3 -B scripts/package.py --out /tmp/final-polish-package
```

The example checks both original views, the tempting shortcut, and the recommended helper for scores `8`, `0`, and `null`. It demonstrates those three inputs under the stated number-or-null contract. It does not establish behavior for other inputs, visual quality, or the skill's broader effectiveness.

The packager writes deterministic `final-polish.zip` and `SHA256SUMS.txt`, then checks archive names, bytes, and integrity against the sources. The archive contains only `final-polish/SKILL.md` and `final-polish/agents/openai.yaml`, with fixed metadata and uncompressed entries. Choose an output directory outside the repo. Existing outputs with those two names are replaced.

[CI](.github/workflows/checks.yml) runs the example and package check on pushes and pull requests with read-only contents access. Publication and installation are manual.

</details>

## Origins and license

Final Polish takes its cue from [@gabriel1's article](https://x.com/gabriel1/status/2130749150522114306) and [his follow-up about unintended UI changes](https://x.com/gabriel1/status/2131028820337569838). Its original examples turn that rethink into a scoped practice. Preserve the interface and test a counterexample rather than aiming at a deletion percentage.

[MIT](LICENSE) · 2026 Final Polish Contributors
