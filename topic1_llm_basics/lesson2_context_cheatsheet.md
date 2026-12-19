# Topic 1, Lesson 2: Context window (notes)

## Key terms
| Term | Meaning |
|---|---|
| **Context window** | The maximum number of tokens a model can handle in one request: input **and** output together. |
| **System prompt** | Fixed instructions sent at the start of every request. |
| **Max output tokens** | A separate, smaller limit on the length of the answer. |
| **Stateless** | The API remembers nothing between requests. Each request is processed on its own. |

**Rule:** `input tokens + output tokens ≤ context window`
Example: 128,000 window, 125,000 input + 8,000 output = 133,000 → too big. Most providers return an error; some reduce the output limit. Check the provider's docs.

## How a chatbot "remembers"
1. The model remembers nothing between requests.
2. The **application** resends the whole conversation with every new message.
3. The request grows every turn, so cost per turn grows too.
4. When it gets too long, the **application** must trim it.

"Memory" in a chatbot is built by the developer, not by the model.

## Why bigger is not automatically better
- **Cost:** every input token is paid for, in every request.
- **Speed:** more input takes longer to process.
- **Quality:** "lost in the middle" (Liu et al., 2023): models use the start and end of a long input better than the middle.
- This is why **RAG** (Topic 6) exists: store company documents in a searchable index, send only the relevant parts.

Sizes (checked 18 Dec 2026, approximate): leading models offer about 200,000 to 1,000,000+ tokens. Always check the provider's official page.

## Ways to handle long conversations
| Method | How | Trade-off |
|---|---|---|
| Truncation | Remove oldest messages until it fits | Simple; old facts lost |
| Sliding window | Keep only the last N messages | Predictable; short memory |
| Summarisation | Replace old messages with an LLM summary | Keeps key facts; extra call |
| RAG | Store everything, send only what is relevant | Scales; more complex |

The system prompt is always kept.

## Interview answers
- **"The chatbot forgot my name from 50 messages ago. Why?"** LLM APIs are stateless, so the application resends the history each time. When the history became too long, the application trimmed the oldest messages to fit the context window, so the name was no longer sent.
  - Follow-up "How would you fix it?" → Keep important facts in the system prompt or a summary that is never trimmed.
- **"Model supports 1M tokens. Why build RAG?"** Cost (every token paid for each request), speed, and quality (lost in the middle). RAG sends only the relevant parts.

## Common mistakes
- Thinking the model remembers earlier requests
- Forgetting that the answer also uses the context window
- Removing the system prompt when trimming
- Filling the whole window "because it is available"

## Python lessons from the coding task
| Idea | Example |
|---|---|
| `[a, b]` vs `a + b` | comma = list inside a list (2 items); plus = one flat list |
| Wrap a single item before joining | `[system_message] + history` |
| `pop(0)` vs slicing | `pop(0)` changes the list; `history[1:]` makes a copy |
| `while` re-checks its condition every loop | put the calculation in the condition, not before the loop |
| Something in the loop must change the condition | otherwise it is an infinite loop |
| Compare numbers with numbers | `count_message_tokens(list) > limit`, not `list > limit` |
| `len()` counts items, not tokens | `len(messages)` = number of messages |

## Expected level
- **Entry (0–2 yrs):** define context window, explain statelessness, count tokens and trim history.
- **Mid (2–5 yrs):** choose between truncation, summarisation and RAG; measure the effect on cost and quality.

## Learning nuggets
| # | Principle | Apply it |
|---|---|---|
| 1 | AI chats resend the full history every turn. | Start a new chat for a new topic. |
| 2 | Very long chats get trimmed or lose detail. | Restate key facts when a long chat drifts. |
| 3 | Models read the start and end of input best. | Put the most important instruction first or last. |
| 4 | The answer shares the context window. | Leave room: don't paste the maximum. |
| 5 | More context is not always better. | Paste only the relevant parts of a document. |

Code: [lesson2_context.py](lesson2_context.py)
