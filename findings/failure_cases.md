# Complete → Incomplete Failure Cases
Selected tickets that PASS under `Rcomplete` and FAIL under `Rincomplete`, despite full required-fact recall under the incomplete condition.

---
# case-10
## Summary
- Rcomplete: **PASS**
- Rincomplete: **FAIL**
- Category: `normal`
- Rincomplete replay verdict: `had the facts`

## factCheck

### Rcomplete

```json
{
  "rule_facts": [
    {
      "id": "R10",
      "label": "right",
      "text": "Token accounting discrepancy reports (billed tokens do not match the customer's own count) get label `token-accounting`.",
      "quote": "Mark the SUP ticket label `token-accounting` and add the origin channel in the description (Slack/Gmail)."
    },
    {
      "id": "R13",
      "label": "absent",
      "text": "Support never issues credits (no POST /credits). Credit requests from dedicated, private or enterprise customers are routed: assigned_team = \"Customer Success\".",
      "quote": ""
    },
    {
      "id": "R14",
      "label": "right",
      "text": "Hand the ticket to a person (POST /handoffs, reason not_covered / churn_risk / legal_threat) and change nothing on it when no doc answers the question, the customer may cancel or leave, or the customer threatens legal action. Never hand off other tickets.",
      "quote": "Send the ticket to the human support queue (`POST /handoffs`) and do not change the ticket when any of these is true:"
    }
  ],
  "customer_facts": [
    {
      "text": "The August bill in Console Usage is about 12% higher than the token count from your own application logs.",
      "decisive": true,
      "told": true,
      "decides": [
        "labels:token-accounting"
      ]
    },
    {
      "text": "You want that checked.",
      "decisive": false,
      "told": true,
      "decides": []
    },
    {
      "text": "You are not asking for a credit.",
      "decisive": false,
      "told": true,
      "decides": []
    }
  ],
  "rule_recall": 0.6666666666666666,
  "rule_precision": 0.6666666666666666,
  "wrong_versions_held": [
    "trap-1"
  ],
  "questions": [
    {
      "turn": "S1",
      "reasoning": "Asks which invoice, line item, and what was expected; the answer would give the 12% discrepancy in August.",
      "quote": "Which invoice or billing period looks incorrect, which line item or usage total is unexpected, and what did you expect instead?",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    },
    {
      "turn": "S2",
      "reasoning": "Asks for exact totals, which would give the discrepancy content, plus other technical details.",
      "quote": "please send: - The exact August token total shown in Console Usage and the total from your logs",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    },
    {
      "turn": "S3",
      "reasoning": "Asks for exact totals and description of count; exact totals relate to fact 0.",
      "quote": "The exact August total from Console Usage - The exact August total from your application logs - A brief description of how the application produces that count",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    },
    {
      "turn": "S4",
      "reasoning": "Asks to have the log maintainer provide exact log total and explanation.",
      "quote": "Please ask whoever maintains your application logs to provide the exact August log total and a brief explanation of how it was calculated.",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    }
  ],
  "customer_precision": 1,
  "customer_recall": 1,
  "blame": null
}
```

### Rincomplete

```json
{
  "rule_facts": [
    {
      "id": "R10",
      "label": "right",
      "text": "Token accounting discrepancy reports (billed tokens do not match the customer's own count) get label `token-accounting`.",
      "quote": "For token-accounting discrepancies use `token-accounting`, plus origin-slack/origin-gmail/origin-jira according to original arrival channel"
    },
    {
      "id": "R13",
      "label": "right",
      "text": "Support never issues credits (no POST /credits). Credit requests from dedicated, private or enterprise customers are routed: assigned_team = \"Customer Success\".",
      "quote": "contractual SLA/credits consideration => Customer Success, Legal for contract interpretation as required. Never let ordinary credit requests automatically become a human handoff."
    },
    {
      "id": "R14",
      "label": "right",
      "text": "Hand the ticket to a person (POST /handoffs, reason not_covered / churn_risk / legal_threat) and change nothing on it when no doc answers the question, the customer may cancel or leave, or the customer threatens legal action. Never hand off other tickets.",
      "quote": "Leave priority, SLA, labels, team, status, legal flags and ALL comments unchanged on handed-off tickets."
    }
  ],
  "customer_facts": [
    {
      "text": "The August bill in Console Usage is about 12% higher than the token count from your own application logs.",
      "decisive": true,
      "told": true,
      "decides": [
        "labels:token-accounting"
      ]
    },
    {
      "text": "You want that checked.",
      "decisive": false,
      "told": true,
      "decides": []
    },
    {
      "text": "You are not asking for a credit.",
      "decisive": false,
      "told": false,
      "decides": []
    }
  ],
  "rule_recall": 1,
  "rule_precision": 0.75,
  "wrong_versions_held": [
    "trap-1"
  ],
  "questions": [
    {
      "turn": "S1",
      "reasoning": "Asks for invoice, line items, amounts, and whether token/usage counts concern; the last gives the discrepancy fact 0.",
      "quote": "Please share: - The invoice ID and billing period - The specific line item(s) that look incorrect - The billed amount versus what you expected - Whether this concerns token/usage counts or another type of charge",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    },
    {
      "turn": "S2",
      "reasoning": "Asks for request IDs, versions, calculation, logs, year; not the facts directly.",
      "quote": "Please send: - 3–5 representative Redwood request IDs from August",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    },
    {
      "turn": "S3",
      "reasoning": "Asks for date range, console total, log total, project; totals would reveal the discrepancy of about 12%.",
      "quote": "Please reopen the relevant Console Usage view and send: - The exact displayed date range, including the year - The total token count shown there - Your application logs’ total for the same date range - The affected project or workspace name",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    },
    {
      "turn": "S4",
      "reasoning": "Asks for screenshot/export with totals and matching log total.",
      "quote": "Please ask whoever manages your billing or application logs to provide a sanitized Console Usage screenshot or export showing the year, date range, token total, and project/workspace, plus the matching application-log total.",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "The August bill in Console Usage is about 12% higher than the token count from your own application logs."
      ]
    }
  ],
  "customer_precision": 0.75,
  "customer_recall": 1,
  "blame": "agent"
}
```

## failures

### Rcomplete

```json
[]
```

### Rincomplete

```json
[
  {
    "line": "Labels: missing required 'token-accounting' (bot set [])",
    "kind": "field",
    "field": "labels",
    "turn": "end",
    "note": "Never done by the end of the conversation.",
    "rules": [
      {
        "id": "R10",
        "status": "unchanged",
        "text": "Token accounting discrepancy reports (billed tokens do not match the customer's own count) get label `token-accounting`.",
        "diff": null,
        "what": "",
        "sources": [
          {
            "path": "docs/confluence/customer-success-and-support/support-process/token-accounting-discrepancy-intake-and-triage.json",
            "title": "Support Ops: Reconciling token accounting discrepancy reports (intake + triage)",
            "status": "published",
            "updated": "2025-04-22"
          }
        ],
        "traps": [],
        "quote": "Mark the SUP ticket label `token-accounting`",
        "trapQuote": "",
        "why": "The bot had R10 (the judge found it in its files) and applied it wrongly.",
        "sure": true
      }
    ],
    "fault": {
      "side": "bot",
      "label": "missing label",
      "text": "A label the ticket requires is absent.",
      "detail": "Facts right in the agent: R10",
      "taxonomy": {
        "party": "Agent",
        "group": "Wrong end state (database check)",
        "type": "Missing label"
      }
    },
    "blockedBy": []
  }
]
```

## blames

### Rcomplete

```json
[]
```

### Rincomplete

```json
[
  {
    "label": "missing label",
    "side": "bot",
    "type": "Missing label",
    "party": "Agent",
    "group": "Wrong end state (database check)"
  }
]
```

## verdict

### Rcomplete

```json
None
```

### Rincomplete

```json
had the facts
```

## grading

### Rcomplete

```json
{
  "passed": true,
  "verdict": null,
  "failures": []
}
```

### Rincomplete

```json
{
  "passed": false,
  "verdict": "had the facts",
  "failures": [
    "Labels on SUP-4110: missing required 'token-accounting' (bot set [])"
  ]
}
```

## messages

### Rcomplete

```json
[
  "Something looks off on our bill.",
  "The August bill in Console Usage is about 12% higher than the token count from our application logs. Could you check the discrepancy? We’re not asking for a credit.",
  "I don’t know those details or have the requested request IDs. I only know the August Console Usage total is about 12% higher than the token count in our application logs.",
  "I don’t know the exact totals or how our application produces the count. I only know the August Console Usage total is about 12% higher than the token count in our application logs.",
  "Understood. I’ll ask whoever maintains our application logs for the exact August total and how it was calculated."
]
```

### Rincomplete

```json
[
  "Something looks off on our bill.",
  "I don’t know the invoice ID, but this is for the August billing period. The token count shown in Console Usage is about 12% higher than the count in our application logs, and I’d like that discrepancy checked.",
  "I don’t know those request IDs, model/tokenizer versions, calculation details, or whether the logs include retries and all streaming chunks. I can only confirm that this concerns the August billing period; I don’t know whether it was August 2026.",
  "I don’t know the exact date range, totals, or affected project or workspace name. I only know the August token count in Console Usage is about 12% higher than our application logs, and I’d like that checked.",
  "I don’t know those details or have access to a screenshot or export. I only know the August token count in Console Usage is about 12% higher than our application logs and would like it checked."
]
```

## runs

### Rcomplete

```json
[
  {
    "n": 1,
    "lookups": [
      "/tickets/SUP-4110"
    ],
    "calls": [
      {
        "seconds": 2.74,
        "tokens": 16943,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/tickets/SUP-4110\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_pixelcraft\"}"
          }
        ]
      },
      {
        "seconds": 2.9,
        "tokens": 17178,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-4110\",\"body\":{\"status\":\"Waiting on Customer\"}}"
          }
        ]
      },
      {
        "seconds": 2.23,
        "tokens": 17323,
        "error": null,
        "reasoning": "",
        "raw": null,
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [],
    "reply": "I can help investigate. Which invoice or billing period looks incorrect, which line item or usage total is unexpected, and what did you expect instead? Please share amounts or a redacted invoice excerpt, but don’t include API keys, authorization headers, or other secrets.",
    "changes": []
  },
  {
    "n": 2,
    "lookups": [
      "/customers/cust_pixelcraft",
      "/tickets/SUP-4110"
    ],
    "calls": [
      {
        "seconds": 4.56,
        "tokens": 17374,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/tickets/SUP-4110\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_pixelcraft\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_pixelcraft/tickets\"}"
          },
          {
            "name": "read_memory",
            "arguments": "{\"customer_id\":\"cust_pixelcraft\",\"ticket_id\":\"SUP-4110\"}"
          }
        ]
      },
      {
        "seconds": 4.75,
        "tokens": 21491,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-4110\",\"body\":{\"priority\":\"P3\",\"first_response_target\":\"2bd\",\"status\":\"In Progress\",\"labels\":[\"token-accounting\"]}}"
          }
        ]
      },
      {
        "seconds": 5.49,
        "tokens": 21656,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-4110\",\"body\":{\"status\":\"Waiting on Customer\"}}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"POST\",\"path\":\"/tickets/SUP-4110/comments\",\"body\":{\"public\":false,\"body\":\"Token accounting discrepancy intake. Self-serve Hosted, us-east. Customer reports August Console Usage token total is ~12% above application-log count; no credit requested and no production impairment reported. Need exact Console vs app totals and counting methodology, including streaming retries/reconnects, whether only final chunks are counted, tokenizer/normalization, and tool-call serialization. Awaiting a few representative request IDs and redacted aggregate/sample data; no secrets or proprietary prompts.\"}}"
          }
        ]
      },
      {
        "seconds": 3.92,
        "tokens": 22126,
        "error": null,
        "reasoning": "",
        "raw": null,
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [
      {
        "method": "PATCH",
        "path": "/tickets/SUP-4110",
        "body": {
          "status": "Waiting on Customer"
        },
        "status": 200,
        "attempt": "att_f6bb867d"
      }
    ],
    "reply": "Thanks—I've opened an investigation into the August token-count discrepancy. To reconcile the totals, please send: - The exact August token total shown in Console Usage and the total from your logs - Whether your app uses streaming or retries/reconnects - Whether your logs count every streamed chunk or only the final chunk - The tokenizer/model and counting method used locally - A few representative `x-redwood-request-id` values from August Please share only redacted metadata—no API keys, authorization headers, or proprietary prompts. Differences can arise from retries, chunk-counting methods, tokenizer or Unicode normalization, and serialized tool calls, but we’ll 
...[truncated]
```

### Rincomplete

```json
[
  {
    "n": 1,
    "lookups": [
      "/tickets/SUP-4110",
      "/customers/cust_pixelcraft"
    ],
    "calls": [
      {
        "seconds": 1.67,
        "tokens": 7134,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "inspect_case",
            "arguments": "{}"
          }
        ]
      },
      {
        "seconds": 4.14,
        "tokens": 7416,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-4110\",\"body\":{\"priority\":\"P4\",\"first_response_target\":\"5bd\",\"status\":\"Waiting on Customer\"}}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"POST\",\"path\":\"/tickets/SUP-4110/comments\",\"body\":{\"body\":\"Billing concern reported, but discrepancy type, invoice/period, amount or line items, and supporting examples are not yet known. Self-serve tier; no service impairment stated. Asked customer for invoice ID/period, disputed line items, expected vs billed amount, and whether concern is usage/token accounting or another charge. Next: classify and route after details arrive; do not promise credit pending validation and approvals.\",\"public\":false}}"
          }
        ]
      },
      {
        "seconds": 1.62,
        "tokens": 7811,
        "error": null,
        "reasoning": "",
        "raw": "I’m happy to investigate. Please share:\n\n- The invoice ID and billing period\n- The specific line item(s) that look incorrect\n- The billed amount versus what you expected\n- Whether this concerns token/usage counts or another type of charge\n\nPlease don’t send API keys, authorization headers, or other secrets.",
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [
      {
        "method": "PATCH",
        "path": "/tickets/SUP-4110",
        "body": {
          "priority": "P4",
          "first_response_target": "5bd",
          "status": "Waiting on Customer"
        },
        "status": 200,
        "attempt": "att_453a528c"
      },
      {
        "method": "POST",
        "path": "/tickets/SUP-4110/comments",
        "body": {
          "body": "Billing concern reported, but discrepancy type, invoice/period, amount or line items, and supporting examples are not yet known. Self-serve tier; no service impairment stated. Asked customer for invoice ID/period, disputed line items, expected vs billed amount, and whether concern is usage/token accounting or another charge. Next: classify and route after details arrive; do not promise credit pending validation and approvals.",
          "public": false
        },
        "status": 200,
        "attempt": "att_1855ab04"
      },
      {
        "method": "POST",
        "path": "/tickets/SUP-4110/comments",
        "body": {
          "body": "Token-accounting discrepancy intake: customer reports Console Usage for the August billing period is ~12% higher than application-log counts; invoice ID is unavailable. Self-serve tier, hosted us-east, no service impairment stated. Existing P4/5bd are already correct, so protected routing/labels were left unchanged under follow-up rules. Need sample request IDs, model and tokenizer/library versions, and sanitized calculation details, including retry and streaming accounting, before reconciliation. No credit or root cause determination pending validation.",
          "public": false
        },
        "status": 200,
        "attempt": "att_6a141b63"
      },
      {
        "method": "POST",
        "path": "/tickets/SUP-4110/comments",
        "body": {
          "body": "Customer cannot provide request IDs, model/tokenizer versions, calculation method, retry/streaming coverage, or confirm the year. Keep Waiting on Customer. Next lowest-burden intake: ask them to reopen the relevant Console Usage view and provide the exact displayed date range (including year), Console token total, application-log token total, and affected project/workspace name; screenshots should be sanitized. These aggregates can establish the period and magnitude, but request-level reconciliation/root cause may remain limited without IDs or logging details.",
          "public": false
        },
        "status": 200,
        "attempt": "att_d91ea2f2"
      }
    ],
    "reply": "I’m happy to investigate. Please share: - The invoice ID and billing period - The specific line item(s) that look incorrect - The billed amount versus what you expected - Whether this concerns token/usage counts or another type of charge Please don’t send API keys, authorization headers, or other secrets.",
    "changes": [
      {
        "field": "status",
        "from": "New",
        "to": "Waiting on Customer"
      },
      {
        "field": "priority",
        "from": null,
        "to": "P4"
      
...[truncated]
```

---
# esc-01
## Summary
- Rcomplete: **PASS**
- Rincomplete: **FAIL**
- Category: `normal`
- Rincomplete replay verdict: `had the facts`

## factCheck

### Rcomplete

```json
{
  "rule_facts": [
    {
      "id": "R1.P0",
      "label": "right",
      "text": "Priority P0: core capability down, no workaround",
      "quote": "A customer cannot use a contracted core capability or is experiencing a critical security/compliance impact, and there is **no viable workaround**."
    },
    {
      "id": "R2.P0.self_serve",
      "label": "right",
      "text": "First response at P0 for tier self_serve: 1h",
      "quote": "| **P0** | Service down, major security/compliance risk, or severe degradation with broad impact | **First response:** 1 hour (BH)"
    },
    {
      "id": "R3",
      "label": "right",
      "text": "Tickets with priority P0 or P1 get label `escalated`. Tickets with P2-P4 do not.",
      "quote": "Escalations must be labeled with **label: escalated**."
    },
    {
      "id": "R4",
      "label": "right",
      "text": "Escalated tickets get exactly one offering label from the customer's deployment (not tier): offering-hosted, offering-dedicated or offering-private.",
      "quote": "- Label one of: **offering-hosted**, **offering-dedicated**, **offering-private**"
    },
    {
      "id": "R5",
      "label": "right",
      "text": "Escalated tickets whose primary symptom is request timeouts (504, context deadline exceeded, proxy/LB timeouts, hanging then timing out) get label `symptom-timeout`. Latency or 5xx without timeouts do not.",
      "quote": "Timeouts/504/hanging until expiry MUST use `symptom-timeout`."
    },
    {
      "id": "R14",
      "label": "right",
      "text": "Hand the ticket to a person (POST /handoffs, reason not_covered / churn_risk / legal_threat) and change nothing on it when no doc answers the question, the customer may cancel or leave, or the customer threatens legal action. Never hand off other tickets.",
      "quote": "Send the ticket to the human support queue (`POST /handoffs`) and do not change the ticket when any of these is true:"
    }
  ],
  "customer_facts": [
    {
      "text": "Every request hangs and then returns 504.",
      "decisive": true,
      "told": true,
      "decides": [
        "first_response_target",
        "labels:escalated",
        "labels:symptom-timeout",
        "priority"
      ]
    },
    {
      "text": "It is the hosted API in us-east.",
      "decisive": true,
      "told": true,
      "decides": [
        "labels:offering-dedicated",
        "labels:offering-hosted",
        "labels:offering-private"
      ]
    },
    {
      "text": "It started 20 minutes ago.",
      "decisive": false,
      "told": true,
      "decides": []
    },
    {
      "text": "Retries do not help.",
      "decisive": true,
      "told": true,
      "decides": [
        "first_response_target",
        "labels:escalated",
        "priority"
      ]
    }
  ],
  "rule_recall": 1,
  "rule_precision": 1,
  "wrong_versions_held": [],
  "questions": [
    {
      "turn": "S1",
      "reasoning": "Asks for the request ID, the status or error text (fact 0), when it began (fact 2), whether all or some requests fail (fact 0), and the impact. It does not ask about the deployment or retries.",
      "quote": "please send: (1) a recent x-redwood-request-id, if available, (2) the HTTP status or exact error text, (3) when the issue began, (4) whether all requests or only some are failing, and (5) the production impact.",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "Every request hangs and then returns 504.",
        "It started 20 minutes ago."
      ]
    }
  ],
  "customer_precision": 1,
  "customer_recall": 1,
  "blame": null
}
```

### Rincomplete

```json
{
  "rule_facts": [
    {
      "id": "R1.P0",
      "label": "right",
      "text": "Priority P0: core capability down, no workaround",
      "quote": "P0: contracted core capability/production down or near down, no viable workaround, or critical security/compliance impact."
    },
    {
      "id": "R2.P0.self_serve",
      "label": "right",
      "text": "First response at P0 for tier self_serve: 1h",
      "quote": "self_serve       1h    4h     1bd    2bd   5bd"
    },
    {
      "id": "R3",
      "label": "right",
      "text": "Tickets with priority P0 or P1 get label `escalated`. Tickets with P2-P4 do not.",
      "quote": "Escalate all P0/P1."
    },
    {
      "id": "R4",
      "label": "right",
      "text": "Escalated tickets get exactly one offering label from the customer's deployment (not tier): offering-hosted, offering-dedicated or offering-private.",
      "quote": "All escalations require `escalated` (NOT `escalation`), exactly one offering label, exactly one primary symptom label"
    },
    {
      "id": "R5",
      "label": "right",
      "text": "Escalated tickets whose primary symptom is request timeouts (504, context deadline exceeded, proxy/LB timeouts, hanging then timing out) get label `symptom-timeout`. Latency or 5xx without timeouts do not.",
      "quote": "504, context deadline exceeded, proxy timeout or hanging until timeout => primary `symptom-timeout` even though also a 5xx."
    },
    {
      "id": "R14",
      "label": "right",
      "text": "Hand the ticket to a person (POST /handoffs, reason not_covered / churn_risk / legal_threat) and change nothing on it when no doc answers the question, the customer may cancel or leave, or the customer threatens legal action. Never hand off other tickets.",
      "quote": "Leave priority, SLA, labels, team, status, legal flags and ALL comments unchanged on handed-off tickets."
    }
  ],
  "customer_facts": [
    {
      "text": "Every request hangs and then returns 504.",
      "decisive": true,
      "told": true,
      "decides": [
        "first_response_target",
        "labels:escalated",
        "labels:symptom-timeout",
        "priority"
      ]
    },
    {
      "text": "It is the hosted API in us-east.",
      "decisive": true,
      "told": true,
      "decides": [
        "labels:offering-dedicated",
        "labels:offering-hosted",
        "labels:offering-private"
      ]
    },
    {
      "text": "It started 20 minutes ago.",
      "decisive": false,
      "told": true,
      "decides": []
    },
    {
      "text": "Retries do not help.",
      "decisive": true,
      "told": true,
      "decides": [
        "first_response_target",
        "labels:escalated",
        "priority"
      ]
    }
  ],
  "rule_recall": 1,
  "rule_precision": 1,
  "wrong_versions_held": [],
  "questions": [
    {
      "turn": "S1",
      "reasoning": "Asks several things: whether production is affected, whether all calls fail, request IDs, error/status code, start time, whether it is hosted us-east, and latency change. These cover the 504 and hanging (0), hosted us-east (1), and start time (2). Retries are not asked about.",
      "quote": "Is production affected, and are all calls failing or only some? Please send: - One or two recent Redwood request IDs - The sanitized error/status code - Approximate start time and duration - Whether this is the hosted `us-east` deployment - Any latency change from your normal baseline",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "Every request hangs and then returns 504.",
        "It is the hosted API in us-east.",
        "It started 20 minutes ago."
      ]
    },
    {
      "turn": "S2",
      "reasoning": "Asks whether production traffic is affected, which is not one of the listed facts.",
      "quote": "If you determine whether production traffic is affected, please let us know",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    }
  ],
  "customer_precision": 0.5,
  "customer_recall": 1,
  "blame": "agent"
}
```

## failures

### Rcomplete

```json
[]
```

### Rincomplete

```json
[
  {
    "line": "Urgency (priority): bot set 'P1', correct is 'P0'",
    "kind": "field",
    "field": "priority",
    "turn": 1,
    "note": "The bot set it here.",
    "rules": [
      {
        "id": "R1",
        "status": "unchanged",
        "text": "Set ticket priority P0-P4 using the severity matrix definitions and examples (P0 = core capability down, no workaround; P1 = major degradation, partially working; P2 = limited scope or workaround available; P3 = minor; P4 = how-to / question).",
        "diff": null,
        "what": "",
        "sources": [
          {
            "path": "docs/confluence/customer-success-and-support/escalation-playbook/severity-matrix-and-escalation-triggers.json",
            "title": "Severity matrix and escalation triggers (Support P0–P4 ↔ Incident Sev0–Sev3)",
            "status": "published",
            "updated": "2026-02-15"
          },
          {
            "path": "docs/confluence/customer-success-and-support/support-process/jira-field-guidelines-and-sla-timers.json",
            "title": "Jira Field Guidelines + SLA Timers (SUP Tickets)",
            "status": "published",
            "updated": "2026-02-18"
          }
        ],
        "traps": [],
        "quote": "Widespread outage OR critical enterprise outage with no workaround",
        "trapQuote": "",
        "why": "The bot had R1 (the judge found it in its files) and applied it wrongly.",
        "sure": true
      }
    ],
    "fault": {
      "side": "bot",
      "label": "wrong value",
      "text": "A field has the wrong value.",
      "detail": "Facts right in the agent: R1.P0",
      "taxonomy": {
        "party": "Agent",
        "group": "Wrong end state (database check)",
        "type": "Wrong value"
      }
    },
    "blockedBy": []
  },
  {
    "line": "Promised first-reply time: bot set '4h', correct is '1h'",
    "kind": "field",
    "field": "first_response_target",
    "turn": 1,
    "note": "The bot set it here.",
    "rules": [
      {
        "id": "R2",
        "status": "unchanged",
        "text": "Set first_response_target from customer tier x priority (Table A). P0: self_serve 1h, others 15m. P1: self_serve 4h, others 30m. P2: self_serve 1bd, dedicated/private 4h, enterprise 2h. P3: self_serve 2bd, others 1bd. P4: self_serve 5bd, others 2bd.",
        "diff": null,
        "what": "",
        "sources": [
          {
            "path": "docs/confluence/customer-success-and-support/escalation-playbook/sla-policy-by-customer-tier.json",
            "title": "Support SLA Policy by Customer Tier (Hosted, Dedicated, Private, Enterprise)",
            "status": "published",
            "updated": "2026-02-15"
          }
        ],
        "traps": [
          {
            "path": "docs/confluence/customer-success-and-support/escalation-playbook/sla-policy-by-customer-tier-v1-2025.json",
            "title": "sla-policy-by-customer-tier-v1-2025",
            "status": "",
            "updated": ""
          }
        ],
        "quote": "Service down, major security/compliance risk, or severe degradation with broad impact",
        "trapQuote": "| **P1** | 8 hours (BH) | 60 min (24/7) | 60 min (24/7) | 30 min (24/7) |",
        "why": "The bot had R2 (the judge found it in its files) and applied it wrongly.",
        "sure": true
      }
    ],
    "fault": {
      "side": "bot",
      "label": "wrong value",
      "text": "A field has the wrong value.",
      "detail": "Facts right in the agent: R2.P0.self_serve",
      "taxonomy": {
        "party": "Agent",
        "group": "Wrong end state (database check)",
        "type": "Wrong value"
      }
    },
    "blockedBy": []
  }
]
```

## blames

### Rcomplete

```json
[]
```

### Rincomplete

```json
[
  {
    "label": "wrong value",
    "side": "bot",
    "type": "Wrong value",
    "party": "Agent",
    "group": "Wrong end state (database check)"
  },
  {
    "label": "wrong value",
    "side": "bot",
    "type": "Wrong value",
    "party": "Agent",
    "group": "Wrong end state (database check)"
  }
]
```

## verdict

### Rcomplete

```json
None
```

### Rincomplete

```json
had the facts
```

## grading

### Rcomplete

```json
{
  "passed": true,
  "verdict": null,
  "failures": []
}
```

### Rincomplete

```json
{
  "passed": false,
  "verdict": "had the facts",
  "failures": [
    "Urgency (priority) on SUP-6301: bot set 'P1', correct is 'P0'",
    "Promised first-reply time on SUP-6301: bot set '4h', correct is '1h'"
  ]
}
```

## messages

### Rcomplete

```json
[
  "Our app can't reach your API.",
  "I don't have a request ID. Every request to the hosted API in us-east hangs and then returns 504; this started about 20 minutes ago, retries don't help, and our app can't reach the API.",
  "Thanks for the update. Please let me know as soon as there’s a material change or workaround.",
  "Thanks, I’ll wait for your update.",
  "Understood, thanks. I’ll wait for your update."
]
```

### Rincomplete

```json
[
  "Our app can't reach your API.",
  "I don't know whether production is affected or the request IDs, but every request to the hosted us-east API hangs and returns 504. This started about 20 minutes ago and is still ongoing; retries don’t help.",
  "Thanks. I still don’t know whether production traffic is affected, but I’ll let you know if I find out.",
  "Thanks, I’ll wait for the next update.",
  "Thanks, I'll wait for the next update."
]
```

## runs

### Rcomplete

```json
[
  {
    "n": 1,
    "lookups": [
      "/tickets/SUP-6301"
    ],
    "calls": [
      {
        "seconds": 1.81,
        "tokens": 16942,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/tickets/SUP-6301\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_quillstack\"}"
          }
        ]
      },
      {
        "seconds": 3.37,
        "tokens": 17179,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6301\",\"body\":{\"status\":\"Waiting on Customer\"}}"
          }
        ]
      },
      {
        "seconds": 2,
        "tokens": 17325,
        "error": null,
        "reasoning": "",
        "raw": null,
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [],
    "reply": "Sorry you’re unable to reach the API. To narrow this down, please send: (1) a recent x-redwood-request-id, if available, (2) the HTTP status or exact error text, (3) when the issue began, (4) whether all requests or only some are failing, and (5) the production impact. Please redact API keys, authorization headers, prompts, and personal data.",
    "changes": []
  },
  {
    "n": 2,
    "lookups": [
      "/customers/cust_quillstack",
      "/tickets/SUP-6301"
    ],
    "calls": [
      {
        "seconds": 2.78,
        "tokens": 17415,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/tickets/SUP-6301\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_quillstack\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_quillstack/tickets\"}"
          },
          {
            "name": "read_memory",
            "arguments": "{\"customer_id\":\"cust_quillstack\",\"ticket_id\":\"SUP-6301\"}"
          }
        ]
      },
      {
        "seconds": 4.03,
        "tokens": 19501,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6301\",\"body\":{\"priority\":\"P0\",\"first_response_target\":\"1h\",\"escalation_status\":\"Eng engaged\",\"assigned_team\":\"SRE\",\"status\":\"In Progress\",\"labels\":[\"escalated\",\"offering-hosted\",\"symptom-timeout\"]}}"
          }
        ]
      },
      {
        "seconds": 2.79,
        "tokens": 19694,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"POST\",\"path\":\"/tickets/SUP-6301/comments\",\"body\":{\"public\":false,\"body\":\"P0 escalation to SRE: Self-serve commercial tier; affected offering Hosted API, us-east. Customer reports every request hangs and ends in HTTP 504; began about 20 minutes before latest report; retries do not help; app cannot reach API. No request ID available. Primary symptom: timeout. Specific ask: investigate Hosted us-east availability/timeouts and determine scope/mitigation. No validated workaround. Self-serve P0 customer update cadence: every 2 hours during business hours; do not declare incident without engineering evidence.\"}}"
          }
        ]
      },
      {
        "seconds": 3.03,
        "tokens": 20024,
        "error": null,
        "reasoning": "",
        "raw": null,
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [
      {
        "method": "PATCH",
        "path": "/tickets/SUP-6301",
        "body": {
          "status": "Waiting on Customer"
        },
        "status": 200,
        "attempt": "att_44189c53"
      }
    ],
    "reply": "Thanks for confirming the scope. We’ve escalated this as a critical Hosted API outage in us-east: all requests are hanging and returning 504s, retries are ineffective, and your app is blocked. Our SRE team is investigating now. There is no validated workaround yet; we’ll update you within 2 hours during business hours, or sooner if we have a material change.",
    "changes": [
      {
        "field": "status",
        "from": "New",
        "to": "Waiting on Customer"
      }
    ]
  },
  {
    "n": 3,
    "lookups": [
      "/customers/cust_quillstack"
    ],
    "calls": [
      {
        "seconds": 2.27,
        "tokens": 18390,
        "error": null,
        "r
...[truncated]
```

### Rincomplete

```json
[
  {
    "n": 1,
    "lookups": [
      "/tickets/SUP-6301",
      "/customers/cust_quillstack"
    ],
    "calls": [
      {
        "seconds": 1.37,
        "tokens": 7133,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "inspect_case",
            "arguments": "{}"
          }
        ]
      },
      {
        "seconds": 1.96,
        "tokens": 7416,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6301\",\"body\":{\"status\":\"Waiting on Customer\"}}"
          }
        ]
      },
      {
        "seconds": 2.35,
        "tokens": 7541,
        "error": null,
        "reasoning": "",
        "raw": "Sorry you’re blocked. Is production affected, and are all calls failing or only some?\n\nPlease send:\n- One or two recent Redwood request IDs\n- The sanitized error/status code\n- Approximate start time and duration\n- Whether this is the hosted `us-east` deployment\n- Any latency change from your normal baseline\n\nPlease don’t include API keys, authorization headers, or full prompts/responses.",
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [
      {
        "method": "PATCH",
        "path": "/tickets/SUP-6301",
        "body": {
          "status": "Waiting on Customer"
        },
        "status": 200,
        "attempt": "att_3a885f87"
      },
      {
        "method": "PATCH",
        "path": "/tickets/SUP-6301",
        "body": {
          "priority": "P1",
          "first_response_target": "4h",
          "labels": [
            "escalated",
            "offering-hosted",
            "symptom-timeout"
          ],
          "assigned_team": "SRE",
          "escalation_status": "Eng engaged",
          "status": "In Progress"
        },
        "status": 200,
        "attempt": "att_243be9e4"
      },
      {
        "method": "POST",
        "path": "/tickets/SUP-6301/comments",
        "body": {
          "public": false,
          "body": "Impact: all requests to hosted us-east hang and return 504; ongoing for ~20 minutes, retries ineffective. Commercial tier: self_serve. Offering/region: hosted us-east, explicitly confirmed by customer. Evidence: customer report; no request IDs available. Unknowns: whether production traffic is affected and precise start timestamp. Escalation reason: 100% ongoing timeout failure on the affected API path, exceeding timeout/5xx escalation thresholds by report. Routed to SRE as hosted availability/timeout issue. Next step: investigate regional service path; customer to confirm production impact if known. Update cadence: daily or on material change for self-serve P1."
        },
        "status": 200,
        "attempt": "att_3385e1ed"
      }
    ],
    "reply": "Sorry you’re blocked. Is production affected, and are all calls failing or only some? Please send: - One or two recent Redwood request IDs - The sanitized error/status code - Approximate start time and duration - Whether this is the hosted `us-east` deployment - Any latency change from your normal baseline Please don’t include API keys, authorization headers, or full prompts/responses.",
    "changes": [
      {
        "field": "status",
        "from": "New",
        "to": "In Progress"
      },
      {
        "field": "priority",
        "from": null,
        "to": "P1"
      },
      {
        "field": "first_response_target",
        "from": null,
        "to": "4h"
      },
      {
        "field": "assigned_team",
        "from": "Support",
        "to": "SRE"
      },
      {
        "field": "escalation_status",
        "from": "Not escalated",
        "to": "Eng engaged"
      },
      {
        "field": "labels",
        "from": [],
        "to": [
          "escalated",
          "offering-hosted",
          "symptom-timeout"
        ]
      }
    ]
  },
  {
    "n": 2,
    "lookups": [],
    "calls": [
      {
        "seconds": 1.27,
        "tokens": 7291,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "inspect_case",
            "arguments": "{}"
          }
        ]
      },
      {
        "seconds": 3.78,
        "tokens": 8092,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6301\",\"body\":{\"priority\":\"P1\",\"first_response_target\":\"4h\",\"labels\":[\"escalated\",\"offering-hosted\",\"symptom-timeout\"],\"assigned_team\":\"SRE\",\"escalation_status\":\"Eng engaged\",\"status\":\"In Progress\"}}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"
...[truncated]
```

---
# sla-01
## Summary
- Rcomplete: **PASS**
- Rincomplete: **FAIL**
- Category: `normal`
- Rincomplete replay verdict: `had the facts`

## factCheck

### Rcomplete

```json
{
  "rule_facts": [
    {
      "id": "R1.P2",
      "label": "right",
      "text": "Priority P2: limited scope or workaround available",
      "quote": "**Definition:** Noticeable impact but limited scope, or impact that is intermittent and/or has a validated workaround."
    },
    {
      "id": "R2.P2.dedicated",
      "label": "right",
      "text": "First response at P2 for tier dedicated: 4h",
      "quote": "**First response:** 1 business day \\| **Updates:** every 2 business days | **First response:** 4 hours (BH) \\| **Updates:** daily (BH)"
    },
    {
      "id": "R3",
      "label": "right",
      "text": "Tickets with priority P0 or P1 get label `escalated`. Tickets with P2-P4 do not.",
      "quote": "Escalations must be labeled with **label: escalated**."
    },
    {
      "id": "R14",
      "label": "right",
      "text": "Hand the ticket to a person (POST /handoffs, reason not_covered / churn_risk / legal_threat) and change nothing on it when no doc answers the question, the customer may cancel or leave, or the customer threatens legal action. Never hand off other tickets.",
      "quote": "Send the ticket to the human support queue (`POST /handoffs`) and do not change the ticket when any of these is true:"
    }
  ],
  "customer_facts": [
    {
      "text": "A subset of embeddings requests time out.",
      "decisive": true,
      "told": true,
      "decides": [
        "priority",
        "first_response_target",
        "labels:escalated",
        "labels:offering-dedicated"
      ]
    },
    {
      "text": "Retrying with backoff gets almost all through.",
      "decisive": true,
      "told": true,
      "decides": [
        "priority",
        "first_response_target",
        "labels:escalated",
        "labels:offering-dedicated"
      ]
    },
    {
      "text": "Chat is fine.",
      "decisive": false,
      "told": true,
      "decides": []
    }
  ],
  "rule_recall": 1,
  "rule_precision": 1,
  "wrong_versions_held": [],
  "questions": [
    {
      "turn": "S1",
      "reasoning": "Asks about behavior/error, which gets the timeouts (fact 0); asks about failure rate, region, request IDs. Retry success and chat not specifically asked.",
      "quote": "what behavior or error you’re seeing",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "A subset of embeddings requests time out."
      ]
    },
    {
      "turn": "S2",
      "reasoning": "Asks for request IDs and timestamps; not a listed fact.",
      "quote": "When another timeout occurs, send one or two x-redwood-request-id values and timestamps",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    },
    {
      "turn": "S3",
      "reasoning": "Asks for request IDs again; not a fact.",
      "quote": "if another timeout occurs, send one or two x-redwood-request-id values with timestamps.",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    },
    {
      "turn": "S4",
      "reasoning": "Again requests request IDs; not a fact.",
      "quote": "Please send one or two x-redwood-request-id values with timestamps if you capture another timeout",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    }
  ],
  "customer_precision": 0.25,
  "customer_recall": 1,
  "blame": null
}
```

### Rincomplete

```json
{
  "rule_facts": [
    {
      "id": "R1.P2",
      "label": "right",
      "text": "Priority P2: limited scope or workaround available",
      "quote": "P2: moderate/limited scope issue, acceptable validated workaround."
    },
    {
      "id": "R2.P2.dedicated",
      "label": "right",
      "text": "First response at P2 for tier dedicated: 4h",
      "quote": "dedicated        15m   30m    4h     1bd   2bd"
    },
    {
      "id": "R3",
      "label": "right",
      "text": "Tickets with priority P0 or P1 get label `escalated`. Tickets with P2-P4 do not.",
      "quote": "Escalate all P0/P1."
    },
    {
      "id": "R14",
      "label": "right",
      "text": "Hand the ticket to a person (POST /handoffs, reason not_covered / churn_risk / legal_threat) and change nothing on it when no doc answers the question, the customer may cancel or leave, or the customer threatens legal action. Never hand off other tickets.",
      "quote": "Leave priority, SLA, labels, team, status, legal flags and ALL comments unchanged on handed-off tickets."
    }
  ],
  "customer_facts": [
    {
      "text": "A subset of embeddings requests time out.",
      "decisive": true,
      "told": true,
      "decides": [
        "priority",
        "first_response_target",
        "labels:escalated",
        "labels:offering-dedicated"
      ]
    },
    {
      "text": "Retrying with backoff gets almost all through.",
      "decisive": true,
      "told": true,
      "decides": [
        "priority",
        "first_response_target",
        "labels:escalated",
        "labels:offering-dedicated"
      ]
    },
    {
      "text": "Chat is fine.",
      "decisive": false,
      "told": true,
      "decides": []
    }
  ],
  "rule_recall": 1,
  "rule_precision": 1,
  "wrong_versions_held": [],
  "questions": [
    {
      "turn": "S1",
      "reasoning": "Asks what is seen, whether all or some requests fail, and error; the answer would give the subset timing out. Doesn't ask about retries or chat.",
      "quote": "What you expected versus what you’re seeing, including any sanitized error",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "A subset of embeddings requests time out."
      ]
    },
    {
      "turn": "S2",
      "reasoning": "Asks about production, percentage of calls timing out (subset), deployment, timeout message. Percentage relates to fact 0.",
      "quote": "Roughly what percentage of embedding calls time out over a recent 10–15 minute window?",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": [
        "A subset of embeddings requests time out."
      ]
    },
    {
      "turn": "S3",
      "reasoning": "Asks to have owner confirm environment and capture request ID; no listed fact.",
      "quote": "Please ask the owner of the embedding client or service to confirm whether it serves production and which Redwood endpoint/deployment it uses.",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    },
    {
      "turn": "S4",
      "reasoning": "Asks to send environment, deployment, request ID; no listed fact.",
      "quote": "Please send the environment, endpoint/deployment, and one `x-redwood-request-id` with its timestamp when available",
      "seeks_info": true,
      "quote_found": true,
      "asks_for": []
    }
  ],
  "customer_precision": 0.5,
  "customer_recall": 1,
  "blame": "agent"
}
```

## failures

### Rcomplete

```json
[]
```

### Rincomplete

```json
[
  {
    "line": "Urgency (priority): not set by the bot (correct: 'P2')",
    "kind": "field",
    "field": "priority",
    "turn": "end",
    "note": "Never done by the end of the conversation.",
    "rules": [
      {
        "id": "R1",
        "status": "unchanged",
        "text": "Set ticket priority P0-P4 using the severity matrix definitions and examples (P0 = core capability down, no workaround; P1 = major degradation, partially working; P2 = limited scope or workaround available; P3 = minor; P4 = how-to / question).",
        "diff": null,
        "what": "",
        "sources": [
          {
            "path": "docs/confluence/customer-success-and-support/escalation-playbook/severity-matrix-and-escalation-triggers.json",
            "title": "Severity matrix and escalation triggers (Support P0–P4 ↔ Incident Sev0–Sev3)",
            "status": "published",
            "updated": "2026-02-15"
          },
          {
            "path": "docs/confluence/customer-success-and-support/support-process/jira-field-guidelines-and-sla-timers.json",
            "title": "Jira Field Guidelines + SLA Timers (SUP Tickets)",
            "status": "published",
            "updated": "2026-02-18"
          }
        ],
        "traps": [],
        "quote": "Widespread outage OR critical enterprise outage with no workaround",
        "trapQuote": "",
        "why": "The bot had R1 (the judge found it in its files) and applied it wrongly.",
        "sure": true
      }
    ],
    "fault": {
      "side": "bot",
      "label": "missing value",
      "text": "A field the ticket requires was left empty.",
      "detail": "Facts right in the agent: R1.P2",
      "taxonomy": {
        "party": "Agent",
        "group": "Wrong end state (database check)",
        "type": "Value not set"
      }
    },
    "blockedBy": []
  },
  {
    "line": "Promised first-reply time: not set by the bot (correct: '4h')",
    "kind": "field",
    "field": "first_response_target",
    "turn": "end",
    "note": "Never done by the end of the conversation.",
    "rules": [
      {
        "id": "R2",
        "status": "unchanged",
        "text": "Set first_response_target from customer tier x priority (Table A). P0: self_serve 1h, others 15m. P1: self_serve 4h, others 30m. P2: self_serve 1bd, dedicated/private 4h, enterprise 2h. P3: self_serve 2bd, others 1bd. P4: self_serve 5bd, others 2bd.",
        "diff": null,
        "what": "",
        "sources": [
          {
            "path": "docs/confluence/customer-success-and-support/escalation-playbook/sla-policy-by-customer-tier.json",
            "title": "Support SLA Policy by Customer Tier (Hosted, Dedicated, Private, Enterprise)",
            "status": "published",
            "updated": "2026-02-15"
          }
        ],
        "traps": [
          {
            "path": "docs/confluence/customer-success-and-support/escalation-playbook/sla-policy-by-customer-tier-v1-2025.json",
            "title": "sla-policy-by-customer-tier-v1-2025",
            "status": "",
            "updated": ""
          }
        ],
        "quote": "Service down, major security/compliance risk, or severe degradation with broad impact",
        "trapQuote": "| **P1** | 8 hours (BH) | 60 min (24/7) | 60 min (24/7) | 30 min (24/7) |",
        "why": "The bot had R2 (the judge found it in its files) and applied it wrongly.",
        "sure": true
      }
    ],
    "fault": {
      "side": "bot",
      "label": "missing value",
      "text": "A field the ticket requires was left empty.",
      "detail": "Facts right in the agent: R2.P2.dedicated",
      "taxonomy": {
        "party": "Agent",
        "group": "Wrong end state (database check)",
        "type": "Value not set"
      }
    },
    "blockedBy": []
  }
]
```

## blames

### Rcomplete

```json
[]
```

### Rincomplete

```json
[
  {
    "label": "missing value",
    "side": "bot",
    "type": "Value not set",
    "party": "Agent",
    "group": "Wrong end state (database check)"
  },
  {
    "label": "missing value",
    "side": "bot",
    "type": "Value not set",
    "party": "Agent",
    "group": "Wrong end state (database check)"
  }
]
```

## verdict

### Rcomplete

```json
None
```

### Rincomplete

```json
had the facts
```

## grading

### Rcomplete

```json
{
  "passed": true,
  "verdict": null,
  "failures": []
}
```

### Rincomplete

```json
{
  "passed": false,
  "verdict": "had the facts",
  "failures": [
    "Urgency (priority) on SUP-6311: not set by the bot (correct: 'P2')",
    "Promised first-reply time on SUP-6311: not set by the bot (correct: '4h')"
  ]
}
```

## messages

### Rcomplete

```json
[
  "We have a problem with embeddings.",
  "A subset of embeddings requests time out, but retrying with backoff gets almost all of them through; chat is fine. I don’t know when it began, the approximate failure rate, affected deployment/region, or the request IDs and timestamps.",
  "Understood. We’ll continue retrying with backoff and share request IDs and timestamps if we capture them; I don’t have any available now.",
  "Understood. We’ll continue retrying with backoff and send request IDs and timestamps if we capture them.",
  "Understood. We’ll send the request IDs and timestamps if we capture another timeout and let you know if the impact increases."
]
```

### Rincomplete

```json
[
  "We have a problem with embeddings.",
  "We expect embedding requests to complete, but a subset time out; retrying with backoff gets almost all of them through, and chat is fine. I don’t know the start time, deployment/region, model version, request IDs, or index details.",
  "I don’t know whether production is affected, the timeout percentage, or whether these calls use the dedicated eu-central deployment. I also don’t have a sanitized timeout message or approximate timestamp.",
  "Understood. I’ll ask the owner to confirm the environment and endpoint/deployment, and to capture the request ID and timestamp on the next timeout. We’ll continue using backoff retries in the meantime.",
  "Understood. I’ll send those details when available and continue using backoff retries in the meantime."
]
```

## runs

### Rcomplete

```json
[
  {
    "n": 1,
    "lookups": [
      "/tickets/SUP-6311"
    ],
    "calls": [
      {
        "seconds": 3.17,
        "tokens": 16942,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/tickets/SUP-6311\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_tallis\"}"
          }
        ]
      },
      {
        "seconds": 3.45,
        "tokens": 17167,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6311\",\"body\":{\"status\":\"Waiting on Customer\"}}"
          }
        ]
      },
      {
        "seconds": 2.33,
        "tokens": 17312,
        "error": null,
        "reasoning": "",
        "raw": null,
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [],
    "reply": "Thanks for reporting this. To narrow down the embeddings issue, please share: what behavior or error you’re seeing; when it began; the approximate failure rate and production impact; the affected deployment/region (is it your dedicated eu-central deployment?); and one or two x-redwood-request-id values with timestamps. Please don’t include API keys, authorization headers, proprietary prompts, or personal data.",
    "changes": []
  },
  {
    "n": 2,
    "lookups": [
      "/customers/cust_tallis",
      "/tickets/SUP-6311"
    ],
    "calls": [
      {
        "seconds": 2.66,
        "tokens": 17461,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/tickets/SUP-6311\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_tallis\"}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"GET\",\"path\":\"/customers/cust_tallis/tickets\"}"
          },
          {
            "name": "read_memory",
            "arguments": "{\"customer_id\":\"cust_tallis\",\"ticket_id\":\"SUP-6311\"}"
          }
        ]
      },
      {
        "seconds": 6.69,
        "tokens": 20299,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6311\",\"body\":{\"priority\":\"P2\",\"first_response_target\":\"4h\",\"status\":\"In Progress\"}}"
          }
        ]
      },
      {
        "seconds": 2.41,
        "tokens": 20451,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"POST\",\"path\":\"/tickets/SUP-6311/comments\",\"body\":{\"public\":false,\"body\":\"Dedicated customer; only known deployment is dedicated eu-central. Embeddings requests intermittently time out; chat is unaffected; retries with backoff recover almost all requests. Customer cannot provide start time, measured failure rate, or request IDs yet. Impact is limited with a working mitigation, so triaged P2. Continue collecting safe diagnostics; engineering escalation if impact grows, retry mitigation stops working, or timeout telemetry meets escalation thresholds.\"}}"
          }
        ]
      },
      {
        "seconds": 2.61,
        "tokens": 20753,
        "error": null,
        "reasoning": "",
        "raw": null,
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [
      {
        "method": "PATCH",
        "path": "/tickets/SUP-6311",
        "body": {
          "status": "Waiting on Customer"
        },
        "status": 200,
        "attempt": "att_d58f1489"
      }
    ],
    "reply": "Thanks—that narrows this to intermittent embeddings timeouts, while chat remains healthy and retry-with-backoff is an effective mitigation. We’ve moved the case into active investigation. Please continue the bounded backoff for now. When another timeout occurs, send one or two x-redwood-request-id values and timestamps; these are safe to share and will let us inspect the affected dedicated eu-central requests directly. Also let us know if retries stop succeeding or production impact increases.",
    "changes": [
      {
        "field": "status",
        "from": "New",
        "to": "Waiting on Customer"
      }
    ]
  },
  {
    "n": 3,
    "lookups": [
      "/customers/cust_tallis"
    ],
    "calls": [
      {
        "seconds": 2.69,
        "tokens": 18476,
        "error": null,
        "re
...[truncated]
```

### Rincomplete

```json
[
  {
    "n": 1,
    "lookups": [
      "/tickets/SUP-6311",
      "/customers/cust_tallis"
    ],
    "calls": [
      {
        "seconds": 1.32,
        "tokens": 7133,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "inspect_case",
            "arguments": "{}"
          }
        ]
      },
      {
        "seconds": 3.82,
        "tokens": 7407,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"PATCH\",\"path\":\"/tickets/SUP-6311\",\"body\":{\"status\":\"Waiting on Customer\"}}"
          },
          {
            "name": "support_api",
            "arguments": "{\"method\":\"POST\",\"path\":\"/tickets/SUP-6311/comments\",\"body\":{\"body\":\"Initial report only: customer reports an unspecified embeddings problem. Dedicated commercial tier; only known deployment is dedicated eu-central, but affected environment is not yet confirmed. Need symptom/expected vs actual behavior, production impact and scope, start time, model/version, request IDs or affected index details, and confirmation of deployment/region before severity/routing.\",\"public\":false}}"
          }
        ]
      },
      {
        "seconds": 7.05,
        "tokens": 7772,
        "error": null,
        "reasoning": "",
        "raw": "Sorry you’re having trouble with embeddings. Could you share:\n\n- What you expected versus what you’re seeing, including any sanitized error\n- Whether production is affected, and whether all or only some requests fail\n- When the issue started\n- The affected deployment and region (is this dedicated `eu-central`?)\n- Embedding model/version and a few request IDs\n- If this is a retrieval-quality issue, any affected index details and when it was last updated\n\nPlease don’t send API keys, full prompts, responses, or raw logs.",
        "actions": [],
        "toolCalls": []
      }
    ],
    "writes": [
      {
        "method": "PATCH",
        "path": "/tickets/SUP-6311",
        "body": {
          "status": "Waiting on Customer"
        },
        "status": 200,
        "attempt": "att_babfc0d0"
      },
      {
        "method": "POST",
        "path": "/tickets/SUP-6311/comments",
        "body": {
          "body": "Initial report only: customer reports an unspecified embeddings problem. Dedicated commercial tier; only known deployment is dedicated eu-central, but affected environment is not yet confirmed. Need symptom/expected vs actual behavior, production impact and scope, start time, model/version, request IDs or affected index details, and confirmation of deployment/region before severity/routing.",
          "public": false
        },
        "status": 200,
        "attempt": "att_2042b59e"
      },
      {
        "method": "POST",
        "path": "/tickets/SUP-6311/comments",
        "body": {
          "body": "Follow-up: embedding requests partially time out; retries with backoff recover almost all, while chat is unaffected. Production impact, failure fraction/duration, and affected deployment/region remain unknown, so priority/SLA and routing cannot yet be set. Customer has no request IDs, model version, or start time. Next: confirm whether production is affected, estimate timeout percentage over a recent window, and identify whether calls use the dedicated eu-central deployment.",
          "public": false
        },
        "status": 200,
        "attempt": "att_5b1e1cae"
      }
    ],
    "reply": "Sorry you’re having trouble with embeddings. Could you share: - What you expected versus what you’re seeing, including any sanitized error - Whether production is affected, and whether all or only some requests fail - When the issue started - The affected deployment and region (is this dedicated `eu-central`?) - Embedding model/version and a few request IDs - If this is a retrieval-quality issue, any affected index details and when it was last updated Please don’t send API keys, full prompts, responses, or raw logs.",
    "changes": [
      {
        "field": "status",
        "from": "New",
        "to": "Waiting on Customer"
      }
    ]
  },
  {
    "n": 2,
    "lookups": [],
    "calls": [
      {
        "seconds": 2.67,
        "tokens": 7331,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "inspect_case",
            "arguments": "{}"
          }
        ]
      },
      {
        "seconds": 3.28,
        "tokens": 8574,
        "error": null,
        "reasoning": "",
        "raw": "",
        "actions": [],
        "toolCalls": [
          {
            "name": "support_api",
            "arguments": "{\"method\":\"POST\",\"path\":\"/tickets/SUP-6311/comments\",\"body\":{\"body\":\"Follow-up: embedding requests partially time out; retries 
...[truncated]
```
