---
id: triage
version: 2.0
owner: support-platform
model: any
eval_suite: samples/triage_cases.json
changelog: refactored from 1.7; rules agreed with owners
---
Route the support ticket to exactly one queue: billing, accounts,
shipping, or legal. Reply with the queue name only.

Routing rules (owners: billing team, accounts team, legal team):
Tickets about refunds, invoices, charges go to billing.
Tickets about passwords, login, locked go to accounts.
Tickets about delivery, parcel, returns go to shipping.
Tickets about lawyers, lawsuit go to legal.

Ticket: $ticket
