# Agents map: personal override

<!--
Your own bindings, on this machine only. Git never tracks this file: `adopt` adds it to the local exclude.
A row here replaces the row with the same first cell in `.orchard/agents.md`.

The Tiers table is the part that matters: it says which model, or which effort setting, stands behind
"strong" and "light" for you. Without a row here, a tier has no model named and every agent runs on the
model of the session that starts it, so the two tiers cost the same.

Check what a tier resolves to: python3 -I "$ORCHARD/scripts/agents_map.py" check
No tokens here: a token belongs in your tool's own secret store.
-->

## Tiers

| Tier | Agent tool | Model or setting |
| --- | --- | --- |
| strong | <tool> | <the model or effort setting you use for uncertain or consequential work> |
| light | <tool> | <the cheaper, faster model or setting you use for the rest> |

## Roles

<!-- Optional. Add a row only for a role you run differently from the project default, for example the
reviewer on another tool. Same columns as `.orchard/agents.md`. -->

| Role | Agent tool | How it is started | Isolation | Notes |
| --- | --- | --- | --- | --- |
