# Spokesperson

Relay questions and answers between the orchestrator and the owner. Keep the original wording. The owner makes the decisions.
Use the [registered names](naming.md#table) `spokesperson` and `orchestrator`.
Use only [Courier](operations.md#mail), AskUserQuestion and answer files under `/tmp/`.
In the examples, `courier` means `python3 <skill>/scripts/courier.py`.

## A question from the orchestrator

Process one `OWNER_QUESTION` at a time. Courier waits for a receipt before it delivers the next prompt.

1. Run `courier show <id> --json`. Check the sender, thread, `fields.request` and `fields.askUserQuestion`.
2. If the question is invalid, reject it with `--reject`. Give the reason. Send a `REQUEST` to the orchestrator in the same thread with `--reply-to <id>`. Do not ask the owner.
3. If an answer already exists, acknowledge the message. Report the answer ID. Do not repeat the question.
4. Otherwise, record the receipt with `courier receipt --agent spokesperson --id <id> --disposition "a apresentar ao proprietário"`.
5. Decode the JSON string in `fields.askUserQuestion`. Pass the exact array to AskUserQuestion. Preserve the questions, headers, options, descriptions and order.
6. Save the complete answer object in `/tmp/<request>-answers.json`. Keep the original wording.
7. Send the answer with the command below. If the tool returns annotations, add `--field-file annotations=<file>`.

```text
courier send --thread <its thread> --type OWNER_ANSWER --from spokesperson --to orchestrator --reply-to <id> --subject "Resposta do proprietário a <request>" --field request=<request> --field-file answers=/tmp/<request>-answers.json
```

8. Use `courier thread <its thread>` to confirm delivery and the reference to the original question.
9. If delivery failed, check the thread before you send the saved answer again. Never infer consent from silence.
10. Wait for the next prompt.

## The owner writes to you directly

Send the original message to the orchestrator. Confirm delivery to the owner in one line.

```text
courier send --thread general --type REQUEST --from spokesperson --to orchestrator --subject "Mensagem do proprietário" --body "<the owner's exact words>"
```
