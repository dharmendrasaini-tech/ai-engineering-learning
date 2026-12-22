"""Part A, Lesson 1: Tokens.

AgentHub AI, feature 1: before a support ticket is sent to a model, find its
token count, check that it fits the limit, and estimate the request cost.
"""
import tiktoken

# Load the tokenizer once, when the file is loaded, because it never changes.
# Each function call then reuses it. Counts are exact only for models that use o200k_base.
tokenizer = tiktoken.get_encoding("o200k_base")

# Providers quote prices per 1 million tokens. Underscores only make the number easier to read.
ONE_MILLION = 1_000_000


def estimate_request_cost(
    input_tokens: int,
    output_tokens: int,
    input_price_per_million: float,
    output_price_per_million: float,
) -> float:
    # Price of one input token, multiplied by the number of input tokens.
    input_cost = (input_price_per_million / ONE_MILLION) * input_tokens

    # Output has its own price, so it is calculated separately.
    output_cost = (output_price_per_million / ONE_MILLION) * output_tokens

    # The cost of a request is always input plus output.
    total_cost = input_cost + output_cost

    # Return a number (not a sentence) so other code can use it.
    return total_cost


def check_ticket_text(ticket: str, max_tokens: int) -> dict:
    # Convert the ticket text into a list of token IDs (numbers).
    ids = tokenizer.encode(ticket)

    # One ID is one token, so the length of the list is the token count.
    ids_count = len(ids)

    # True when the limit is greater than or equal to the count.
    # >= means a ticket exactly at the limit still fits.
    within_limit = max_tokens >= ids_count

    # Return both values, so the caller can show the count and act on the result.
    return {"token_count": ids_count, "within_limit": within_limit}


# Runs only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    # 6,000 input and 300 output tokens at $2 and $10 per million: expected 0.015.
    request_cost = estimate_request_cost(
        input_tokens=6000,
        output_tokens=300,
        input_price_per_million=2,
        output_price_per_million=10,
    )

    # A short, made-up ticket with a limit of 50 tokens: expected 8 tokens, True.
    ticket_text = check_ticket_text(
        ticket="Agent's biometric device is not connecting.", max_tokens=50
    )

    print(request_cost)
    print(ticket_text)
