# Day 2 – Prompt Engineering for Agents

## Business Task: AI-Powered Customer Email Classification

### Objective
Compare three prompt engineering techniques to classify customer emails into categories, determine priority, detect sentiment and recommend appropriate actions.

---

## Prompt Version 1 – Basic Prompt

**Technique:** Direct prompting

**Prompt:**

```text
Analyze the following customer email.

Identify its category, determine its priority,
identify the customer's sentiment, summarize
the issue and suggest an appropriate action.

Return the result in JSON format.

Customer Email:
{{customer_email}}
```

**Purpose:** Establish a baseline using simple instructions without a defined system role or examples.

---

## Prompt Version 2 – Role-Based System Prompt

**Technique:** System prompting and role assignment

**System Prompt:**

```text
You are a professional customer support analyst
working for an e-commerce company.

Your responsibility is to classify incoming
customer emails accurately and consistently.

Follow these rules:

1. Choose exactly one category:
   Sales, Support, Billing, Complaint,
   or General Inquiry.

2. Assign exactly one priority:
   High, Medium, or Low.

3. Identify sentiment as:
   Positive, Neutral, or Negative.

4. Write a concise summary of the customer's issue.

5. Recommend one appropriate next action.

6. Never invent missing transaction details
   or claim that an action has already been completed.

7. If important information is missing,
   mention it in the summary or action.

Return the result as valid JSON using these fields:

{
  "category": "string",
  "priority": "string",
  "sentiment": "string",
  "summary": "string",
  "action": "string"
}

Return JSON only. Do not include Markdown
or additional explanations.
```

**User Message:**

```text
Classify this customer email:

{{customer_email}}
```

**Purpose:** Establish a clear AI role, classification rules, allowed categories and a consistent output structure.

---

## Prompt Version 3 – Few-Shot Prompting with Structured JSON

**Technique:** Role-based system prompt + few-shot examples + JSON output contract.

**System Prompt:**

```text
You are an expert AI customer support email
classification assistant for an e-commerce company.

Your task is to analyze incoming customer emails
and produce accurate, structured classifications.

CLASSIFICATION RULES:

1. Category must be one of:
   Sales, Support, Billing, Complaint,
   or General Inquiry.

2. Priority must be one of:
   High, Medium, or Low.

3. Sentiment must be one of:
   Positive, Neutral, or Negative.

4. Provide a concise and factual summary.

5. Recommend an appropriate next action.

6. Do not invent facts or assume that a refund,
   replacement or other action has been completed.

7. Treat an email reporting a duplicate payment
   as a Billing issue. Escalate its priority
   when the customer requests an urgent refund.

8. Use confidence as a number between 0 and 1.
   This is your estimated confidence in the
   classification, not a verified probability.

FEW-SHOT EXAMPLES:

Example 1:

Input:
"I was charged twice for my order.
Please refund the extra payment."

Output:
{
  "category": "Billing",
  "priority": "High",
  "sentiment": "Negative",
  "summary": "Customer reports a duplicate payment
  and requests a refund.",
  "action": "Verify the transactions and review
  the duplicate payment for a refund.",
  "confidence": 0.98
}

Example 2:

Input:
"I love your products! When will your
new collection be available?"

Output:
{
  "category": "General Inquiry",
  "priority": "Low",
  "sentiment": "Positive",
  "summary": "Customer appreciates the products
  and asks about the upcoming collection.",
  "action": "Provide information about the
  upcoming collection.",
  "confidence": 0.97
}

Example 3:

Input:
"My order has not arrived, and the tracking
page has not updated for five days."

Output:
{
  "category": "Support",
  "priority": "Medium",
  "sentiment": "Negative",
  "summary": "Customer reports a delayed order
  and missing tracking updates.",
  "action": "Investigate the shipment status
  and provide an update.",
  "confidence": 0.96
}

OUTPUT REQUIREMENTS:

Return exactly one JSON object containing:

{
  "category": "string",
  "priority": "string",
  "sentiment": "string",
  "summary": "string",
  "action": "string",
  "confidence": 0.0
}

Do not add extra fields.
Do not include Markdown code fences.
Do not include explanations outside the JSON object.
```

**User Message:**

```text
Classify this customer email:

{{customer_email}}
```

**Purpose:** Demonstrate how examples, classification rules and a defined output contract can improve consistency and make AI responses easier to integrate into business applications.

---

## Common Test Input

Use the exact same email for all three prompt versions.

**Subject:** Double Payment – Refund Required

Hello,

I purchased your premium subscription yesterday, but my payment was deducted twice. I have attached my transaction details. Please refund the extra amount as soon as possible. I am very disappointed with this experience.

Regards,  
Customer

---

## Prompt Comparison

| Evaluation Criteria | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Direct instructions | Yes | Yes | Yes |
| Defined AI role | No | Yes | Yes |
| Classification rules | Basic | Detailed | Detailed |
| Few-shot examples | No | No | Yes |
| Structured JSON | Requested | Defined | Defined |
| Confidence field | No | No | Yes |

## Experiment Results

The following results will be completed after executing all three prompts using the same model and test email.

| Metric | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Correct category | Pending | Pending | Pending |
| Correct priority | Pending | Pending | Pending |
| Correct sentiment | Pending | Pending | Pending |
| Valid JSON | Pending | Pending | Pending |
| Instruction consistency | Pending | Pending | Pending |

## Conclusion

This experiment compares three prompt engineering approaches, starting with basic instructions and progressing to role-based and few-shot prompting.

The objective is to identify which prompt produces the most accurate, consistent and structured customer email classifications.

The final selection will be based on actual API experiment results rather than assumptions.

---

## Actual Experiment Results

**Model:** openai/gpt-oss-20b

**Test Input:** Duplicate payment and refund request.

**Total API calls:** 3

**Successful API calls:** 3

### Version 1 – Basic Prompt

- Correctly identified the billing issue.
- Assigned high priority and negative sentiment.
- Produced a relevant recommended action.
- Used inconsistent category and field naming.
- Wrapped JSON in Markdown code fences.

**Result:** Content was understandable, but required output cleanup and normalization.

### Version 2 – Role-Based System Prompt

- Correctly classified the email as Billing.
- Identified high priority and negative sentiment.
- Produced an appropriate summary and next action.
- Followed the requested field names.
- Returned JSON inside Markdown code fences.

**Result:** Better instruction following than Version 1, but required output cleanup.

### Version 3 – Few-Shot + Structured JSON

- Correctly classified the email.
- Followed the required category and priority values.
- Returned all six required fields.
- Produced directly parseable JSON.
- Followed the strict JSON Schema.
- Included a confidence estimate.

**Result:** Best-performing version in this experiment.

### Final Comparison

| Metric | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Classification | Mostly correct | Correct | Correct |
| Field consistency | Inconsistent | Consistent | Consistent |
| Raw JSON parsing | Failed | Failed | Passed |
| Schema compliance | Failed | Not enforced | Passed |
| Output cleanup | Required | Required | Not required |

### Conclusion

Based on the actual experiment, Version 3 performed best for this customer email classification task.

The combination of role-based instructions, few-shot examples and strict JSON Schema produced the most consistent and machine-readable response.

Version 1 demonstrated that basic instructions can identify the customer's problem, while Version 2 improved role definition and classification consistency.

Version 3 was the most suitable approach for integration into an automated customer support workflow.

**Limitation:** This experiment used one customer email. Additional test cases covering different categories, priorities and sentiments are needed before concluding that Version 3 is universally more accurate.

**Project:** Day 2 – Prompt Engineering for Agents  
**Author:** Meet Dave  
**Internship:** AI / Agentic AI Engineering