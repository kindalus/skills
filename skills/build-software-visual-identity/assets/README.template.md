# Visual identity · [Product and version]

[Link the guide and examples. Identify the approved version, source environment, interactive features and simulations. Replace bracketed guidance before delivery.]

## Sources and limits

[Record interfaces, routes or files, review date, verified states and gaps. Link the decision record. Exclude credentials.]

## Maintenance rules

- Write code, filenames, technical names, tests and documentation in English. Use short, direct instructions. Keep visible and accessible UI text in pre-1990 Portuguese.
- Check the source, decisions and related examples before designing a screen. Preserve tasks and information. Identify requested changes.
- Update token specifications, `tokens.css`, guide and examples in order. Separate primitives, roles and component properties. Copy all modes into the first style block in the head.
- Update component specifications, `components/<name>.html`, guide and consumers in order. Use one root or template. Copy each fragment once per page. Supply parameters for each instance.
- Reuse existing patterns. Require two independent uses for a composite or record an approved exception. Sort by group and then by name.
- Keep files self-contained and relative links valid. Rebuild generated files from their sources. Verify all affected screens.

## Interfaces and subdomains

[Identify each start screen and review index. Document the build command, source files and published URLs.]

| Interface and index | Subdomain | Contexts | Screens and direct links | Permissions and shortcuts | Status |
|---|---|---|---|---|---|

[Record areas without screens, shell decisions and return paths across subdomains.]

## Tokens

| Family | Purpose | States and modes | Source and consumers |
|---|---|---|---|

## Component inventory

| Group | Component and file | Properties and states | Independent uses | Guide and examples | Decision |
|---|---|---|---|---|---|

## Verification

[Enter the project commands. Keep the following procedure only for compatible projects.]

Run `node verify.cjs`. Preview changes with `node verify.cjs sync`. Preserve valid local changes in the source. Review the preview before running `node verify.cjs sync --apply`. Repeat both checks. Expect zero differences. Inspect the rendered pages.

## Coverage

| Page and source | Preserved functions | Approved differences | Tests | Open items |
|---|---|---|---|---|

| Screen and state | Reference and conditions | Integrity | Consistency | Coherence | Evidence and follow-up |
|---|---|---|---|---|---|
