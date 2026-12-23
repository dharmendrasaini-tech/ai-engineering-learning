# Part A, Lesson 1: Tokens (notes)

## Key terms
| Term | Meaning |
|---|---|
| **Token** | A small piece of text that a model reads and writes: a word, part of a word, punctuation or a space. |
| **LLM** | Large Language Model. A program trained on a very large amount of text to predict the next token. |
| **Tokenizer** | The program that splits text into tokens. |
| **Token ID** | The number given to each token. The model receives only these numbers. |
| **BPE** | Byte Pair Encoding. Starts with single bytes and repeatedly joins the most frequent pair. |
| **Reasoning tokens** | Hidden tokens some models use to "think" before answering. Billed as output. |

## How it works
1. The tokenizer splits the text into tokens and turns each one into an ID.
2. The model predicts the next token and adds it to the text.
3. This repeats until an "end" token or the output limit.

BPE runs before the model is trained. Frequent text becomes single tokens; rare text stays in pieces. The tokenizer was built from mostly English text, so Hindi usually needs more tokens.

## Example
Counted with `o200k_base`:

| Text | Words | Tokens |
|---|---|---|
| `Agent's biometric device is not connecting.` | 6 | 8 |
| `TXN20261222004518` | 1 | 7 |
| `{"ticket_id": 1045, "status": "open"}` | 4 | 14 |

**Rules of thumb (English):** 1 token ≈ 4 characters; tokens ≈ words ÷ 0.75.

**Cost** = (input tokens ÷ 1,000,000 × input price) + (output tokens ÷ 1,000,000 × output price)

Easier by hand: find the price of 1,000 tokens first. At $2 and $10 per million, 6,000 input and 300 output tokens cost 6 × $0.002 + 0.3 × $0.01 = **$0.015**.

## In production
- Count tokens before sending; reject, shorten or split text that is too long.
- Set a maximum output length.
- Track cost with the usage numbers the API returns.

| Counting method | Good for | Weakness |
|---|---|---|
| Characters ÷ 4 | Rough estimate | Inaccurate for Hindi, IDs and code |
| Local tokenizer (`tiktoken`) | Fast, free checks on plain text | Only certain models; misses chat formatting, images, tools |
| Provider's counting API | Accurate input count | Network call; cannot know output length |
| Usage numbers in the response | Actual usage | Known only after paying |

## Interview answers
**"Why count tokens before sending?"** To estimate cost, and because a request over the model's token limit can fail. Long output also makes answers slow.

**"Our AI bill is twice the estimate. What would you check?"** Bill = number of requests × cost of one request. Find which number is wrong, then fix that cause.

| What is higher than planned | Possible cause | Possible fix |
|---|---|---|
| Output tokens per request | Hidden reasoning tokens, long answers | Lower the reasoning setting, set an output limit |
| Input tokens per request | Extra context, chat formatting, more Hindi text | Send only what is needed |
| Number of requests | Retries, duplicate calls, more tickets | Limit retries, save results |
| None of these | Price: a more expensive model in use | Check the model setting |

**"How would you reduce token cost?"** Send only needed text, limit output, use a cheaper model for simple tasks. Compare answer quality before and after.

## Test questions and model answers

**1. What is a token, and why should AgentHub count tokens before sending a ticket to a model?**
> A token is a small piece of text that a model reads and writes, such as a word or part of a word. AgentHub should count tokens first because providers charge per token, and because a request over the model's limit can fail. Counting first lets the application estimate the cost and shorten or reject text that is too long.

**2. A policy document has 1,500 English words and the summary is 400 tokens. What is the cost at $2 input and $10 output per 1 million tokens?**
> Tokens: 1,500 ÷ 0.75 = 2,000. Input: 2 × $0.002 = $0.004. Output: 0.4 × $0.01 = $0.004. Total: **$0.008**.

**3. The same problem is reported in English and in Hindi. Which ticket probably uses more tokens, and why?**
> The Hindi ticket. BPE joins text that appears often into single tokens, and the tokenizer was built from mostly English text. Hindi words were joined less often, so they usually split into more pieces.

**4. "Our ticket assistant's bill is twice what we estimated. What would you check?"**
> The bill is the number of requests multiplied by the cost of one request, so I would first find which part is wrong. I would compare the API's usage data with the estimate, separately for input and output tokens. Then I would compare the number of API calls with the number of tickets. Once I know the cause, I would fix that cause.

**Case A: output tokens are three times higher, but the visible summaries are short.**
> The most likely cause is hidden reasoning tokens, which are billed as output. I would confirm it in the usage data, then use a lower reasoning setting or a model that does not reason for simple summaries.

**Case B: tokens per request match the estimate, but the bill is double.**
> The number of requests is probably higher than planned, because of retries, duplicate calls or more tickets. I would compare the API calls in the logs with the number of tickets. If the calls are also normal, I would check whether a more expensive model is in use.

## Common mistakes
- Using the word count as the token count
- Decimal slips: 400 tokens at $10 per million is $0.004, not $0.04
- Reversing the limit check: the ticket fits when `max_tokens >= token_count`
- Suggesting fixes before finding the cause
- Using one tokenizer for every provider

## Later
- Context window (Lesson 2), model choice and cost (Lesson 5), retries (Lesson 10)

## Expected level
- **Entry (0–2 yrs):** define a token, count tokens in Python, calculate the cost of one request.
- **Mid (2–5 yrs):** estimate monthly cost from traffic, reduce tokens without losing quality, track usage per user or feature.

## Learning nuggets
| # | Principle | Apply it |
|---|---|---|
| 1 | Output usually costs more than input. | Ask for a fixed length, such as "5 bullet points". |
| 2 | Tokens ≈ words ÷ 0.75. | Estimate a document's size before pasting it. |
| 3 | Hindi often uses more tokens. | Use English for long prompts when cost matters. |
| 4 | Models do not see letters. | Use code for counting and spelling checks. |
| 5 | Unneeded text still costs tokens. | Paste only the section you need. |

Code: [token_tools.py](token_tools.py)
