# Topic 1, Lesson 1: Tokens (cheat sheet)

## Key terms
| Term | Meaning |
|---|---|
| **Token** | A small piece of text that a language model reads and writes. It can be a word, part of a word, punctuation or a space. |
| **LLM** | Large Language Model. A program trained on large amounts of text to predict the next token (e.g. GPT, Claude, Gemini, Llama). |
| **Tokenizer** | The program that splits text into tokens and turns each token into a number. |
| **Token ID** | The number that represents one token. The model only sees token IDs, never letters. |

## Example splits (exact split depends on the tokenizer)
| Text | Tokens |
|---|---|
| `Hello world` | `Hello` · ` world` |
| `unbelievable` | `un` · `believ` · `able` |
| `Hello!` | `Hello` · `!` |

## Why tokens matter
1. **Cost:** providers charge per token (price per 1 million input tokens and per 1 million output tokens). Output usually costs more.
2. **Limits:** a model can handle only a fixed number of tokens at once (context window).
3. **Speed:** the model writes one token at a time, so longer answers take longer.

## How it works
1. Text in: `I love Python`
2. Tokenizer splits it: `I` · ` love` · ` Python`
3. Tokens become IDs (numbers)
4. Model predicts the next token ID
5. ID is turned back into text and added to the answer
6. Steps 4–5 repeat until the answer is complete

## Rules of thumb (estimates, English)
- 1 token ≈ 4 characters ≈ ¾ of a word
- **tokens ≈ words ÷ 0.75** → 300 words ≈ 400 tokens
- Tokens are always more than words for English text
- Hindi and other non-English text: more tokens for the same meaning (about double in my own test), because the tokenizer's vocabulary is built mostly from English text
- Numbers, code and rare words also use more tokens

## Python
```python
import tiktoken
enc = tiktoken.get_encoding("o200k_base")   # GPT-4o family
ids = enc.encode("some text")               # text -> token IDs
len(ids)                                    # token count
enc.decode(ids)                             # token IDs -> text
```
`tiktoken` counts are exact only for OpenAI models. Other providers (Anthropic, Google) have their own token-counting APIs.

## In production
- Count tokens before sending, to stay within limits
- Log input and output tokens per request to track cost
- Set `max_tokens` to control answer length, cost and speed

## Common mistakes
- Assuming 1 word = 1 token
- Using `len(text)` (characters) to estimate cost
- Using one provider's tokenizer for another provider's model

## Interview: "Why can't we count words to estimate LLM cost?"
- Providers bill in tokens, not words
- Tokens per word changes with content (language, numbers, code, rare words)
- Each provider has its own tokenizer, so counts differ between models
- Input and output have different prices, and output length is unknown before the call
- Example: the same sentence in Hindi can use about twice as many tokens as in English

## Expected level
- **Entry (0–2 yrs):** define a token, explain its effect on cost and limits, count tokens in Python
- **Mid (2–5 yrs):** estimate monthly cost from traffic, reduce prompt tokens, handle several providers' tokenizers

## Learning nuggets
| # | Principle | Apply it |
|---|---|---|
| 1 | Chat history is resent as tokens every turn. | Start a new chat when a long one degrades; paste a short summary. |
| 2 | Hindi uses about 2× the tokens of English. | Write prompts in English. |
| 3 | Output is generated one token at a time. | Specify answer length, e.g. "Answer in 5 bullet points." |
| 4 | Tokens ≈ words ÷ 0.75. | Estimate document size before pasting it into an AI tool. |
| 5 | Rare words split into many tokens. | State unusual names and terms clearly in the prompt. |

Code: [lesson1_tokens.py](lesson1_tokens.py)
