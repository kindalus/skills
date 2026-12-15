# Component selection and contracts

## Review the source after baseline approval

Compare screens with active definitions and call sites. Group components by purpose and behaviour. Similar controls can have different semantics. Use separate token families if they must change independently.

| ID | Candidate and type | Independent contexts and evidence | Variants | Recommendation and reason | Decision |
|---|---|---|---|---|---|

- **Basic element.** Include buttons, fields, indicators and icons that the interface needs.
- **Structure.** Document the shell, navigation, sign-in and page layout. Include single instances and exceptions.
- **Composite.** Identify at least two independent uses. Cite routes, tasks or code. Repeated rows, states, duplicate markup and viewport sizes count as one context.
- **Page-specific element.** Keep a single-use composition on its page. If the library already contains it, list its consumers. Get a decision before removal. Record approved exceptions.
- **New candidate.** Show the recurring or structural need. Explain why existing variants cannot meet it. Request approval before promotion.

Keep IDs stable during review. Exclude proposed uses from observed counts. Identify missing elements, duplicates and possible mergers.

## Specify the contract

Before editing a fragment, document its purpose, source, structure, editable content, parameters, defaults, limits, variants and states. Include interaction, focus, keyboard, responsive behaviour, tokens, consumers, examples and tests.

For an optional second line in a table cell, test columns with and without the line. A segmented control and tabs can look similar. Test their different semantics and keyboard actions. Apply the product rules for selectors and comboboxes.

## Create a fragment

Start with one valid HTML root. For siblings or context-dependent markup, use one `<template id="c-name">`. Exclude the document shell, scripts, styles and dependencies. Avoid duplicate IDs. Keep parameters separate from shared behaviour and styles.

Adapt the [button template](../assets/component.template.html) to the project contract. Store it in `components/button.html`. Include one literal copy in the guide and each consumer.

```html
<!-- BEGIN COMPONENT: button -->
<template id="c-button">
<button type="button" class="action" data-action="{{action}}">{{label}}</button>
</template>
<!-- END COMPONENT: button -->
```

Use existing helpers where available. Otherwise, clone `document.getElementById('c-button').content`. Set `textContent` and `dataset.action` on the cloned button. Connect the action. Treat user input as text. Never generate code from parameters. Use approved fragments for structured content.

For a directly mounted root, use `<!-- BEGIN COMPONENT: shell direct -->` and `<!-- END COMPONENT: shell -->`. The synchroniser also preserves existing direct copies.

## Review the result

Verify that the rendered example uses the fragment and shared behaviour. A stored copy alone is insufficient. Demonstrate the states that caused the change. Measure the actual shell. Compare existing examples before proposing a new pattern. Apply the [visual checks](validation.md#visual-acceptance-checks) in every supported density.
