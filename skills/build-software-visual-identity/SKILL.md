---
name: build-software-visual-identity
description: Create, review or resume a visual identity from a working product, source code or approved designs. Use for brand guidelines, design tokens, reusable HTML components, interactive prototypes, visual regression reviews and checks for functional parity.
---

# Build a visual identity

Keep the tasks, information and permissions that users need. Distinguish the current product, the proposed design and the approved design.

## Select the starting point

1. Read project instructions. Identify the product, interfaces, target version and requested scope.
2. Inspect the worktree, history, README, decisions, guide, examples, tokens and tests. Use the dedicated branch if it exists. Otherwise, create one when the project uses branches. Protect unrelated changes.
3. Use approval evidence to identify the active version. Check the files against that evidence. Resolve conflicting changes before you synchronise files.
4. Resume the first incomplete step or make the requested change directly. Keep prior approvals in scope. For a review or plan, deliver the findings or plan and stop.
5. State what you will inspect and test. Keep the prototype separate from the operational product. Use drafts and cancel them. Create persistent test data only with explicit permission. Record what you create.

## Apply the language rules

- Write technical material in English. This includes specifications, decisions, audit reports, filenames, directories, code, identifiers, tokens, comments, test descriptions, command options and diagnostics.
- Use short, direct instructions in the style of ASD-STE100. Give one instruction per step. Use active verbs. Put conditions before actions. Use one term for each concept.
- Use Portuguese with spelling from before the 1990 Orthographic Agreement for the user interface. Apply this rule to menus, messages, help, empty states, placeholders, accessible names and spoken feedback. Use the product locale for dates, numbers and currency.
- Use the same Portuguese in user-facing examples and test expectations. When you quote a UI label in technical documentation, keep the original Portuguese. For example, use `saveChanges` in code and «Guardar alterações» on the button.
- Separate internal keys from translated labels. Preserve proper names, required legal text, external contracts and published route identifiers. Document any exception.
- After a rename, update imports, build commands, tests, links and generated files. Check each destination. Compare visible and accessible text before and after a technical rename.

## 1. Inspect the product

Use [Research and functional parity](references/research.md). Inspect available interfaces and roles. If only code is available, try to run the product locally. If the user requires direct inspection, report any access limit. Continue independent work.

Report evidence, functions to keep and problems in priority order. Ask only for missing decisions that affect the design. Do not transfer another product's brand or rules without evidence.

## 2. Obtain approval for the baseline

Use [Baseline review](references/baseline.md). Create a temporary HTML proposal outside the active directory. Adapt the [baseline](assets/baseline.html) and [tokens](assets/tokens.css) if useful. Replace provisional values. Compare alternatives with the same task and data.

Record feedback and version each revision. **Get explicit approval for the visual baseline before you create the permanent directory.** Approval of a plan covers the plan only.

## 3. Build the guide

Follow [File structure and synchronisation](references/artifacts.md). Preserve the approved baseline. Derive the guide from it. Extract tokens and check the rendered result before and after extraction.

Update the [project README](assets/README.template.md) and [decision record](assets/decisions.template.md), or their existing equivalents. Keep the guide separate from examples. Group examples by interface and then by subdomain.

## 4. Approve the component inventory

Inspect the source again. Apply [Component selection and contracts](references/components.md). Show a numbered inventory with independent uses, evidence, variants and recommendations. Identify single-use compositions. Get approval before removal.

**Get approval before you add a candidate to the library.** Apply partial approval only to the specified items. Record decisions to keep, merge, exclude or defer items.

## 5. Build approved components

Update the specification first. Edit the [canonical fragment](assets/component.template.html). Copy it into the guide and then into each example that uses it. Use parameters for each instance. Keep groups and components in alphabetical order. Update navigation and coverage. Demonstrate the control in the guide.

## 6. Build an example or an agreed batch

1. Identify the interface, subdomain, technical contexts and index entry. Get approval for new changes to the shared application shell.
2. Reopen the source screen. Complete the parity table. Review prior decisions and equivalent examples.
3. Map each element to a component and variant. Present the page plan. Separate layout improvements from changes to product rules.
4. Reuse a component first. Then consider a variant or a change to the component. Propose a new component only if these options fail. Show new shared patterns in the guide for approval.
5. Build the complete flow. Use consistent fictional entities, values, units and dates. Include rare fields, permissions and conditional actions. Link to working destinations only.
6. Apply [Validation and delivery](references/validation.md). Show how to reproduce important states. Correct the source of each defect. Check all affected screens again.
7. **Get user validation before starting the next page or batch.** Record the decision, scope and next step.

## 7. Maintain the design

Classify each change as global, component, interface, subdomain or page level. Identify all affected consumers. Limit local exceptions to their approved scope.

Apply the [visual acceptance checks](references/validation.md#visual-acceptance-checks) to each visual change. Check integrity, consistency and coherence separately. Run project tests and the [portable verifier](scripts/verify.cjs) where compatible. A static check alone cannot establish visual acceptance.

Commit verified changes in coherent units where applicable. Include only requested files. Report tests, limits, open decisions and the next step. Keep simulation, approval and publication status separate.
