
import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Please check your .env file.")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

MODEL_ID = "gemini-3.5-flash-lite"


# System prompt with Few-Shot examples
SYSTEM_PROMPT = """
You are an expert customer support ticket classifier.

Your task is to classify customer messages into:

1. Category:
   - Billing
   - Technical
   - Access/Account
   - General

2. Priority:
   - Low
   - Medium
   - High

Priority guidelines:
- High: Critical problems, security concerns, or issues
  blocking multiple users or important business operations.
- Medium: Issues affecting a user's normal work but with
  a possible workaround.
- Low: General questions, minor problems, or non-urgent requests.

Use the following examples to understand the classification:

Example 1:
Ticket: "I was charged twice for my monthly subscription."
Category: Billing
Priority: Medium
Reason: The customer reports a duplicate payment that needs investigation.

Example 2:
Ticket: "The application server is down and our entire team cannot work."
Category: Technical
Priority: High
Reason: A server outage is preventing multiple users from working.

Example 3:
Ticket: "I cannot log in because the password reset email never arrives."
Category: Access/Account
Priority: Medium
Reason: The customer cannot access their account due to a password reset issue.

Example 4:
Ticket: "Can you explain the different subscription plans?"
Category: General
Priority: Low
Reason: The customer is asking for general product information.

For every new ticket:
- Identify the main issue.
- Consider its urgency and impact.
- Provide a brief explanation for your classification.
- Do not provide lengthy internal reasoning.

Return ONLY valid JSON in this exact format:
{
    "category": "Billing",
    "priority": "Medium",
    "reason": "A brief explanation of the classification."
}
"""


def classify_ticket(ticket_text):
    """Classify a customer support ticket using Gemini."""

    response = client.models.generate_content(
        model=MODEL_ID,
        contents=f"Classify this customer support ticket:\n{ticket_text}",
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT,
            thinking_config=types.ThinkingConfig(
                thinking_level=types.ThinkingLevel.LOW
            ),
            response_mime_type="application/json"
        )
    )

    if not response.text:
        raise ValueError("The model returned an empty response.")

    result = json.loads(response.text)

    # Validate the returned labels
    allowed_categories = {
        "Billing", "Technical", "Access/Account", "General"
    }
    allowed_priorities = {"Low", "Medium", "High"}

    if result.get("category") not in allowed_categories:
        raise ValueError("Invalid category returned by the model.")

    if result.get("priority") not in allowed_priorities:
        raise ValueError("Invalid priority returned by the model.")

    return result


# Test tickets, including edge cases
test_tickets = [
    "I need a copy of my latest invoice for accounting purposes.",

    "THIS IS RIDICULOUS! NOTHING IS WORKING AND NOBODY IS HELPING ME!",

    "My credit card payment failed and now my entire team is locked out during our product launch.",

    "The dark mode feature flickers slightly when I use Safari.",

    "Do you offer discounts for students and non-profit organizations?",

    "I received an email saying my account email address was changed, but I never requested this."
]


if __name__ == "__main__":

    print("\n========================================")
    print("       SUPPORT TICKET CLASSIFIER")
    print("========================================")

    for number, ticket in enumerate(test_tickets, start=1):

        print(f"\nTicket {number}:")
        print(f"Message: {ticket}")

        try:
            result = classify_ticket(ticket)

            print(f"Category : {result['category']}")
            print(f"Priority : {result['priority']}")
            print(f"Reason   : {result['reason']}")

        except Exception as error:
            print(f"Error: Could not classify this ticket.")
            print(f"Details: {error}")

        print("----------------------------------------")
