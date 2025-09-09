import os
import pandas as pd
from openai import OpenAI
from dotenv import load_dotenv
import time

# Load API key from .env file
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Prompt
PROMPT_TEMPLATE = """
You are an evaluator. Given a customer support ticket and an AI-generated reply,
evaluate the reply on two axes: Content and Format.

Ticket:
{ticket}

Reply:
{reply}

Return your evaluation in EXACTLY this format (one line only, no extra text):
<content_score>|<content_explanation>|<format_score>|<format_explanation>

Rules:
- content_score and format_score must be integers 1–5
- explanations must be short (1–2 sentences)
"""

def evaluate_reply(ticket: str, reply: str, max_retries: int = 3) -> dict:
    """Send ticket+reply to OpenAI LLM and return evaluation dict."""
    for attempt in range(max_retries):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a helpful evaluator."},
                    {"role": "user", "content": PROMPT_TEMPLATE.format(ticket=ticket, reply=reply)}
                ],
                temperature=0.0,
            )

            result_text = response.choices[0].message.content.strip()
            parts = [p.strip() for p in result_text.split("|")]

            if len(parts) == 4:
                return {
                    "content_score": int(parts[0]),
                    "content_explanation": parts[1],
                    "format_score": int(parts[2]),
                    "format_explanation": parts[3],
                }
            else:
                raise ValueError(f"Unexpected format: {result_text}")

        except Exception as e:
            print(f"[Attempt {attempt+1}] Error: {e}")
            time.sleep(2)

    # fallback if everything fails
    return {
        "content_score": 1,
        "content_explanation": "Evaluation failed.",
        "format_score": 1,
        "format_explanation": "Evaluation failed."
    }

def main():
    # Read input CSV
    try:
        df = pd.read_csv("tickets.csv")
    except FileNotFoundError:
        print("Error: tickets.csv not found in current directory.")
        return
    
    # Ensure required columns exist
    if not {"ticket", "reply"}.issubset(df.columns):
        print("Error: tickets.csv must contain 'ticket' and 'reply' columns.")
        return

    # Process each row
    results = []
    for idx, row in df.iterrows():
        ticket, reply = row["ticket"], row["reply"]
        evaluation = evaluate_reply(ticket, reply)
        results.append(evaluation)

    # Merge results into DataFrame
    results_df = pd.DataFrame(results)
    df_out = pd.concat([df, results_df], axis=1)

    # Save output CSV
    df_out.to_csv("tickets_evaluated.csv", index=False)
    print("Evaluation complete. Results saved to tickets_evaluated.csv")

if __name__ == "__main__":
    main()