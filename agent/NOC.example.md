# One-time local runbook — example

> Generic portfolio template. It contains no real date, project path, account limit, or scheduled job.

## Before the run

1. Confirm the operating system, authorized workspace, and task scope. Stop if they do not match.
2. Read the operating rules and current state.
3. Check the state and available scheduler for an existing run with the same run key. If duplicate status is unclear, stop.
4. Check every task-specific prerequisite using a current, reliable source. Do not substitute stale values or guesses.

## Execute once

5. Perform only the single local action named in the current state. Keep the run offline when external access is unnecessary.
6. Record the observed result, evidence, and errors in the state file. Do not claim completion when the result is ambiguous.
7. Stop after the one run. Do not retry, schedule a recurrence, or move the task to another time or environment.

## Boundaries

Do not contact customers, send notifications, publish, spend money, accept commitments, or modify unrelated projects. A failed or unconfirmed run ends with a concise report and no replacement action.
