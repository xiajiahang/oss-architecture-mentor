# OSS Architecture Mentor

Trace a real request through an open-source project, then build a small, runnable version of its core. This [Agent Skill](https://agentskills.io/specification) works with any agent that supports the Agent Skills format and can read the project's source code.

Start with either question.

- **How does this project work?** Map the system, follow one real input through it, and find the code that determines the outcome.
- **What can I remove without changing the behavior I care about?** Pick one end-to-end workflow, build a minimal core, and compare both implementations on the same inputs.

## Try it without installing

Open this repository in your agent and send this prompt.

> Read `skills/oss-architecture-mentor/SKILL.md` and use its guidance to explain `tests/fixtures/recent.py`. The cache holds two items. I write A, then B. If I read A before writing C, does that change which item gets evicted? Start with a diagram, then show me the evidence in the code.

The two paths through the [sample cache](tests/fixtures/recent.py) differ by a single read.

```mermaid
flowchart LR
    S["Write A, then B"] -->|Read A| T["B is now the least recently used"]
    S -->|Skip the read| U["A is still the least recently used"]
    T -->|Write C| V["Evict B. Keep A and C."]
    U -->|Write C| W["Evict A. Keep B and C."]
```

On a hit, `Recent.get` calls `move_to_end` to move the key to the back of the queue. When the cache exceeds its capacity, `Recent.put` removes the key at the front. **A read changes the outcome of the next write.**

Now turn that observation into a test.

> Build a minimal version of this cache in a separate directory. Test both paths and show which assertion would fail if the cache evicted keys in insertion order. Run the tests and explain the trade-offs compared with the original.

## Installation

Install the [skill directory](skills/oss-architecture-mentor/) using either method below. The instructions live in `SKILL.md` and `references/`. The `agents/` directory contains optional client metadata.

### Skills CLI

If this repository and the project you want to study are sibling directories, run these commands **from the project you want to study**. The first lists available skills. The second installs OSS Architecture Mentor.

```sh
npx skills add ../oss-architecture-mentor --list
npx skills add ../oss-architecture-mentor --skill oss-architecture-mentor
```

If your directories are arranged differently, replace `../oss-architecture-mentor` with the path to this repository. The [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) installs into the current project by default. To leave that project untouched or use the skill across projects, add `-g` to the second command.

### Manual installation

Copy the entire `skills/oss-architecture-mentor/` folder into your agent's skills directory. Keep [`SKILL.md`](skills/oss-architecture-mentor/SKILL.md) and `references/` together. For clients that follow the [shared directory convention](https://agentskills.io/client-implementation/adding-skills-support), check for the following paths after copying.

| Scope | Entry point |
| --- | --- |
| Current project | `.agents/skills/oss-architecture-mentor/SKILL.md` |
| Current user | `~/.agents/skills/oss-architecture-mentor/SKILL.md` |

For other clients, follow their skill import instructions. The skill itself has no runtime dependencies. Studying a project requires read access to its source. Building and testing a minimal core also requires a writable directory, permission to run commands, and the appropriate toolchain.

## Use it on your own project

Open the target repository and describe what you want to learn. If your client requires explicit selection, choose `oss-architecture-mentor` from its skill list. You can also mention the skill by name in your request.

| Try asking | What to expect |
| --- | --- |
| Give me a first look at this project. | A system overview, its main capabilities, and one topic to explore next. The first lesson stops there. |
| Trace a user action from start to finish. What happens if it fails? | A sequence diagram, success and failure paths, and the relevant functions and tests. |
| Why are these modules separate? What would we lose by merging them? | A comparison of responsibilities and alternatives, with any assumptions about the authors' intent clearly marked. |
| Save my learning notes so I can pick up here next time. | The version studied, source locations, verified findings, and open questions. |
| Design a minimal core. Hold off on writing code. | One workflow, a diagram, what to keep or cut, and examples that define success. |
| Build a minimal core and run the example and tests. | A standalone project, commands, test results, architecture and sequence diagrams, and a path back to the full design. |

The agent treats the original project as read-only by default. You can jump straight to a module or request a build without completing every lesson. If an experiment cannot run, the agent labels the expected outcome separately from observed results.

## Further reading

- [Architecture study guide](skills/oss-architecture-mentor/references/architecture-study.md) covers eight stages from orientation to hands-on verification.
- [Minimal core guide](skills/oss-architecture-mentor/references/minimal-core.md) explains how to select a workflow, preserve its essential behavior, and verify the implementation.
- [Acceptance tests](tests/acceptance.md) provide a common set of prompts and a reference experiment for comparing agents.
