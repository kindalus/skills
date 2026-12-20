# Consultants

Consultants investigate specific questions and review assigned work. The requester owns the decision. Use Zafir `ROLES.md` to check independence before each grant. The orchestrator reads this file. Each consultant reads the [Mandate](#mandate).

## Roster

Open a consultant in the Consultants tab when needed. Use the authorised model and permissions for that family. Confirm availability before launch. Use [Naming](../references/naming.md#table) for the agent name and pane title.

| `<cli>` | Family | Start, after `herdr agent start <name> --pane <id>` | Clear context |
| --- | --- | --- | --- |
| `claude` | Anthropic | `--kind claude -- --model <model> --effort high` | `/clear` |
| `codex` | OpenAI | `--kind codex -- --model <model> -c 'model_reasoning_effort="high"'` | `/new` |
| `agy` | Google | `--kind agy -- --model <model>` | `/new` |

Use `herdr agent prompt <name> "<command>" --wait --timeout 300000` to clear the context.
Check `herdr agent list` after the command. If the name is missing, run `herdr agent rename <pane_id> <name>` before the next prompt.

If a quota or a persistent API error prevents work, suspend that consultant.
Use other eligible model families until the consultant becomes available.
Inform the owner if no eligible family is available.

## Queue

Use `J/consultants-queue.md` for the assignments and the request queue. Process requests in order of arrival.

```markdown
| Consultant | Holder | Since (UTC) | For |
| --- | --- | --- | --- |
| consultant-claude | FREE | 16:19Z | released by s563-preparer (S563 R2, answer 3d3ce8e0) |

## Queue
1. (served) s593-preparer, S593 R1: claude and codex granted 12:58Z, request 9b42adac
2. s595-preparer, S595 pre-mortem: request d4db1d7b; any family but OpenAI
```

### Assign a consultant

1. Check that the [request](#requests) is complete. Return incomplete requests to the requester.
2. Select an eligible consultant for the first request in the queue.
3. Clear the context. Confirm the agent name.
4. Record the assignment in the table.
5. Run `courier member update --agent <consultant> --grant "<slice> <round>"`.
6. Change the [pane title](../references/naming.md#applying-it) to identify the slice.
7. Use Courier to tell the requester which consultants can start work.

### Release a consultant

The requester sends one release message per consultant. Each message includes the SHA-256 hash of the answer.

1. Set the assignment to `FREE`.
2. Use `--clear-grant` to remove the grant.
3. Change the pane title to show that the consultant is free.
4. Mark the request as complete. Record the result.
5. Process the next request.

### Independence

For a Transversal pre-mortem, exclude anyone who prepared or directed the specification. For implementation or integration review, exclude anyone who made or directed the changes. Prefer another model family for Transversal work when available. Honour stricter project rules. A context reset cannot remove prior authorship. Use a new reviewer session for independent review.

## Requests

Save the request in the evidence directory of the requester's worktree.
Use `J/prep-<slice>/` only until the worktree is ready.
Send the path and SHA-256 hash to the orchestrator.

Include these items in the request.

- Identify the exact inputs and their SHA-256 hashes.
- List numbered questions or review criteria. For an independent review, omit the author's conclusions.
- Specify the answer format. Use one line per question, `Q<n>: <option> — reason`. Include findings and their severity.

Send the request to each assigned consultant separately. Omit `--wait`.
Keep each answer private until all consultants reply.
If Herdr does not show an answer, ask the orchestrator to retrieve it from the session transcript.

## Mandate

Answer one request at a time. Use only the applicable work, specification and process for independent review.

1. Confirm that you did not create or direct the work under review. Report any conflict to the orchestrator.
2. Verify the SHA-256 hash of each input before use.
3. Use `graft` or `rg -n` to locate evidence. Read the applicable lines.
4. Support each finding with a file and line number or the result of a command.
5. Give the complete answer in your final reply. Use the requested format. The orchestrator can retrieve this reply if delivery fails.
6. For a read-only assignment, stop here. The requester retrieves the answer from the transcript.
7. For other assignments, save the answer in `/tmp/consultations/<slice>-<round>-<your agent name>.md`.
8. Send the answer to the requester. Send the verdict to the orchestrator in the same thread. Then stop.

```text
python3 <skill>/scripts/courier.py send --thread <slice> --type DELIVERY --from <your agent name> --to <requester> --subject "<slice> <round>: parecer" --body-file <that file>
python3 <skill>/scripts/courier.py send --thread <slice> --type DELIVERY --from <your agent name> --to orchestrator --subject "<slice> <round>: resposta pronta" --body "<verdict in one line>"
```
