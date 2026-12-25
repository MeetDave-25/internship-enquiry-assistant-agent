
# =====================================================
# DAY 2: ADVANCED PROMPT ENGINEERING EXPERIMENT
# Project: Customer Email Classification
# Author: Meet Dave
# =====================================================

# 1. IMPORT LIBRARIES

import os
import json
import re

from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from groq import Groq, APIError


# 2. LOAD ENVIRONMENT VARIABLES

PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("GROQ_API_KEY")

if not API_KEY:
    raise ValueError(
        "GROQ_API_KEY is missing. Check your .env file."
    )


# 3. INITIALIZE GROQ CLIENT

client = Groq(api_key=API_KEY)

MODEL = "openai/gpt-oss-20b"


# 4. COMMON CUSTOMER EMAIL

CUSTOMER_EMAIL = """
Subject: Double Payment - Refund Required

Hello,

I purchased your premium subscription yesterday,
but my payment was deducted twice.

I have attached my transaction details.
Please refund the extra amount as soon as possible.
I am very disappointed with this experience.

Regards,
Customer
"""


# 5. PROMPT VERSION 1: BASIC PROMPT

PROMPT_V1 = """
Analyze the following customer email.

Identify:
1. Category
2. Priority
3. Sentiment
4. Summary
5. Recommended action

Return the result in JSON format.

Customer Email:
{email}
"""


# 6. PROMPT VERSION 2: SYSTEM PROMPT

SYSTEM_V2 = """
You are a professional customer support analyst
working for an e-commerce company.

Your responsibility is to classify customer emails.

Follow these rules:

1. Category must be one of:
   Sales, Support, Billing, Complaint,
   or General Inquiry.

2. Priority must be:
   High, Medium, or Low.

3. Sentiment must be:
   Positive, Neutral, or Negative.

4. Write a concise and factual summary.

5. Recommend an appropriate next action.

6. Never invent missing transaction details
   or claim an action has already been completed.

7. Return valid JSON only.

Use these fields:
category, priority, sentiment, summary, action.
"""


# 7. PROMPT VERSION 3: FEW-SHOT PROMPT

SYSTEM_V3 = """
You are an expert customer support email
classification assistant for an e-commerce company.

Your task is to classify customer emails accurately.

CLASSIFICATION RULES:

Category:
Sales, Support, Billing, Complaint,
or General Inquiry.

Priority:
High, Medium, or Low.

Sentiment:
Positive, Neutral, or Negative.

Never invent missing facts.
Never claim a refund has already been completed.
Recommend an appropriate next action.

FEW-SHOT EXAMPLES:

Example 1:

Input:
I was charged twice for my order.
Please refund the extra payment.

Output:
{
  "category": "Billing",
  "priority": "High",
  "sentiment": "Negative",
  "summary": "Customer reports a duplicate payment and requests a refund.",
  "action": "Verify the transactions and review the duplicate payment for a refund.",
  "confidence": 0.98
}

Example 2:

Input:
I love your products! When will your new collection be available?

Output:
{
  "category": "General Inquiry",
  "priority": "Low",
  "sentiment": "Positive",
  "summary": "Customer appreciates the products and asks about the upcoming collection.",
  "action": "Provide information about the upcoming collection.",
  "confidence": 0.97
}

Example 3:

Input:
My order has not arrived, and the tracking page has not updated for five days.

Output:
{
  "category": "Support",
  "priority": "Medium",
  "sentiment": "Negative",
  "summary": "Customer reports a delayed order and missing tracking updates.",
  "action": "Investigate the shipment status and provide an update.",
  "confidence": 0.96
}

Follow the examples and classification rules.

Return exactly the requested JSON structure.
Do not add Markdown or explanations.
"""


# 8. JSON SCHEMA FOR VERSION 3

OUTPUT_SCHEMA = {
    "type": "object",
    "properties": {
        "category": {
            "type": "string",
            "enum": [
                "Sales",
                "Support",
                "Billing",
                "Complaint",
                "General Inquiry"
            ]
        },
        "priority": {
            "type": "string",
            "enum": ["High", "Medium", "Low"]
        },
        "sentiment": {
            "type": "string",
            "enum": ["Positive", "Neutral", "Negative"]
        },
        "summary": {"type": "string"},
        "action": {"type": "string"},
        "confidence": {
            "type": "number",
            "minimum": 0,
            "maximum": 1
        }
    },
    "required": [
        "category",
        "priority",
        "sentiment",
        "summary",
        "action",
        "confidence"
    ],
    "additionalProperties": False
}


# 9. EXTRACT JSON FROM AI RESPONSE

def extract_json(raw_response):

    if not raw_response:
        return None, False

    # Remove Markdown code fences if present
    cleaned = re.sub(
        r"^\s*```(?:json)?\s*|\s*```\s*$",
        "",
        raw_response.strip(),
        flags=re.IGNORECASE
    )

    try:
        parsed = json.loads(cleaned)
        return parsed, True

    except json.JSONDecodeError:
        return None, False


# 10. NORMALIZE DIFFERENT FIELD NAMES

def normalize_output(data):

    if not isinstance(data, dict):
        return {}

    aliases = {
        "category": ["category", "Category"],
        "priority": ["priority", "Priority"],
        "sentiment": ["sentiment", "Sentiment"],
        "summary": ["summary", "Summary"],
        "action": [
            "action",
            "Action",
            "recommendedaction",
            "RecommendedAction"
        ]
    }

    normalized = {}

    for standard_name, possible_names in aliases.items():

        for field in possible_names:

            if field in data:
                normalized[standard_name] = data[field]
                break

    return normalized


# 11. VALIDATE OUTPUT STRUCTURE

def validate_schema(data, version):

    if not isinstance(data, dict):
        return False, ["Output is not a JSON object."]

    if version == "Version 3 - Few Shot":

        required_fields = {
            "category", "priority", "sentiment",
            "summary", "action", "confidence"
        }

    else:

        required_fields = {
            "category", "priority", "sentiment",
            "summary", "action"
        }

    errors = []

    missing = required_fields - set(data.keys())

    if missing:
        errors.append(f"Missing fields: {sorted(missing)}")

    extra = set(data.keys()) - required_fields

    if extra:
        errors.append(f"Unexpected fields: {sorted(extra)}")

    if data.get("category") not in [
        "Sales", "Support", "Billing",
        "Complaint", "General Inquiry"
    ]:
        errors.append("Invalid category.")

    if data.get("priority") not in [
        "High", "Medium", "Low"
    ]:
        errors.append("Invalid priority.")

    if data.get("sentiment") not in [
        "Positive", "Neutral", "Negative"
    ]:
        errors.append("Invalid sentiment.")

    for field in ["summary", "action"]:

        if (
            not isinstance(data.get(field), str)
            or not data[field].strip()
        ):
            errors.append(f"Invalid or empty field: {field}")

    if version == "Version 3 - Few Shot":

        confidence = data.get("confidence")

        if (
            not isinstance(confidence, (int, float))
            or isinstance(confidence, bool)
            or not 0 <= confidence <= 1
        ):
            errors.append("Invalid confidence value.")

    return len(errors) == 0, errors


# 12. EVALUATE CLASSIFICATION AND COMPLETENESS

def evaluate_output(data):

    normalized = normalize_output(data)

    allowed_values = {
        "category": [
            "Sales", "Support", "Billing",
            "Complaint", "General Inquiry"
        ],
        "priority": ["High", "Medium", "Low"],
        "sentiment": ["Positive", "Neutral", "Negative"]
    }

    classification_correct = all(
        normalized.get(field) in values
        for field, values in allowed_values.items()
    )

    completeness = all(
        isinstance(normalized.get(field), str)
        and bool(normalized[field].strip())
        for field in [
            "category", "priority", "sentiment",
            "summary", "action"
        ]
    )

    return classification_correct, completeness


# 13. RUN PROMPT EXPERIMENTS

def run_experiment(version, email):

    print(f"\nRunning {version}...")

    try:

        if version == "Version 1 - Basic":

            messages = [
                {
                    "role": "user",
                    "content": PROMPT_V1.format(email=email)
                }
            ]

            response_format = None

        elif version == "Version 2 - System":

            messages = [
                {
                    "role": "system",
                    "content": SYSTEM_V2
                },
                {
                    "role": "user",
                    "content": f"Classify this email:\n{email}"
                }
            ]

            response_format = None

        elif version == "Version 3 - Few Shot":

            messages = [
                {
                    "role": "system",
                    "content": SYSTEM_V3
                },
                {
                    "role": "user",
                    "content": f"Classify this email:\n{email}"
                }
            ]

            response_format = {
                "type": "json_schema",
                "json_schema": {
                    "name": "customer_email_classification",
                    "strict": True,
                    "schema": OUTPUT_SCHEMA
                }
            }

        else:
            raise ValueError("Unknown prompt version.")

        request_args = {
            "model": MODEL,
            "messages": messages
        }

        if response_format:
            request_args["response_format"] = response_format

        response = client.chat.completions.create(
            **request_args
        )

        answer = response.choices[0].message.content

        if not answer:
            raise ValueError("The AI returned an empty response.")

        # Check raw JSON validity
        try:
            json.loads(answer)
            raw_json_valid = True

        except json.JSONDecodeError:
            raw_json_valid = False

        # Recover JSON from Markdown if necessary
        parsed_answer, recoverable_json_valid = extract_json(answer)

        if recoverable_json_valid:

            schema_valid, schema_errors = validate_schema(
                parsed_answer, version
            )

            classification_correct, completeness = evaluate_output(
                parsed_answer
            )

        else:

            schema_valid = False
            schema_errors = ["JSON could not be parsed."]
            classification_correct = False
            completeness = False

        # Project-defined weighted evaluation score
        score = (
            (10 if raw_json_valid else 0)
            + (10 if recoverable_json_valid else 0)
            + (30 if classification_correct else 0)
            + (30 if schema_valid else 0)
            + (20 if completeness else 0)
        )

        return {
            "version": version,
            "model": MODEL,
            "raw_response": answer,
            "parsed_response": parsed_answer,
            "raw_json_valid": raw_json_valid,
            "recoverable_json_valid": recoverable_json_valid,
            "schema_valid": schema_valid,
            "schema_errors": schema_errors,
            "classification_correct": classification_correct,
            "completeness": completeness,
            "score": score,
            "error": None
        }

    except APIError as error:

        return {
            "version": version,
            "model": MODEL,
            "raw_response": None,
            "parsed_response": None,
            "raw_json_valid": False,
            "recoverable_json_valid": False,
            "schema_valid": False,
            "schema_errors": [],
            "classification_correct": False,
            "completeness": False,
            "score": 0,
            "error": str(error)
        }

    except Exception as error:

        return {
            "version": version,
            "model": MODEL,
            "raw_response": None,
            "parsed_response": None,
            "raw_json_valid": False,
            "recoverable_json_valid": False,
            "schema_valid": False,
            "schema_errors": [],
            "classification_correct": False,
            "completeness": False,
            "score": 0,
            "error": str(error)
        }


# 14. MAIN PROGRAM

def main():

    print("=" * 60)
    print("DAY 2 - PROMPT ENGINEERING EXPERIMENT")
    print("=" * 60)

    print("\nCUSTOMER EMAIL:")
    print(CUSTOMER_EMAIL)

    versions = [
        "Version 1 - Basic",
        "Version 2 - System",
        "Version 3 - Few Shot"
    ]

    results = []

    # Execute all three prompt versions
    for version in versions:

        result = run_experiment(
            version,
            CUSTOMER_EMAIL
        )

        results.append(result)

        print("\n" + "=" * 60)
        print(version)
        print("=" * 60)

        if result["error"]:

            print("ERROR:", result["error"])

        else:

            print("\nAI RESPONSE:")
            print(result["raw_response"])

            print("\nEVALUATION RESULTS")
            print("Raw JSON:", result["raw_json_valid"])
            print("Recoverable JSON:", result["recoverable_json_valid"])
            print("Schema Valid:", result["schema_valid"])
            print("Classification Correct:", result["classification_correct"])
            print("Output Complete:", result["completeness"])
            print("Evaluation Score:", result["score"], "/ 100")

            if result["schema_errors"]:
                print("Schema Issues:", result["schema_errors"])

    # FINAL COMPARISON SCORECARD

    print("\n" + "=" * 60)
    print("FINAL PROMPT COMPARISON SCORECARD")
    print("=" * 60)

    for result in results:

        print(
            f"{result['version']}: "
            f"{result['score']}/100"
        )

    successful_results = [
        result for result in results
        if result["error"] is None
    ]

    if successful_results:

        best_result = max(
            successful_results,
            key=lambda result: (
                result["score"],
                result["raw_json_valid"]
            )
        )

        print("\nBEST PROMPT:", best_result["version"])
        print("BEST SCORE:", best_result["score"], "/ 100")

    # SAVE EXPERIMENT RESULTS

    results_folder = Path(__file__).parent / "results"

    results_folder.mkdir(exist_ok=True)

    output_file = results_folder / "day2_results.json"

    with open(output_file, "w", encoding="utf-8") as file:

        json.dump(
            {
                "experiment_date": datetime.now().isoformat(),
                "model": MODEL,
                "test_email": CUSTOMER_EMAIL,
                "evaluation_method": {
                    "raw_json": 10,
                    "recoverable_json": 10,
                    "classification": 30,
                    "schema_compliance": 30,
                    "completeness": 20
                },
                "results": results
            },
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n" + "=" * 60)
    print("EXPERIMENT COMPLETED")
    print("Results saved to:", output_file)
    print("=" * 60)

    successful = sum(
        1 for result in results
        if result["error"] is None
    )

    print(f"Successful API calls: {successful}/3")


# 15. PROGRAM ENTRY POINT

if __name__ == "__main__":
    main()
