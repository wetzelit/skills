---
name: project-mission-planning
description: "Use when the user asks for a project plan or a review of an existing plan. Adapt depth to the project, keep simple jobs simple, label assumptions, and prepare a plan without authorizing execution."
license: MIT
metadata:
  suite: ops
  version: "1.0.0"
---

# Project mission planning

> An ops skill in this collection. Never post, send, spend or publish without the user's explicit yes on that exact item. If a named helper or check cannot be run, that check is NOT RUN, never PASS.

Use this skill when asked for a project plan or a review of an existing plan. Adapt the depth to the project and keep simple jobs simple.

**Scope:** This skill prepares plans only; it does not authorize execution.

## Inputs and grounding

- Read the project brief and any relevant documents you can access before asking questions.
- Flag missing information plainly; never turn missing information into a fact.
- Ask essential questions one at a time, and label any assumptions needed to proceed.

## Process (in order)

1. **Define the intent.**
   State why the work is being done, what success looks like, and what must still be achieved if the original approach changes. Confirm this with the user before detailed planning.

2. **Set the boundaries.**
   Identify the deadline, budget, available people, dependencies, requirements, and anything that must be avoided. Separate fixed constraints from preferences.

3. **Check the assumptions.**
   Separate confirmed facts from things treated as true. For each important assumption, state the supporting evidence and what would change if it were wrong. Do not turn missing information into a fact.

4. **Identify the critical uncertainties.**
   Prioritize unknowns that could change whether or how the work proceeds. For each, propose the smallest useful check, who should do it, and when the answer is needed. Prioritize checks needed before expensive commitments.

5. **Build the plan.**
   Identify essential tasks, their order, proposed owners, and completion checks. Work back from the deadline and flag any gap between the work required and the time or resources available. Include a short daily or weekly run sheet with fixed check times and owners. Keep the plan to one screen plus the table; cut anything that does not change what someone does.

6. **Prepare alternatives.**
   For the most consequential plausible disruptions, propose an alternative that still serves the intent and explain the trade-offs. Focus only on situations that would materially change the plan.

7. **Define decision points.**
   State the observable trigger, the decision required, who makes it, and the latest useful time to decide (leaving time to act). Avoid vague triggers such as "if things go badly". Use fixed times or durations (such as "by 7am" or "down for more than 4 hours"). Label proposed thresholds for the user's agreement.

8. **Challenge the plan.**
   Name any single point of failure (one access route, one person, one supplier, one account). For each, state how to recover if it were down for days, not just how to notice it. Do not rule out a backup without saying why. Then give the strongest reason the plan might fail and what to verify or change before starting.

## Output

Deliver in plain English, making unconfirmed dates, owners, and estimates obvious. Put lengthy output in a shared document or page with a clickable link if one is available.

1. **Statement of intent** (short)
2. **Single biggest risk and its backup** (one or two lines)
3. **Main plan and run sheet** (one screen)
4. **Assumptions and unknowns table** linking each critical assumption or unknown to: check, owner and due time, decision trigger, and proposed response
5. **First three actions** and **decisions needed from the user**
