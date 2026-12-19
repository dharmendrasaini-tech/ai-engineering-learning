"""Topic 1, Lesson 1: Tokens.

Estimate the token count and cost of a piece of text.
"""
import tiktoken

# Create the tokenizer once, outside the function, so it is not rebuilt on every call.
# o200k_base is the encoding used by OpenAI's GPT-4o family.
enc = tiktoken.get_encoding("o200k_base")


def estimate_cost(text, price_per_million):
    # Convert the text into a list of token IDs (numbers).
    ids = enc.encode(text)

    # The number of IDs is the number of tokens.
    token_count = len(ids)

    # Providers quote prices per 1 million tokens, so scale the count down first.
    cost = (token_count / 1_000_000) * price_per_million

    # Return values (not a sentence) so other code can use the numbers.
    return {"token_count": token_count, "cost_in_dollars": cost}


# Runs only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    result = estimate_cost("Tokens are the basic unit an LLM reads.", 2)

    # Format the numbers only when printing.
    print(f"Token count: {result['token_count']}, "
          f"Cost in dollars: {result['cost_in_dollars']:.6f}")
