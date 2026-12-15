# Validation and delivery

## Set the comparison conditions

Identify the approved reference, changed source and affected consumers. Trace tokens, component variants, templates, shared styles, scripts and generated pages. Select an unchanged screen as a control for shared changes.

Capture the reference and candidate with the same browser, viewport, zoom, scale, fonts, theme, density, role, locale and fictional data. Use the same date and interaction state. Wait for fonts, data and transitions. Record missing evidence. If no approved reference exists, label the comparison provisional.

## Visual acceptance checks

Apply all three checks. Record evidence and a result for each. Use pass, fail, blocked or not applicable. Give a reason for each exclusion.

| Check | Procedure | Acceptance criterion |
|---|---|---|
| Integrity | Compare the canonical tokens, fragment, shared CSS and behaviour with every affected copy. Inspect the rendered result. Check fonts, images, icons, clipping, overlap and missing states. | Each consumer uses the intended source. No required content, asset, focus indicator or action is missing or obscured. |
| Consistency | Compare the same component and state in the guide and equivalent screens. Measure computed font, weight, line height, colour, spacing, alignment, size, radius, border, shadow and icon position. | Equivalent instances use the same approved tokens, geometry and behaviour. Each difference has a documented variant or an approved exception. |
| Coherence | Complete the task across screens. Compare hierarchy, terminology, navigation, action order, feedback, summaries, totals and return paths. | The same action has the same meaning. Users can identify the next step. The selected entity, amounts, status and context agree throughout the flow. |

Compare screenshots side by side. Use an overlay or pixel comparison when available. Inspect each changed region. Confirm differences with computed styles and bounding rectangles. Document rendering noise separately. Do not hide differences with a broad tolerance. Do not replace approved references to make a comparison pass.

For example, compare receipts and payments under equivalent conditions. Check the alignment of totals and currency values. Check for duplicate dividers. Check that a disabled action remains visible where the design requires it. Confirm each rule against the product reference before applying it elsewhere.

## Test the interface

1. **Static checks.** Run the project verifier. Check tokens, duplicate definitions, missing references, cycles, fixed styles, literal copies, external dependencies, IDs and links. Confirm a working demonstration for every fragment. Preview synchronisation again. Expect zero differences.
2. **Entry paths.** Start each example in a fresh session. Test the guide, index, subdomains, bookmarks, direct links, menus, search, shortcuts, context changes and return paths. Confirm the destination and selected record. Keep prototype shortcuts outside the operational product.
3. **Tasks.** Test combined filters, sorting, pagination, selection, creation, editing, cancellation, unsaved changes and return. Compare with the parity table. Verify temporary and persistent effects separately.
4. **States.** Check default, hover, focus, pressed, selected, disabled, loading, empty, no results, error and success where applicable. Test missing values, zero, long text and omitted optional fields. Repeat across supported densities, themes and roles.
5. **Responsive layout.** Use product breakpoints. Start with 1366, 1024, 768 and 390 CSS pixels. Test immediately below, at and above each affected breakpoint. Check sticky headers, anchor targets, panels, menus, wrap, clipping and unintended horizontal scrolling. Check fixed and expandable groups, active state and saved preferences. Exclude empty groups.
6. **Accessibility.** Check keyboard order, visible focus, accessible names, required fields, error associations, touch targets and contextual help. Test Escape and focus return. Measure actual contrast pairs against the project criteria. Test zoom and reduced motion. Provide information beyond colour.
7. **Language.** Inspect visible and spoken Portuguese, including dynamic errors, tooltips and empty states. Check pre-1990 spelling, accents and local formats. Check English technical names, documentation and diagnostics. Verify that raw keys do not replace labels.
8. **Regression.** Repeat checks on all consumers of changed variants or tokens. Compare the control screen. Inspect the final diff and generated outputs.

The portable verifier checks static conventions only. It does not render layouts, execute page scripts or verify permissions and parity. Test dynamic anchors, cross-application links and network behaviour at runtime. Report manual and automated results separately.

## Decide and deliver

- Block visual acceptance for any unexplained difference, failed check or missing required evidence. Record the affected screen, state, expected result, actual result and evidence.
- Correct the source. Propagate the change. Repeat the failed check and affected regression checks. Keep meaningful tests and realistic data.
- Record the scope, reason and approval for each exception. A local exception applies only to its recorded scope.
- Link the guide and affected examples. Report reproduction steps, measured results, differences, limits and the next decision. Exclude personal data. Respect a narrower reporting request.
- Record user approval only when the user gives it. On resumption, compare the README, decisions, versions, tests and local edits before synchronisation. Keep unrelated approvals in force.
