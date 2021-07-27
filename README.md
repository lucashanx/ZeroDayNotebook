# ZeroDayNotebook

ZeroDayNotebook is a personal research companion that mimics the slow, day-by-day progress of an engineer casually exploring new security surfaces.

## Idea
This solo project emulates a private notebook that captures random zero-day hunting notes, project sparks, and method sketches. Content is generated through curated templates, and every entry feels like a hacker’s log drafted over several evenings. The end goal is a CLI-driven toolkit where each run can seed new research threads, document findings, and inspect past progress.

## What to Expect
- Lightweight Python scripts with a CLI switch to append, summarize, or rehydrate entries.
- A fake dataset to inspire work on web2 and web3 topics evenly.
- Gradual additions simulating weekly commits from the start date.

## Roadmap
1. Build a note model with metadata for time, stack, and inspiration tags.
2. Craft helper utilities that rotate between web2 and web3 experiments.
3. Supply a document generator that mixes tools/trade/science prompts before a day of experimentation.
4. Expand docs and templates so each run feels like a small, believable commit.

## Usage sketch
- `python cli.py --action seed` to mix a template, create a note, and view the payload in the terminal.
- `python cli.py --action summary` prints stack counts while still keeping the notebook in memory.
- `python cli.py --action dump` dumps whatever entries exist in the running session for quick sanity checks.

## Code layout
- `src/notebook.py` defines `Note` and `Notebook` plus basic summaries so the models stay tiny and inspectable.
- `src/inspiration.py` biases between web2 and web3 moods to make each evening feel either SaaS or blockchain adjacent.
- `src/templates.py` pulls the JSON prompts from `data/templates.json` so future helpers can pick new sparks without reruns.

## Development Notes
- Each commit will look like a human tinkering between real-life obligations.
- Commits follow a timeline after `2021-07-11T17:28:18` with random timestamps.
- Facade usages such as simple JSON storage, Markdown exports, and CLI prompts keep things manageable without needing to run heavy builds.
