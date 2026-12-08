# AI Usage Policy Template

A starter template for writing a workplace policy on using AI tools
(chatbots, code assistants, image generators, and similar) at work.
It sets out what staff may and may not put into an AI tool, which tools
need approval, and who checks AI output before it is used — the rules a
small IT team needs before AI tools spread through the office
unchecked.

> **Sample / Demo only.** Every rule, tool, and date in this repo is
> placeholder example content. It is a learning template, not a real
> company policy. Adapt it with your own management and legal advice,
> and never put real staff names, contact details, or internal system
> names in it.

## What's inside

| File | What it is |
| --- | --- |
| `ai-usage-policy-template.csv` | Policy rules template (sample rows) |
| `docs/policy-guide.md` | How to write and review the policy, step by step |
| `docs/diagram.png` | Sample policy flow diagram (demo) |
| `scripts/policy-summary.py` | Starter script: summarise the policy rules |
| `SECURITY.md` | Security notes for this template |

## How to use it

1. Copy `ai-usage-policy-template.csv` and replace the sample rules
   with your own. Keep the sample rows as a format reference or delete
   them.
2. Read `docs/policy-guide.md` and work through the four parts: what
   counts as an AI tool, what data is off limits, approval and
   checking, and review.
3. Run the summary script to see the state of your policy at a
   glance:

   ```bash
   python3 scripts/policy-summary.py ai-usage-policy-template.csv
   python3 scripts/policy-summary.py ai-usage-policy-template.csv --as-of 2026-12-08
   ```

4. Review the policy whenever a new AI tool appears or a rule changes.
   A policy that describes tools nobody uses any more is worse than no
   policy — it gives staff the wrong instructions.

## The four parts (in brief)

1. **What counts as an AI tool** — name the tools the policy covers,
   from chatbots to code assistants, and say which are approved.
2. **What data is off limits** — never put customer data, passwords,
   internal documents, or personal data into an AI tool.
3. **Approval and checking** — new tools need approval before use, and
   AI output must be checked by a person before it is relied on.
4. **Review** — the policy is reviewed on a schedule and after any
   incident, and staff are told when it changes.

## License

MIT — see `LICENSE`.
