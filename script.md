# Demo Script: AI-Assisted Development Workflow

> **Duration:** ~5 minutes
> **Goal:** Show the Analyze → Plan → Iterate → Implement → Review cycle with a human in the loop.

---

## 1. Setup / Context (~30s)

**What to show:** The repo structure and how agent configuration works.

Open a terminal in the repo root and show the file tree:

```
copilot-demo/
├── AGENTS.md                        ← shared conventions (the star of the show)
├── CLAUDE.md                        ← "read AGENTS.md" + Claude-specific settings
├── .github/copilot-instructions.md  ← "read AGENTS.md"
├── src/utilz/flatten.py             ← deliberately naive implementation
├── tests/test_flatten.py            ← empty, waiting to be filled
└── pyproject.toml                   ← uv, pytest, ruff
```

**Talking points:**

- "This is a small Python utility library managed with `uv`."
- Open `AGENTS.md` — "This is our single source of truth for agent behavior. Both Claude Code and GitHub Copilot point here. Key conventions: **tests first**, **type hints**, **Google-style docstrings**, **pure functions**."
- Open `flatten.py` — "Here's our starting point. It works, but it's rough. Let's see what an agent finds."

---

## 2. Analyze (~45s)

**Prompt the agent:**

> Analyze the `flatten()` function in `src/utilz/flatten.py`. List every issue you find.

**Expected findings** (the agent should surface most or all of these):

| # | Issue | AGENTS.md convention |
|---|-------|---------------------|
| 1 | No type hints | "All public functions must have full type annotations" |
| 2 | No docstring | "Google-style docstrings on all public functions" |
| 3 | `type(item) == list` instead of `isinstance()` | Bug — misses list subclasses |
| 4 | Only handles `list`, not `tuple` or other sequences | Limited input support |
| 5 | No tests exist | "Always write or update tests before changing implementation" |

**Talking point:** "Notice the agent is reading the code *and* cross-referencing our project conventions from `AGENTS.md`. It didn't just find bugs — it found convention violations."

**Bonus:** If time allows, run `uv run ruff check src/` to show that ruff also flags the `type() == list` pattern (rule `E721`). This demonstrates that automated tooling and the agent catch overlapping issues.

---

## 3. Plan (~45s)

**Prompt the agent:**

> Propose a plan to fix these issues.

**Expected plan** (agent will suggest something like):

1. Write tests for current behavior and new edge cases
2. Add type hints to the function signature
3. Add a Google-style docstring
4. Replace `type(item) == list` with `isinstance()`
5. Extend to handle all iterables (tuples, generators, etc.)

**Talking point:** "The agent proposes a plan and waits. It doesn't just start coding — it asks for confirmation. This is the human-in-the-loop moment."

---

## 4. Iterate on the Plan (~45s)

This is the key demo beat — show that the human stays in control.

**Push back on one point:**

> I like the plan, but let's keep it simple — just handle lists and tuples for now, not all iterables. Also, confirm: you'll use Google-style docstrings per AGENTS.md?

**What this demonstrates:**

- The agent adjusts scope based on feedback (iterables → just lists and tuples)
- Convention questions get resolved by referencing `AGENTS.md` — the agent confirms Google-style
- The plan is a conversation, not a one-shot command

**Talking point:** "I intentionally narrowed the scope. In real projects, agents tend to over-engineer if you let them. Keeping humans in the loop on scope is just as important as keeping them in the loop on correctness."

---

## 5. Implement (~1 min)

**Prompt the agent:**

> Go ahead and implement the agreed plan.

**What should happen** (in this order, per AGENTS.md "tests first"):

1. **Tests written first** in `tests/test_flatten.py` — covering:
   - Basic nested lists
   - Nested tuples
   - Mixed lists and tuples
   - Already-flat input
   - Empty input
   - Deeply nested structures
2. **`flatten.py` refactored** — type hints, docstring, `isinstance()` fix, tuple support
3. **Agent runs tests**

**Run the tests yourself to confirm:**

```bash
uv run pytest -v
```

**Talking point:** "Tests first — that's straight from `AGENTS.md`. The agent followed the convention without being reminded. And we can verify immediately: green tests, working code."

---

## 6. Review (~1 min)

**Show the diff:**

```bash
git diff
```

**Walk through the changes, pointing out:**

- **Tests were written before implementation** — file timestamps or git diff order confirms this
- **Type hints added** — `def flatten(nested: list | tuple) -> list:` or similar
- **Google-style docstring** — per AGENTS.md conventions
- **`isinstance()` replaces `type() ==`** — the actual bug fix
- **Tuple support added** — per the agreed (narrowed) scope

**Optionally, ask the agent to self-review:**

> Review the changes you just made against the conventions in AGENTS.md.

**Talking point:** "The diff tells the story. Every change traces back to either a bug we found in the analysis or a convention from `AGENTS.md`. Nothing extra, nothing missed."

---

## Key Takeaways (wrap-up)

If there's time for a brief closing:

- **`AGENTS.md` as shared config** — one file, multiple tools, consistent behavior
- **Human in the loop** — the agent proposes, the human decides scope and trade-offs
- **Conventions are enforced, not just documented** — tests first, type hints, docstrings all happened because `AGENTS.md` said so
- **The cycle works** — Analyze → Plan → Iterate → Implement → Review is repeatable and auditable
