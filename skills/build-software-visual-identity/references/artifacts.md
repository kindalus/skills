# File structure and synchronisation

## Start a project

After approval, use the project location or `docs/visual-identity/`. Keep the approved original outside the active directory. Replace the provisional theme with approved values.

1. Derive `visual-identity-v1.html` from the approved baseline. Retain the index, design rules, demonstrations and working links. Create `components/`. Complete the README and decision templates. Remove editing prompts.
2. Extract the actual values into [tokens.css](../assets/tokens.css). Separate primitives, semantic roles and component properties. Cover states, sizes, radii, timing, shadows and display modes. Keep independent roles separate even if their current values match.
3. Put the complete token block first in the head of each page. Keep `<style id="component-styles">` identical in all consumers. Share common behaviour in marked blocks. Keep page layout rules separate.
4. Generate the catalogue from the actual definitions. Show each name, purpose, reference and resolved value for the active mode. Map technical keys to Portuguese display labels. Check export and rendering after extraction.
5. If the project has no verifier, copy [verify.cjs](../scripts/verify.cjs) to the active directory. It uses Node.js 18 or later without additional libraries.
6. After inventory approval, build fragments and demonstrate them. Create working index entries and examples. Embed permitted assets, CSS, JavaScript, tokens and fragments. Use tested relative links. Open each HTML file directly.
7. Record sources, approvals, inventory, coverage and the next step.

## Organise examples by subdomain

1. Map the approved taxonomy to routes, tasks, menus and permissions. Record the interface, subdomain, technical contexts, screens, files and destinations. Several modules can share a subdomain. Record areas without a UI. Omit empty files and sections.
2. Use `<interface>-examples-v1.html` for the review index. Link the guide, index and examples in both directions. Identify the application's actual start screen separately.
3. Group list, detail, create, edit and variant states in `<interface>-examples-<subdomain>-v1.html`. Give each state a stable route. Keep a single self-contained example for a single task. Add a destination only when its first flow works.
4. Assign each complete flow to one subdomain. A customer record can show a balance and link to Treasury. Preserve the selected customer and return path. Use the same destination for search, shortcuts and contextual actions.
5. Group shell navigation by task. Specify public, internal and operator access. Document fixed sections, expansion limits, active state and persistence. Apply the selected profile, plan and establishment. Respect approved exceptions for analytics and prototype shortcuts.
6. When splitting pages, retain published links, parameters and fragments where required. Preserve state across areas. Centralise routes. Share only common data and functions. Edit generator sources and rebuild all pages. Check reproducibility, cold starts and cross-domain navigation.

## Use the portable verifier

Keep one active `visual-identity-vN.html` and its examples at the root. Store archived versions and standalone reports elsewhere. Use UTF-8, LF and a final newline. Put base declarations in `:root`. Put variants after `/* Display modes */`. Use the same token version in both markers and on every page. Keep one shared style block per page if the guide defines one. Do not override base tokens in inline styles.

```html
<style id="tokens">
/* BEGIN TOKENS v1 */
/* END TOKENS v1 */
</style>
```

Insert the entire CSS file between the markers. Add one [marker pair](components.md#create-a-fragment) at each required component location. Insert a literal copy or leave the block empty for the first sync. The script cannot select the destination or position.

Run the following commands from the identity directory. Review the preview before the write step.

```sh
node verify.cjs
node verify.cjs sync
node verify.cjs sync --apply
node verify.cjs
node verify.cjs sync
```

Preserve valid local edits in the source before applying changes. The write step replaces marked contents only. It leaves source tokens, fragments and records unchanged. Check the diff. Expect zero differences on the final preview. Express intentional differences through parameters or approved variants.

## Maintain an existing project

Keep the project verifier and interactive tests. Check compatibility before using the portable tool. A project can have dynamic anchors, separate reports or generated pages with different rules. Retain those conventions. Do not rewrite the project to fit the helper.

For a compatible project, run `node /path/to/build-software-visual-identity/scripts/verify.cjs sync --dir /path/to/visual-identity`. Review the preview before adding `--apply`. Rebuild generated pages from their sources.

For a token change, update the specification, `tokens.css`, guide and examples in order. For a component change, update the specification, fragment, guide and examples in order. Update shared behaviour, tests, inventory and coverage. Check the final diff. Do not integrate, publish or install in the source product without a request.
