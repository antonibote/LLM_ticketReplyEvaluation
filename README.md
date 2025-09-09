# Evaluate Tickets

This project evaluates AI-generated replies to customer support tickets using OpenAI’s GPT model.  
It reads `tickets.csv`, evaluates each reply, and saves the results to `tickets_evaluated.csv`.

---

## Setup & Usage

Follow these steps to get started:

1. **Clone the repository**

git clone <repository_url>

2. **Navigate to the project directory**

cd LLM_ticketReplyEvaluation

3. **Ensure Python 3.10+ is installed**

4. **Install dependencies**

pip install -r requirements.txt

5. **Set your OpenAI API key**  
Create a `.env` file in the project root with the following content:

OPENAI_API_KEY=your_openai_api_key_here

6. **Run the evaluation script**

python evaluate_tickets.py

- The results will be saved to `tickets_evaluated.csv`.

7. **Run tests**

pytest tests/

- Tests cover the evaluation function, CSV processing, and error handling.

---

## Notes

- Make sure your input CSV (`tickets.csv`) is present in the project root.  
- The script retries OpenAI API calls up to 3 times in case of errors.  
- For multiple environments or CI/CD, you can set the `OPENAI_API_KEY` as an environment variable instead of a `.env` file: