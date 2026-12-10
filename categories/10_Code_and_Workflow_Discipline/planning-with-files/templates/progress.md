# Progress Log: <project>

> Session log. One line per meaningful action; keep it append-only within a session.
> This is the file another agent reads to know what already happened — no narrative, just facts.

## Current session (<YYYY-MM-DD HH:MM>)

| Time | Action | Result |
|---|---|---|
| <HH:MM> | <what you did> | <ok / fail / partial — one line> |

## Checks run

| Check | Command | Result |
|---|---|---|
| <unit tests> | `<command>` | <pass 42/42 | fail 2> |
| <lint / build> | `<command>` | <pass> |

## Errors seen

- **<error one-liner>** — trigger: <what caused it> — fix: <what worked> — status: <resolved / open>

## Handoff (when you stop mid-task)

- **Done so far:** <bullet>
- **Next step:** <the single next action, not a wish list>
- **Blocked by:** <missing input / decision / access>
- **State left on disk:** <files created or modified, uncommitted changes>
