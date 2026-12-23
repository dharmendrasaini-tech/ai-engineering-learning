"""Part A, Lesson 2: Context window and conversation history.

AgentHub AI, feature 2: count the tokens in a ticket conversation and remove
old messages, so the conversation fits a token limit before it is sent to a model.
"""
import tiktoken

# Load the tokenizer once and reuse it in every call.
tokenizer = tiktoken.get_encoding("o200k_base")


def count_message_tokens(messages: list[dict]) -> int:
    # Start at 0 and add the tokens of each message.
    total = 0

    for message in messages:
        # Count only the "content" text, not the "role".
        # Real APIs add a few formatting tokens per message, so this is a close estimate.
        total += len(tokenizer.encode(message["content"]))

    # Return after the loop, so every message is included.
    return total


def trim_history(messages: list[dict], max_input_tokens: int) -> list[dict]:
    # A list with only the system prompt. [:1] gives a list; [0] would give a dictionary.
    system_prompt = messages[:1]

    # A new list with all other messages. Removing from it does not change `messages`.
    history = messages[1:]

    # Repeat while the conversation is too long AND there is something left to remove.
    # The tokens are counted again before every round.
    # len(history) > 1 makes sure the newest message always stays.
    while count_message_tokens(system_prompt + history) > max_input_tokens and len(history) > 1:
        # Remove the oldest message.
        history.pop(0)

    # Join both lists into one flat list.
    return system_prompt + history


# Runs only when this file is executed directly, not when it is imported.
if __name__ == "__main__":
    # A made-up ticket conversation: 6 messages, 54 tokens.
    messages = [
        {"role": "system", "content": "You are AgentHub's support assistant. Answer briefly."},
        {"role": "user", "content": "My biometric device is not connecting."},
        {"role": "assistant", "content": "Please restart the device and check the USB cable."},
        {"role": "user", "content": "I restarted it twice. The same error is showing."},
        {"role": "assistant", "content": "Please share the device serial number."},
        {"role": "user", "content": "The serial number is BD4471."},
    ]

    # Print: limit, messages left, tokens left.
    # Expected: 1000 6 54 | 50 5 47 | 30 3 26 | 5 2 19 (the last one stays over the limit).
    for limit in [1000, 50, 30, 5]:
        result = trim_history(messages, limit)
        print(limit, len(result), count_message_tokens(result))

    # The original conversation is not changed: expected 6.
    print("Original:", len(messages))
