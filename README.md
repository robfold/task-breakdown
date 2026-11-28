# Task Breakdown

Turn overwhelming, vague, or repeatedly postponed work into a bounded checklist with one tiny next action.

Task Breakdown is a dependency-free agent skill. It uses the model already running in your agent; it does not call a separate task service or require an API key.

English | [한국어](README.ko.md)

## Why it is different

More support should not mean a longer wall of tasks. Breakdown levels increase depth while every response stays within 3–7 top-level steps and 12 visible leaf actions.

| Feature | What it changes |
|---|---|
| Breakdown levels 1–5 | Scales from a route map to single-action guidance |
| Start now | Places one low-friction action before the plan |
| Observable completion | Makes every leaf action visibly checkable |
| Progressive disclosure | Shows the useful slice now and defers later detail |
| Estimate and priority hints | Adds ranges and order without false precision |
| Safety gate | Keeps consequential work plan-only until facts and authorization are verified |

## Install

```sh
git clone https://github.com/robfold/task-breakdown.git
cd task-breakdown
mkdir -p ~/.agents/skills
cp -R skills/task-breakdown ~/.agents/skills/
```

Restart your agent if the skill does not appear immediately.

## Use

```text
$task-breakdown I keep postponing my tax receipts. Break this down at level 5 and give me one thing I can do in five minutes.
```

```text
$task-breakdown Break our customer workshop preparation into a level 3 checklist with estimate ranges and priorities.
```

The default output is a Markdown checklist with `Start now`, the current checklist, assumptions when needed, and a safety gate for high-risk work.

## Breakdown levels

| Level | Use it for |
|---|---|
| 1 | Seeing the main milestones |
| 2 | Getting a short action plan |
| 3 | Building a practical working checklist |
| 4 | Lowering friction when you feel stuck |
| 5 | Reducing the current slice to very small physical or digital actions |

## Verify

```sh
python3 -m unittest -v tests/test_skill.py
python3 /path/to/skill-creator/scripts/quick_validate.py skills/task-breakdown
```

## Inspiration and independence

This project is inspired by the task-decomposition idea in [Goblin Tools Magic ToDo](https://goblin.tools/ToDo). It is an independent implementation, uses no Goblin Tools code or API, and is not affiliated with or endorsed by Goblin Tools or Skyhook BV.

## License

MIT. Copyright (c) 2026 Rob.
