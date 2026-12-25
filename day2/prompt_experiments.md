# Day 2 – Prompt Engineering for Agents

**Project:** AI-Powered Customer Email Classification  
**Author:** Meet Dave  
**Internship:** AI / Agentic AI Engineering

---

## 1. Objective

Compare three prompt engineering techniques to classify customer emails into categories, determine priority, detect sentiment, summarize customer issues and recommend appropriate actions.

The experiment evaluates how different prompting strategies affect the accuracy, consistency and structure of AI-generated responses.

## 2. Business Task

**AI-Powered Customer Email Classification**

The system analyzes incoming customer emails and identifies:

- Category: Sales, Support, Billing, Complaint or General Inquiry.
- Priority: High, Medium or Low.
- Sentiment: Positive, Neutral or Negative.
- Summary: A concise description of the customer's issue.
- Recommended Action: An appropriate next step.
- Confidence: An estimated confidence score for the classification (Version 3).

---

## 3. Prompt Engineering Techniques

### Prompt Version 1 – Basic Prompt

**Technique:** Direct Prompting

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

**Purpose:**

Establish a baseline using simple instructions without a defined system role, detailed classification rules or examples.

### Prompt Version 2 – Role-Based System Prompt

**Technique:** System Prompting and Role Assignment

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

**Purpose:**

Establish a clear AI role, classification rules, allowed categories and a consistent output structure.

### Prompt Version 3 – Few-Shot Prompting with Structured JSON

**Technique:** Role-Based Prompting + Few-Shot Examples + Structured JSON Output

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

**Purpose:**

Demonstrate how examples, classification rules and a defined output contract can improve consistency and make AI responses easier to integrate into business applications.

---

## 4. Common Test Input

The exact same customer email was used for all three prompt versions to maintain a consistent comparison.

**Subject:** Double Payment – Refund Required

```text
Hello,

I purchased your premium subscription yesterday,
but my payment was deducted twice.

I have attached my transaction details.
Please refund the extra amount as soon as possible.
I am very disappointed with this experience.

Regards,
Customer
```

---

## 5. Prompt Comparison

| Evaluation Criteria | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Direct instructions | Yes | Yes | Yes |
| Defined AI role | No | Yes | Yes |
| Classification rules | Basic | Detailed | Detailed |
| Few-shot examples | No | No | Yes |
| Structured JSON | Requested | Defined | Strict schema |
| Confidence field | No | No | Yes |

---

## 6. Experiment Configuration

| Parameter | Configuration |
|---|---|
| Model | openai/gpt-oss-20b |
| API Provider | Groq |
| Total API calls | 3 |
| Successful API calls | 3 |
| Test emails | 1 |
| Prompt versions | 3 |
| Output format | JSON |
| Evaluation | Automated Python evaluation |

---

## 7. Actual Experiment Results

### Version 1 – Basic Prompt

**Observations:**

- Semantically identified the billing and refund issue.
- Assigned High priority and Negative sentiment.
- Generated a relevant summary and recommended actions.
- Used inconsistent field names such as `Category` and `RecommendedAction`.
- Returned a category value that did not match the allowed category list.
- Wrapped the JSON response in Markdown code fences.

**Evaluation:**

- Raw JSON validity: Failed.
- Recoverable JSON: Passed.
- Schema compliance: Failed.
- Classification validation: Failed.
- Completeness: Failed.

**Score: 10/100**

**Result:** The response contained useful information but required output normalization and did not satisfy the standardized output contract.

### Version 2 – Role-Based System Prompt

**Observations:**

- Correctly classified the email as Billing.
- Identified High priority and Negative sentiment.
- Generated a relevant summary.
- Recommended escalation to the billing department.
- Followed the required field names.
- Returned JSON inside Markdown code fences.

**Evaluation:**

- Raw JSON validity: Failed.
- Recoverable JSON: Passed.
- Schema compliance: Passed.
- Classification validation: Passed.
- Completeness: Passed.

**Score: 90/100**

**Result:** Role assignment and detailed instructions improved consistency and classification. However, Markdown code fences required additional output cleanup.

### Version 3 – Few-Shot + Structured JSON

**Observations:**

- Correctly classified the email as Billing.
- Identified High priority and Negative sentiment.
- Followed the required output structure.
- Returned all six required fields.
- Produced directly parseable JSON.
- Passed strict JSON Schema validation.
- Included a confidence estimate of 0.97.

**Evaluation:**

- Raw JSON validity: Passed.
- Recoverable JSON: Passed.
- Schema compliance: Passed.
- Classification validation: Passed.
- Completeness: Passed.

**Score: 100/100**

**Result:** Few-shot examples, detailed classification rules and structured JSON output produced the best result in this experiment.

---

## 8. Automated Evaluation Method

A custom Python evaluation system was implemented to compare the three prompt versions.

The evaluation used five criteria:

| Evaluation Criteria | Weight |
|---|---:|
| Raw JSON validity | 10 |
| Recoverable JSON | 10 |
| Classification correctness | 30 |
| Schema compliance | 30 |
| Output completeness | 20 |
| **Total** | **100** |

The Python program automatically:

1. Sends the same customer email to all three prompt versions.
2. Collects the model responses.
3. Extracts and parses JSON responses.
4. Validates the required output fields.
5. Checks category, priority and sentiment values.
6. Evaluates output completeness.
7. Calculates a score for each prompt version.
8. Saves the experiment results in a JSON file.

**Generated result file:**

`day2/results/day2_results.json`

---

## 9. Final Comparison

| Metric | Version 1 | Version 2 | Version 3 |
|---|---|---|---|
| Classification validation | Failed | Passed | Passed |
| Field consistency | Failed | Passed | Passed |
| Raw JSON parsing | Failed | Failed | Passed |
| Recoverable JSON | Passed | Passed | Passed |
| Schema validation | Failed | Passed | Passed |
| Output cleanup | Required | Required | Not required |
| Final score | 10/100 | 90/100 | 100/100 |

### Final Score Comparison

- Version 1 – Basic: 10/100
- Version 2 – System: 90/100
- Version 3 – Few-Shot: 100/100

*These scores represent the project's custom evaluation framework, not general model accuracy.*

---

## 10. Conclusion

This experiment compared three prompt engineering approaches, starting with basic instructions and progressing to role-based and few-shot prompting.

The results showed that basic prompting could generate useful information, but it did not consistently follow the required output structure.

Role-based prompting improved classification consistency and schema compliance.

Few-shot prompting combined with structured JSON output performed best in this particular experiment. It produced a machine-readable response that passed all the implemented evaluation checks.

Based on the actual experiment, **Version 3 was the best-performing prompt**, achieving 100/100 under the project's custom evaluation framework.

This demonstrates the importance of combining clear instructions, examples and structured output requirements when developing AI-powered business applications.

### Limitations

- The experiment used only one customer email.
- The results do not establish general accuracy across all customer email categories.
- The confidence score is a model-generated estimate, not a statistically calibrated probability.
- The evaluation checks output structure and classification labels but does not fully measure the semantic quality of every recommendation.

### Future Improvements

1. Test at least 10–20 customer emails across all five categories.
2. Include different priority levels and sentiment types.
3. Evaluate the quality of recommended actions.
4. Measure classification accuracy using manually verified labels.
5. Test prompt consistency across multiple runs.
6. Improve error handling and output validation.

---

**Project:** Day 2 – Prompt Engineering for Agents  
**Author:** Meet Dave  
**Internship:** AI / Agentic AI Engineering

**Final Outcome:** Version 3 achieved the highest score in the experiment and was selected as the preferred prompt for the next development stage.