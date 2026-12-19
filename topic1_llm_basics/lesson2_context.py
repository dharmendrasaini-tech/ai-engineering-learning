"""Topic 1, Lesson 2: Context window.

Count the tokens in a conversation and trim old messages so it fits the context window.
"""
import tiktoken

# Create the tokenizer once. o200k_base is used by OpenAI's GPT-4o family.
enc = tiktoken.get_encoding("o200k_base")

# Small numbers so you can see the effect. Real models have much larger windows.
CONTEXT_WINDOW = 400   # maximum tokens per request (input + output)
MAX_OUTPUT = 200       # tokens reserved for the model's answer


def count_message_tokens(messages):
    # Add up the tokens of every message's text.
    # Note: real APIs add a few extra formatting tokens per message, so this is a close estimate.
    total = 0

    for message in messages:
        total += len(enc.encode(message["content"]))

    return total


def trim_history(messages, max_input_token):
    # 1. Keep the first message (the system prompt). It is never removed.
    system_message = messages[0]

    # 2. Everything after it is the conversation history (slicing makes a copy).
    history = messages[1:]

    # 3. While the joined list is over the token limit, AND there is still history to remove:
    #    - count_message_tokens(...) turns the list into a NUMBER we can compare with the limit
    #    - the condition is checked again before every loop, so it recounts after each removal
    #    - "and history" stops the loop if only the system prompt is left (avoids an error)
    while count_message_tokens([system_message] + history) > max_input_token and history:
        # 4. Remove the oldest message. pop(0) changes history itself, so the loop makes progress.
        history.pop(0)

    # 5. Return one flat list: [system] + remaining history (use +, not a comma).
    return [system_message] + history


# Runs only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    messages = [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain what a token is."},
        {"role": "assistant", "content": "A token is a small piece of text..."},
        {"role": "user", "content": "Now explain the context window."},
    ]

    # Does the conversation fit, leaving room for the answer?
    input_tokens = count_message_tokens(messages)
    available = CONTEXT_WINDOW - MAX_OUTPUT
    print("Input tokens: ", input_tokens)
    print("Available for input: ", available)
    print("Fits:", input_tokens <= available)

    # Trim to a small limit and compare before and after.
    print("Before:", count_message_tokens(messages), "tokens,", len(messages), "messages")
    trimmed = trim_history(messages, 40)
    print("After:", count_message_tokens(trimmed), "tokens,", len(trimmed), "messages")

    # Checks: all should print True
    print(trimmed[0]["role"] == "system")                 # system prompt kept
    print(count_message_tokens(trimmed) <= 40)            # fits the limit
    print(trimmed[-1] == messages[-1])                    # newest message kept
    print(trim_history(messages, 10_000) == messages)     # big limit: nothing removed
