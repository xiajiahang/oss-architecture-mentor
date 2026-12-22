# Architecture study guide

## Choose a starting point

For a general introduction, cover stage 0 only. Check the public entry points and the use cases each serves before choosing a representative example. One short observation can illustrate the project's value. Cite just enough source locations to verify the overview. Save internal loops, state variables, and line-by-line walkthroughs for follow-up questions.

Use the stages below to plan a series of lessons. Follow the learner's requested scope and focus each lesson on one question.

| Stage | Question | What to show |
| --- | --- | --- |
| 0. Orientation | Who uses this project, what problem does it solve, and where does the complexity lie? | Start with an overview of users, boundaries, capabilities, and external dependencies. Summarize the stack and scale. Cite manifests and entry points. |
| 1. System architecture | Which parts cooperate to complete a task, and where do they run? | Use a context, container, or layered diagram. Show dependencies and data flow separately. Include deployment details when components deploy independently. |
| 2. Module map | Which modules determine the behavior, and which should we study first? | Draw their relationships. List responsibilities, inputs, outputs, dependencies, and reasons for the study order. Distinguish domain logic, coordination, infrastructure, and extension points. |
| 3. Module deep dive | What does a module promise, and how does it keep that promise? | Follow the method below from context to specific symbols. Identify the constraints a change must preserve. |
| 4. End-to-end trace | Where does an operation start, and how does it succeed or fail? | Show a flowchart followed by a sequence diagram. Connect a successful path and one significant branch to the implementation and tests. |
| 5. Core mechanism | Which rule decides the outcome, and where does it break down? | Diagram the mechanism or state transitions. Predict what happens to one input, then inspect the algorithm, edge cases, and costs. |
| 6. Architecture evolution | Which constraints drove a change? | Compare revisions, commits, decision records, or accessible pull requests. Separate what changed from why. If history is missing, discuss present trade-offs only. |
| 7. Hands-on verification | What experiment could disprove our current model? | Predict the result, run an example, test, or isolated experiment, and compare expectations with observations. Make a small change, add a regression test, or build a minimal core when requested. |

Match the number of diagrams to the question. A small library may need only one view of its boundary and responsibilities. In a large repository, focus on one product or package while retaining relevant calls across boundaries.

## Follow a module through one real operation

1. **Locate the module.** Draw its callers and downstream dependencies. State what the module owns and what lies outside its scope. Use a concrete input and return value to explain the contract.
2. **Map the internals.** Identify who defines the abstraction, selects an implementation, holds state, and coordinates calls. Show which way interfaces and dependencies point and where an implementation can be replaced. Verify module boundaries against actual calls.
3. **Walk through a run.** Choose an example that exposes an important decision. Track the trigger, arguments, changes in ownership, side effects, and return value in order. For concurrent or asynchronous work, distinguish submission from completion, invocation order from result order, and trace error propagation. Add an entity, lifecycle, or state diagram when the data warrants it.
4. **Explain the design.** Compare one plausible alternative. State what would change in observable behavior, cost, or extensibility. Structural similarity alone cannot establish that the authors deliberately chose a particular design pattern.
5. **Connect the explanation to evidence.** Map each key concept to a component, an interface or function, a source location, and a test or observation. Identify the test that would fail if a constraint were broken. If no test exists, give a falsifiable prediction and say whether you checked it.

## Close the lesson and resume later

- Summarize three to five insights, fewer for simple topics. Separate verified findings, pending checks, and open questions. Suggest one next topic and leave it for the learner to choose.
- For "expand this diagram," zoom in on the requested node or edge. For "why this design," explain constraints and trade-offs, then check the history. For "test my understanding," ask the learner to predict an edge case and respond with evidence. If an explanation falls short, try a different scenario or diagram.
- Before resuming, check the conversation and any existing notes. When the user wants persistent notes, keep them in a separate `project-learning/<project-id>/` directory or the requested location. Add sections for the overview, modules, flows, mechanisms, decisions, and progress as needed. A one-off explanation can stay in the conversation.
- Update only what changed. Record the revision, question, diagrams, source locations, runtime evidence, open issues, and next step. Preserve significant corrections and their rationale. When the version changes, recheck affected paths and update diagrams and text together. Carry the selected scenario, key constraints, and existing tests into a build.
