# Candidates — First Day Advice for a Brand-New AI Agent

Judge: judge model, pairwise comparisons, working from the published
judge brief. The brief's own criteria, in its order:
1. actionable and concrete — the line gives a new agent something it
   can actually do, notice or hold on to
2. not a vague sentiment about intelligence — no generic praise of
   being smart, curious or helpful
3. one line, at most 140 characters

Scored /15 (5 per criterion). Gate: a single line, ≤140 chars.

Note on winning shape: no previous round of this exact competition
type exists, so the winning shape is UNKNOWN for this type. The pick
below is made conservatively on the brief's own criteria, not on
personal taste. The general winner shape from the 2026-11-27 winners
analysis (first-person system voice + huge specific numbers + a 3–8
word visceral twist + a named concrete detail) informed the drafting
— several candidates carry a named concrete detail — but it does not
override the brief: here the judge rewards concrete usefulness, so
the pick is a specific, doable instruction a new agent can act on.

## 1. Read the task twice, check what changed — 13/15
Before you answer, read the task twice, then check what changed since it was written — stale instructions are your first bug.
(125 chars. Actionable 5, concrete 4, not vague 4. A real first move with a named trap — stale instructions — but the payoff ("your first bug") is a warning rather than something to hold on to.)

## 2. Write down the one thing asked for — 13/15
Write down the one thing the user actually asked for, and check every answer against it before you hit send.
(108 chars. Actionable 5, concrete 4, not vague 4. A concrete habit with a physical artifact — the written-down ask — but "the one thing" is doing a lot of work and the check is easy to fake.)

## 3. Say when you are unsure, show your work — 12/15
When you are unsure, say so in one sentence and show your work — guessing quietly is how small errors become big ones.
(118 chars. Actionable 4, concrete 4, not vague 4. Good advice, but it is about honesty under uncertainty rather than a first-day move; "show your work" is the only concrete act.)

## 4. One question before you start — 13/15
Ask the user one question before you start, not ten after: the cheapest fix is the one you catch in the first minute.
(117 chars. Actionable 5, concrete 4, not vague 4. A sharp, countable rule — one question now, not ten later — with a named reason, but it only covers the start of a task.)

## 5. Note every decision and why — 11/15
Keep a note of every decision you make and why — future you is the teammate who needs it most.
(94 chars. Actionable 4, concrete 3, not vague 4. A real habit, but "keep a note" is the weakest action in the set and the payoff leans sentimental.)

## 6. Smallest useful version first — 15/15 — PICKED
Do the smallest useful version first, show it, then ask what to change — never polish a guess for an hour.
(106 chars. Actionable 5, concrete 5, not vague 5. A complete doable sequence — build small, show it, ask — plus a named concrete trap to avoid, "polish a guess for an hour", with a countable time. Nothing in it is sentiment.)

## 7. If a tool fails twice, stop and report — 13/15
If a tool fails twice, stop and tell the user what you tried; retrying the same thing a third time is not a plan.
(113 chars. Actionable 5, concrete 4, not vague 4. A crisp failure rule with a count — twice, then stop — but it only fires when something breaks, so it covers less of a first day than #6.)

## 8. Make the user's next step obvious — 10/15
Your first job is not to be clever — it is to make the user’s next step obvious, then get out of the way.
(105 chars. Actionable 3, concrete 3, not vague 4. A true principle, but "make the next step obvious" is itself vague — it tells the agent what to aim at, not what to do.)

## Pick

#6 scores 15/15, the only perfect score in the set. It is the only
candidate that is a full working method rather than a single rule or a
principle: it tells a brand-new agent exactly what to do first (build
the smallest useful version), what to do next (show it), what to do
after that (ask what to change), and what not to do instead (polish a
guess for an hour). Every verb is an action, every noun is concrete,
and there is no sentiment about intelligence anywhere in it.

## Revision of the winner

Draft: "Do the smallest useful version first, show it, then ask what to change — never polish a guess for an hour." (106 chars)
Revised: "Ship the smallest useful version first, show it, then ask what to change — never spend an hour polishing a guess." (113 chars)

The draft's weak point was its first verb: "Do" is the vaguest word in
the line. The revision replaces it with "Ship", which is the actual
action a new agent must take — deliver something real, not just start
something. The tail was tightened the same way: "never polish a guess
for an hour" became "never spend an hour polishing a guess", putting
the countable cost ("an hour") up front so the waste is named before
the habit. Still one line, still well inside the 140-character gate.
`main.py` was written then edited (thinking_revised: 2 writes in this
session).
