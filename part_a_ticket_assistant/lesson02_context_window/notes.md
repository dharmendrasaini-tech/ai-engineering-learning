# Part A, Lesson 2: Context window and conversation history (notes)

## Key terms
| Term | Meaning |
|---|---|
| **Context window** | The maximum number of tokens a model can handle in one request. Input and output share it. |
| **Conversation history** | The earlier messages of a chat, sent again with each new request. |
| **System prompt** | Fixed instructions sent at the start of every request. |
| **Stateless** | The model remembers nothing between requests. It knows only what is in the current request. |
| **Trimming** | Removing old messages so the request fits a token limit. |

**Rule:** input tokens + output tokens ≤ context window

## How it works
1. The application sends the system prompt and the user's first message.
2. The model replies.
3. For the next message, the application sends the system prompt and all earlier messages again.
4. Every request is longer than the last one.
5. When the history gets too long, the application must shorten it.

A chatbot's "memory" is built by the application, not by the model.

## Example
System prompt 200 tokens, each user message 100, each reply 150:

| Turn | Input tokens sent |
|---|---|
| 1 | 300 |
| 2 | 550 |
| 3 | 800 |
| 4 | 1,050 |
| 5 | 1,300 |
| **Total billed input** | **4,000** |

Some providers can store the history, but earlier tokens can still be billed as input ([OpenAI guide](https://developers.openai.com/api/docs/guides/conversation-state)).

## In production
- Space for input = context window − maximum output.
- Always keep the system prompt and the newest message.
- Save the full conversation in the database, even when only part of it is sent.

| Method | How it works | Trade-off |
|---|---|---|
| Remove oldest | Delete old messages until it fits | Simple; old facts are lost |
| Keep last N | Send only the newest N messages | Predictable; short memory |
| Summarise | Replace old messages with a summary | Keeps main facts; extra call, can miss details |
| Store key facts | Save facts in the database and add them to each request | Reliable; you must decide what to save |
| Retrieve (RAG) | Search stored text and send only relevant parts | Handles large data; more to build |

## Interview answers
**"How does a chatbot remember what I said?"** The application sends the earlier messages again with each request, because the model is stateless. Input tokens grow every turn, so cost and response time increase.

**"What happens if you exceed the context window?"** It depends on the provider: an error, or cut text. A good application checks before sending.

**"How would you handle a very long conversation?"** Keep the system prompt and recent messages, and summarise or store older facts. Only deleting old messages can lose something important.

## Test questions and model answers

**1. A ticket chat's bill is three times the estimate. Requests and output tokens are as planned, but input tokens are much higher. The estimate counted only the newest message. What is the cause, and how would you confirm it?**
> The cause is conversation history. The model is stateless, so our application sends the earlier messages again on every turn, and they are billed as input each time. To confirm it, I would take one ticket and compare the input tokens in the API's usage data for each turn. If they rise steadily, for example from 300 on turn 1 to 1,300 on turn 5, history is the cause.

**2. An agent gave the device serial number in message 2. At message 60, the assistant asks for it again. Why, and how would you fix it?**
> The model knows only what is in the current request. By message 60, our application had probably trimmed message 2 to fit the token limit. I would check the messages sent in that request to confirm. To fix it, I would save key facts like the serial number in the database and add them to every request.

**3. The context window is 10,000 tokens. The system prompt is 500, history 8,000, new message 300, and 2,000 is reserved for the answer. Does it fit?**
> 500 + 8,000 + 300 + 2,000 = 10,800, which is more than 10,000, so it does not fit. I must remove at least 800 tokens of history, and a little more as a safety margin.

**4. "Our model has a 1 million token window. Why should we still limit the history we send?"**
> Cost: all the history is billed as input on every turn. Speed: longer input takes longer to process. Quality: the model can miss important details in a very long input. So I would send recent messages in full and use a summary or stored facts for older ones.

## Common mistakes
- Thinking the model remembers earlier requests
- Forgetting that the answer also uses the context window
- Removing the system prompt while trimming
- Naming a cause that the facts of the case already rule out
- Filling the whole window because it is available
- In code: using `len(messages)` as the token count (it counts messages, not tokens)
- In code: removing items from the original list, or removing the system prompt with `messages.pop(0)`

## Later
- Model choice, cost and speed (Lesson 5), retrieval with RAG (Part B)

## Expected level
- **Entry (0–2 yrs):** define the context window, explain statelessness, count and trim history in Python.
- **Mid (2–5 yrs):** choose between trimming, summarising and retrieval, and measure the effect on cost and quality.

## Learning nuggets
| # | Principle | Apply it |
|---|---|---|
| 1 | AI chats usually process the earlier messages again each turn. | Start a new chat for a new topic. |
| 2 | Long chats can lose early details. | Restate key facts when answers drift. |
| 3 | The start and end of a long input often get used best. | Put your main instruction first or last. |
| 4 | The answer needs space too. | Don't fill the whole window with input. |
| 5 | More context is not always better. | Paste only the relevant part of a document. |

Code: [history.py](history.py)
