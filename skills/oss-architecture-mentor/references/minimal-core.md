# Minimal core guide

Build one complete workflow that runs from a real entry point, exposes the mechanism under study, and produces a result the learner can compare with the original. Before choosing what to implement, ask which removal would change the defining behavior.

## 1. Choose a workflow from evidence

Check earlier notes against the current revision. If there are no notes, inspect a representative use case, its entry point, the key implementation, and any relevant tests. If the user has already selected a workflow, narrow the design around it.

- Describe the caller, input, decisive operation, and observable result in one sentence. When several workflows qualify, favor one that reveals what makes the project distinctive and can be verified independently. Explain why the others can wait.
- Identify the **invariant** the implementation must preserve. Choose an example that distinguishes correct behavior from a tempting shortcut. Record the input, expected output or state, source of that expectation, and what failure would look like.
- Remove one component at a time from the proposed diagram. Keep its responsibility if removing it changes the outcome, a required interaction, or a key guarantee. Simplify or defer concerns that affect only scale, integration, or deployment. State which guarantees the smaller design gives up.
- Replace peripheral dependencies only when the substitute preserves the behavior under study. An in-memory store cannot demonstrate recovery after a restart. A single input cannot establish a guarantee about result ordering.

## 2. Show the design before coding

Present the goal, selected workflow, and a diagram of the minimal architecture. Explain responsibilities, interfaces, essential data, execution order, and the planned increments. Clearly distinguish verified behavior in the original from proposed simplifications.

Use a comparison table with one row per behavior. Include the original capability and source location, the decision to keep, simplify, or defer it, the corresponding responsibility and interface in the minimal core, the consequences, and the acceptance check. Explain why omitted capabilities can wait.

Choose a language and runtime that make the mechanism easy to see. Prefer the original stack when it helps the learner compare implementations. If the user requests a different stack, explain how the relevant semantics translate. Keep distinct responsibilities recognizable. Avoid adding layers just to match a diagram or collapsing independent collaborators into one function.

For a design-only request, deliver the diagram, comparison table, workflow, exclusions, and acceptance plan. Make clear that implementation has not started. For a build request, continue in the same task unless the user asked to review the design first.

## 3. Build and verify in small steps

Use the requested location or a separate directory outside the original repository. Inspect existing work before extending it. The result should run from the documented instructions without access to the original checkout, its internal packages, private configuration, or undocumented machine settings.

1. **Complete one path.** Accept real input through a public function, command, event handler, or other native entry point. Execute the mechanism and return or record a checkable result. The example must use that entry point. Implement the verified behavior independently. Avoid copying blocks of source, delegating to the original library, hardcoding outputs, or mocking the behavior under study. Explain the limits of any substitutes at external boundaries.
2. **Add one demonstrable behavior at a time.** Describe the relevant components, interactions, and constraints. Update the diagram, implement the change, write focused tests, and run them. Explain what the results confirm or correct. Show only code that helps explain the current decision.
3. **Test the behavior.** Cover a representative success case and at least one boundary or failure case that exposes an incorrect simplification. Assert observable outcomes. Check intermediate state, ordering, or side effects where relevant. When safe and feasible, run the original locally with the same inputs. Otherwise cite the test, example, or code branch that establishes the expectation.
4. **Check independence.** Rerun the example and tests from the deliverable directory using the documented commands. Record prerequisites, working directory, commands, actual results, and outstanding checks. If results differ, verify the original behavior before correcting the model, implementation, diagrams, and tests. If execution is blocked, name the blocker and distinguish completed checks from predictions.

## 4. Deliver the project and compare it with the original

Keep the learning materials with the minimal implementation. For a small project, a single README can cover all of the following.

- **Runnable project.** Include dependency declarations, implementation, a minimal example, automated tests, and reproduction commands. Walk through one input and show where to observe the result.
- **Architecture diagrams.** Provide a static view of the system boundary and module dependencies. Label how the original responsibilities map to the minimal core, including preserved interactions and substitutions. Add a separate Mermaid `sequenceDiagram` for the example, showing input, key interactions, branches, and result. For a single component, the caller and real entry point may be sufficient.
- **Source and design comparison.** Update the design table with actual files, symbols, and tests. Explain which abstractions proved essential, what complexity was removed, which guarantees were lost, and which assumptions changed after verification.
- **Evolution plan.** List the steps to restore capabilities in dependency order. For each step, identify the constraint that would justify it and an experiment that would verify it.

Before delivery, open the final documentation and check that the static comparison, sequence diagram, and tests describe the same workflow. Report the project location, shortest demo and test commands, observed results, and limitations. Suggest one input or condition the learner can change, invite a prediction, and point to the corresponding code in the original.
