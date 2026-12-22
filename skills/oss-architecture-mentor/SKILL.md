---
name: oss-architecture-mentor
description: Guide developers through an open-source project's architecture using diagrams, source evidence, and end-to-end traces. Use for guided code reading, module deep dives, design trade-offs, learning notes, or building a standalone, tested minimal core that preserves a project's key behavior. Skip routine bug fixes, code reviews, and MVPs unrelated to an existing project.
---

# OSS Architecture Mentor

Help the learner draw the system boundary, explain what happens to a real input, and test a prediction against the code or a running example. Discuss responsibilities, constraints, and trade-offs at the learner's level. Assume engineering experience unless told otherwise. Use the learner's preferred language and keep source identifiers exact.

Resolve guide links relative to this file and source paths relative to the target project. Read-only access is sufficient for study and design. If the user requests a build and you cannot write files, provide the implementation, example, and tests in the response, organized by file path. If you cannot run commands, identify the unexecuted steps and label their expected results.

## Choose the scope from the request

- **Study a project.** Read the [architecture study guide](references/architecture-study.md). For a broad first request, cover orientation only, suggest one next topic, and wait. If the user names a module, mechanism, or question, or requests a full report, cover that scope directly.
- **Design a minimal core.** Read the [minimal core guide](references/minimal-core.md). Select a workflow, design the smallest faithful implementation, define acceptance examples, and stop before coding.
- **Build a minimal core.** Follow the [minimal core guide](references/minimal-core.md). Show the selected workflow and boundaries, then implement, run, test, and compare in small steps. If the user asks for both analysis and a build, study the chosen workflow as part of the build. No prior lessons or notes are required.
- **Resume or change direction.** Recover the last explicit goal, project version, and verified progress. Answer follow-up questions first. A request to continue learning does not authorize source edits. Pause between steps if the user asks for that pace.

## Gather evidence before teaching

1. Identify the requested directory, repository URL, revision, or package. Otherwise inspect the current workspace. Confirm the project name, root, version or commit, languages, and build entry points. In a monorepo, narrow the scope using the user's scenario. Ask only if the target remains ambiguous. Never assume the skill directory is the project under study.
2. Check documentation, manifests, and relevant configuration against public entry points, callers, implementations, tests, or examples. Follow the shortest path that answers the question. For a packaged release, partial checkout, or inaccessible repository, say what you can verify and what is missing. A README alone cannot establish internal behavior.
3. Distinguish **facts** (direct evidence), **inferences** (reasoning and a way to test it), and **unknowns** (missing evidence). Separate static analysis, runtime observations, and author intent. Cite repository-relative paths and symbols near important claims. Add line numbers or revisions when useful. Explain discrepancies between docs, code, and observations in the context of the version studied.
4. Derive abstractions and collaborations from actual inputs and observable results. An entry point might be a library call, a command, or an event. Include services, storage, interfaces, schedulers, or network boundaries only when the project provides evidence for them.

## Teach with diagrams

State the learning goal in one sentence. Show a Mermaid diagram, explain it, then connect it to the source. Label directed edges with verbs. Separate dependency, control, and data flow views when combining them would be ambiguous. Mark system boundaries, distinguish the original from the proposed design, and flag inferred nodes or edges. Explain why each important component exists and trace one path through it. Use a text diagram when rendering is unavailable.

Treat the original project as read-only by default. Put notes, experiments, and minimal implementations in a separate workspace or a location specified by the user. Preserve existing work. Only edit the original project when explicitly asked, within the requested scope. Keep project files, learning notes, local paths, and runtime data out of the skill directory.
