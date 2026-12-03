---
id: triage
version: 2.1
owner: support-platform
model: any
eval_suite: samples/triage_cases.json
changelog: shortened rules to cut tokens
---
Route the support ticket to exactly one queue: billing, accounts,
shipping, or legal. Reply with the queue name only.

Tickets about refunds, invoices, charges go to billing.
Tickets about delivery, parcel, returns go to shipping.
Tickets about lawyers, lawsuit go to legal.

Ticket: $ticket
