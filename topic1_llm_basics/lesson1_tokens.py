"""Topic 1, Lesson 1: Tokens.

Estimate the token count and cost of a piece of text.
"""
import tiktoken

# Create the tokenizer once. o200k_base is used by OpenAI's GPT-4o family.
enc = tiktoken.get_encoding("o200k_base")


def estimate_cost(text, price_per_million):
    ids = enc.encode(text)
    token_count = len(ids)
    cost = (token_count / 1_000_000) * price_per_million
    return {"token_count": token_count, "cost_in_dollars": cost}


if __name__ == "__main__":
    result = estimate_cost("Tokens are the basic unit an LLM reads.", 2)
    print(f"Token count: {result['token_count']}, "
          f"Cost in dollars: {result['cost_in_dollars']:.6f}")
