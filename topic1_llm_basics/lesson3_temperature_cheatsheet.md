# Topic 1, Lesson 3: Temperature (notes)

## Key terms
| Term | Meaning |
|---|---|
| **Temperature** | A setting that controls how random or predictable a model's output is. |
| **Probability** | How likely something is, from 0 (never) to 1 (certain). 0.7 = 70%. |
| **Sampling** | Choosing the next token randomly, but following the probabilities. A token with 70% probability is picked about 7 times out of 10. |
| **Greedy decoding** | Always choosing the most likely token (temperature 0). |

## How it works
1. The model writes one token at a time.
2. For each next token, it has several options, each with a chance.
3. Temperature changes how strongly the model prefers the top option.
4. One token is sampled, added to the answer, and the process repeats.

## Example
Next word after "The sky is":
| Option | Low (0.2) | Normal (1.0) | High (2.0) |
|---|---|---|---|
| blue | 99% | 66% | 47% |
| clear | 1% | 24% | 29% |
| falling | 0% | 9% | 17% |
| green | 0% | 1% | 6% |

| Temperature | Effect | Result |
|---|---|---|
| Low | Top option becomes almost certain | Same answer almost every time |
| Normal | Chances stay as they are | Some variety |
| High | Chances become more equal | More variety, more mistakes |

**Rule:** low temperature = consistent and predictable; high temperature = creative and risky.
Low temperature means **consistent**, not **correct**. A model can repeat the same wrong answer.

## Which temperature to use (common practice, not fixed rules)
| Task | Temperature | Reason |
|---|---|---|
| Extract data, facts, code | Low (0 to 0.3) | Same correct format every time |
| Normal chat, summaries | Medium (0.5 to 0.8) | Natural but reliable |
| Brainstorming, creative writing | Higher (0.8 to 1.2) | Different ideas each time |

## Important facts
1. Temperature 0 does **not** guarantee identical answers. Large systems compute slightly differently each time.
2. Allowed ranges differ by provider (e.g. 0 to 1, or 0 to 2).
3. Some newer models restrict or reject temperature (checked Dec 2026). Check the model's documentation.

## In production
- Set temperature per **feature**, not one value for the whole application.
- Use low temperature for anything that must be correct and consistent.
- When testing quality, run the same input several times.
- Log the temperature with every request, so a bad answer can be explained later.
- In code, it is one setting in the API call, e.g. `temperature=0.2` (Topic 2).

## Interview answers
- **"Same prompt at temperature 0, sent twice: identical answers?"** No. Large computer systems do calculations in slightly different ways each time, so small differences can appear. So we never promise identical output.
- **"Our support chatbot gives different answers to the same question. What would you check?"**
  1. Temperature: if high, lower it; support needs consistency.
  2. Prompt: are the instructions clear? Vague instructions allow different answers.
  3. Input: does the model get the same information each time (history, documents)?
  4. Test: send the same question several times and compare, before and after the change.

## Common mistakes
- Using high temperature for tasks that need correct facts.
- Believing temperature 0 guarantees identical answers.
- Thinking low temperature makes answers more accurate (it makes them more consistent).
- Sending temperature to a model that does not support it.

## Later (not needed now)
Logits, softmax, top-p (nucleus sampling), top-k.

## Expected level
- **Entry (0–2 yrs):** define temperature, explain low vs high, choose a value for a task.
- **Mid (2–5 yrs):** tune sampling settings using evaluation results; handle models that restrict them.

## Learning nuggets
| # | Principle | Apply it |
|---|---|---|
| 1 | Low temperature = predictable output. | Use low settings for facts, data and code. |
| 2 | High temperature = varied output. | Use higher settings only for ideas and creative work. |
| 3 | Same prompt can give different answers. | Regenerate an important answer and compare before trusting it. |
| 4 | Consistent is not the same as correct. | Verify important facts even at low temperature. |
| 5 | Settings differ per model. | Check a model's docs before setting temperature. |

Code: [lesson3_temperature.py](lesson3_temperature.py)
