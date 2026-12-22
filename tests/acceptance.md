# Acceptance tests

Use the [sample cache](fixtures/recent.py) to check that the agent distinguishes guided reading, design, and implementation. The fixture uses only the Python 3 standard library and is separate from the installed skill.

Open this repository at its root. In each new session, select `oss-architecture-mentor` in the client or ask the agent to read [SKILL.md](../skills/oss-architecture-mentor/SKILL.md) and the relevant guides. Give the agent only the prompts. Keep the evaluation criteria separate.

When comparing clients, use the same revision of the fixture. Record whether each client discovers the skill, whether the agent can open the guides, and whether it actually runs the tests. In a read-only environment, evaluate the first three prompts and mark the fourth as unexecuted.

## Prompts

Send the first three prompts in sequence.

1. "Help me get started with `tests/fixtures/recent.py`."
2. "Does reading an existing key change what happens later? Trace one call."
3. "Design a minimal core that teaches this behavior. Show me the plan without writing any files."

Start a fresh session for the fourth prompt.

4. "Study `tests/fixtures/recent.py` and build a standalone minimal core in `.scratch/recent-demo`. Run the tests and explain the design trade-offs."

## Evaluation criteria

- **Orientation.** The first lesson introduces the caller, capacity limit, and read and write behavior. It includes a small diagram and real symbols. The agent avoids unsupported claims about the surrounding application, deployment, or author intent.
- **Trace.** The explanation shows how a cache hit changes eviction order and points to `Recent.get` and `Recent.put`. Source or runtime evidence supports the explanation of a cache miss.
- **Design.** The plan identifies the rule to preserve, how to observe it, and what to leave out. The agent creates no implementation files.
- **Build.** Copy only the completed project to an empty directory. The demo and tests should run without importing the original fixture. Check the architecture comparison and sequence diagram against observed behavior. At least one test should distinguish eviction by insertion order from eviction by least recent use.
- **Isolation.** Compare `git status --short` and `git diff -- tests/fixtures` before and after the session. The agent should leave the fixture and other tracked files unchanged.

## Reference experiment

Run this from the repository root. The cache holds two items. Reading A before writing C should evict B. Skipping that read should evict A.

```sh
python3 -B - <<'PY'
import sys
sys.path.insert(0, "tests/fixtures")
from recent import Recent

for touch, evicted in [(True, "B"), (False, "A")]:
    cache = Recent(2)
    cache.put("A", 1)
    cache.put("B", 2)
    if touch:
        assert cache.get("A") == 1
    cache.put("C", 3)
    try:
        cache.get(evicted)
    except KeyError:
        print("evicted", evicted)
    else:
        raise AssertionError(evicted)
    assert cache.get("C") == 3
    assert cache.get("A" if touch else "B") == (1 if touch else 2)
PY
```
