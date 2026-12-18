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

## Add-on: Byte Pair Encoding (BPE)
**Definition (interview version):** Byte Pair Encoding (BPE) is a tokenization algorithm that starts from single bytes and repeatedly merges the most frequent adjacent pair into a new token, until the vocabulary reaches its target size. The learned merges are then applied to any new text. Most modern tokenizers, including `tiktoken`, use it.

**When it is used:** the merges are learned once (tokenizer training, before model training) and then applied every time text is encoded or decoded (model training and every request).

**Training steps (done once, by the model provider):**
1. Split training text into single bytes (256 base tokens)
2. Count every adjacent pair
3. Merge the most frequent pair into one new token; record the merge
4. Repeat until the vocabulary reaches its target size (e.g. `o200k_base` ≈ 200,000 tokens)

**Encoding (every time you tokenize):** apply the recorded merges, in order, to the new text.

**Worked example** (text: `low lower lowest`):
| Step | Most frequent pair | New token |
|---|---|---|
| 1 | `l` + `o` (3 times) | `lo` |
| 2 | `lo` + `w` (3 times) | `low` |
| 3 | `low` + `e` (2 times) | `lowe` |

**Why BPE:**
| Approach | Problem |
|---|---|
| Character-level | Very long sequences, slow and costly |
| Word-level | Huge vocabulary; unknown words cannot be handled |
| **BPE (sub-word)** | Common words = 1 token, rare words = several pieces; byte-level BPE can encode any text, so there is no "unknown" token |

**This explains Lesson 1:** English is frequent in training data, so English words got merged into single tokens. Hindi appeared less, so it has fewer merges and splits into more tokens.

**Alternatives:** WordPiece (BERT), Unigram / SentencePiece (T5 and others).
**Origin:** a compression algorithm (Gage, 1994); applied to language models by Sennrich et al. (2016); byte-level BPE popularised by GPT-2.

## Add-on: Special tokens
- Tokenizers have **special tokens** that are not normal text, e.g. end-of-text, and markers for chat roles (system, user, assistant).
- Chat APIs wrap every message in these markers, so a real request uses a few more tokens than the text alone.
- The model generates an end token when it decides the answer is complete.

## Add-on: Failures caused by tokenization
| Failure | Cause | Fix |
|---|---|---|
| Wrong letter counts ("How many r's in strawberry?") | The model sees tokens, not letters | Use code for character-level tasks |
| Weak exact arithmetic on long numbers | Numbers split into uneven token chunks | Use a calculator or code tool (Topic 7) |
| Odd handling of rare names or misspellings | Rare text splits into many small pieces | Use standard spelling; give context |
| Answer cut off mid-sentence | Output reached `max_tokens` | Raise the limit or ask for a shorter answer |

## Add-on: Full cost formula
`cost = (input_tokens ÷ 1,000,000 × input_price) + (output_tokens ÷ 1,000,000 × output_price)`
- Input and output are priced separately; output is usually more expensive.
- Output tokens are known only after the call, so budget with an expected answer length.

## Interview follow-ups
- "Why is a model bad at counting letters?" → It reads tokens, not characters.
- "How would you reduce token cost?" → Shorter prompts, limit `max_tokens`, send only relevant context, cheaper model for simple tasks.
- "Why does your token count differ from the API's bill?" → Special/formatting tokens, or a different tokenizer.

## Later (not needed now)
- Token IDs → embeddings (Topic 5)
- Tokens per second and time to first token as speed metrics (Topic 9)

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
| 6 | BPE merges frequent text into single tokens. | Prefer common, standard wording over unusual phrasing in prompts. |

Code: [lesson1_tokens.py](lesson1_tokens.py)
