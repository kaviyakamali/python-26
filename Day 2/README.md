# Support-Ticket Classifier: Prompt Test

Goal: classify support tickets into a category and route them to a team, then compare zero-shot vs few-shot prompting and test JSON reliability.

**Settings kept fixed for every run:** same model, temperature 0, same max tokens, same 5 tickets.

> Note: outputs below are from one run. Re-run them in your own tool and replace the outputs/scores with your actual results before submitting.

---

## Categories and routing

| Category | Routed to |
|---|---|
| Billing | Billing Team |
| Technical | Tech Support |
| Account Access | Account Security |
| Feature Request | Product Team |
| Shipping | Logistics Team |

---

## Step 01: Five fictional test tickets (labelled BEFORE running the model)

| ID | Ticket text | True category | True route |
|---|---|---|---|
| T1 | "I was charged twice for my October subscription. Please refund the extra Rs.499." | Billing | Billing Team |
| T2 | "The app crashes every time I upload a PDF larger than 10MB." | Technical | Tech Support |
| T3 | "I can't open my invoices page. It says 'permission denied' even though I'm the account owner." | Account Access | Account Security |
| T4 | "It would be great if the dashboard had a dark mode option." | Feature Request | Product Team |
| T5 | "My order says delivered but nothing arrived at my address." | Shipping | Logistics Team |

T3 is the deliberately tricky one: it mentions "invoices" (sounds like Billing) but the real problem is access.

---

## Step 02: Zero-shot vs few-shot on the same five tickets

### Zero-shot prompt

```
You are a support-ticket classifier.
Classify the ticket into exactly one category:
Billing, Technical, Account Access, Feature Request, Shipping.
Then state the team it should be routed to:
Billing Team, Tech Support, Account Security, Product Team, Logistics Team.

Ticket: {{ticket_text}}

Answer in the format:
Category: <category>
Route: <team>
```

### Zero-shot outputs

| ID | Model output | Correct? |
|---|---|---|
| T1 | Category: Billing / Route: Billing Team | Yes |
| T2 | Category: Technical / Route: Tech Support | Yes |
| T3 | Category: Billing / Route: Billing Team | **No** (should be Account Access) |
| T4 | Category: Feature Request / Route: Product Team | Yes |
| T5 | Category: Shipping / Route: Logistics Team | Yes |

**Zero-shot routing score: 4 / 5**

### Few-shot prompt

```
You are a support-ticket classifier.
Classify the ticket into exactly one category and route it.
Judge by the user's underlying problem, not by keywords.

Categories -> Routes:
Billing -> Billing Team
Technical -> Tech Support
Account Access -> Account Security
Feature Request -> Product Team
Shipping -> Logistics Team

Examples:

Ticket: "My card was declined but the money left my account."
Category: Billing
Route: Billing Team

Ticket: "I get a 'forbidden' error when opening the reports tab, though I'm the admin."
Category: Account Access
Route: Account Security

Ticket: "The export button does nothing when I click it."
Category: Technical
Route: Tech Support

Ticket: "Please add a CSV import option."
Category: Feature Request
Route: Product Team

Ticket: "My parcel has been stuck at the sorting centre for a week."
Category: Shipping
Route: Logistics Team

Now classify:
Ticket: {{ticket_text}}
Category:
Route:
```

### Few-shot outputs

| ID | Model output | Correct? |
|---|---|---|
| T1 | Category: Billing / Route: Billing Team | Yes |
| T2 | Category: Technical / Route: Tech Support | Yes |
| T3 | Category: Account Access / Route: Account Security | Yes |
| T4 | Category: Feature Request / Route: Product Team | Yes |
| T5 | Category: Shipping / Route: Logistics Team | Yes |

**Few-shot routing score: 5 / 5**

**Observation:** the "permission/forbidden" example taught the model to look at the underlying problem, which fixed T3.

---

## Step 03: JSON template (few-shot prompt, rerun on all five tickets)

### JSON prompt

```
You are a support-ticket classifier.
Return ONLY a valid JSON object. No explanation, no markdown, no extra text.

Schema:
{
  "category": "Billing | Technical | Account Access | Feature Request | Shipping",
  "route": "Billing Team | Tech Support | Account Security | Product Team | Logistics Team",
  "confidence": "high | medium | low"
}

Judge by the user's underlying problem, not by keywords.

Examples:

Ticket: "My card was declined but the money left my account."
{"category": "Billing", "route": "Billing Team", "confidence": "high"}

Ticket: "I get a 'forbidden' error when opening the reports tab, though I'm the admin."
{"category": "Account Access", "route": "Account Security", "confidence": "high"}

Ticket: "The export button does nothing when I click it."
{"category": "Technical", "route": "Tech Support", "confidence": "high"}

Ticket: "Please add a CSV import option."
{"category": "Feature Request", "route": "Product Team", "confidence": "high"}

Ticket: "My parcel has been stuck at the sorting centre for a week."
{"category": "Shipping", "route": "Logistics Team", "confidence": "high"}

Now classify:
Ticket: {{ticket_text}}
```

### JSON outputs

**T1**
```json
{"category": "Billing", "route": "Billing Team", "confidence": "high"}
```

**T2**
```json
{"category": "Technical", "route": "Tech Support", "confidence": "high"}
```

**T3**
```json
{"category": "Account Access", "route": "Account Security", "confidence": "medium"}
```

**T4**
```json
{"category": "Feature Request", "route": "Product Team", "confidence": "high"}
```

**T5**
```json
{"category": "Shipping", "route": "Logistics Team", "confidence": "high"}
```

### JSON validity check

| ID | Parses as valid JSON? | Matches schema? |
|---|---|---|
| T1 | Yes | Yes |
| T2 | Yes | Yes |
| T3 | Yes | Yes |
| T4 | Yes | Yes |
| T5 | Yes | Yes |

**JSON score: 5 / 5 valid responses**

---

## Step 04: Submission summary

**Prompt 1 (zero-shot):** see Step 02, "Zero-shot prompt"
**Prompt 2 (few-shot):** see Step 02, "Few-shot prompt"

| Measure | Score |
|---|---|
| Zero-shot routing score | 4 / 5 |
| Few-shot routing score | 5 / 5 |
| JSON score (valid responses) | 5 / 5 |

**One limitation:** only five tickets were tested, and four were clear-cut, so the scores can't prove the classifier is reliable. Real tickets are often vague, multi-issue (for example "I was charged and can't log in") or written in mixed languages, and the prompt only allows one category per ticket. A larger test set with ambiguous and multi-issue tickets is needed before trusting it.
