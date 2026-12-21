# Topic 1, Lesson 3: Temperature (notes)

## The basic idea
- A model writes **one token at a time**. For each next token it has several options, each with a **chance**.
- It picks **randomly, following the chances** (this is called **sampling**).
- **Temperature** is a setting that controls how strongly the model prefers the top option.

## Effect
| Temperature | Effect | Result |
|---|---|---|
| Low (e.g. 0.2) | Top option becomes almost certain | Same answer almost every time |
| Normal (1.0) | Chances stay as they are | Some variety |
| High (e.g. 2.0) | Chances become more equal | More variety, more mistakes |

Example, next word after "The sky is":
| Option | Low (0.2) | Normal (1.0) | High (2.0) |
|---|---|---|---|
| blue | 99% | 66% | 47% |
| clear | 1% | 24% | 29% |
| falling | 0% | 9% | 17% |
| green | 0% | 1% | 6% |

**One line:** low temperature = consistent and predictable; high temperature = creative and risky.
**Temperature 0** = always pick the top option.
**Important:** low temperature means **consistent**, not **correct**. A model can repeat the same wrong answer.

## Which temperature to use (common practice, not fixed rules)
| Task | Temperature | Reason |
|---|---|---|
| Extract data, facts, code | Low | Same correct format every time |
| Normal chat, summaries | Medium | Natural but reliable |
| Brainstorming, creative writing | Higher | Different ideas each time |

## Facts to remember
1. Temperature 0 does **not** guarantee identical answers; large systems compute slightly differently each time. Never promise identical output.
2. Allowed ranges differ by provider (e.g. 0–1 or 0–2).
3. Some newer reasoning models restrict or ignore temperature (checked Dec 2026). Check the model's docs.

## In real code
It is one setting in the API call, e.g. `temperature=0.2` (Topic 2).

## Interview answers
- **"Same prompt at temperature 0 twice: identical?"** No. Large systems do calculations in slightly different ways each time, so small differences can appear. So we never promise identical output.
- **"Support chatbot gives different answers to the same question. What do you check?"**
  1. Temperature: if high, lower it; support needs consistency.
  2. Prompt: are the instructions clear? Vague instructions allow different answers.
  3. Input: does the model get the same information each time (history, documents)?
  4. Test: send the same question several times and compare, before and after the change.

## Later (not needed now)
Logits, softmax, top-p (nucleus sampling), top-k. Top-p comes back in Topic 2.

## Expected level
- **Entry:** define temperature, explain low vs high, choose a value for a task.
- **Mid:** tune sampling settings using evaluation results; handle models that restrict them.

## Learning nuggets
| # | Principle | Apply it |
|---|---|---|
| 1 | Low temperature = predictable output. | Use low settings for facts, data and code. |
| 2 | High temperature = varied output. | Use higher settings only for ideas and creative work. |
| 3 | Same prompt can give different answers. | Regenerate an important answer and compare before trusting it. |
| 4 | Consistent is not the same as correct. | Verify important facts even at low temperature. |
| 5 | Settings differ per model. | Check a model's docs before setting temperature. |

## Demo code (no need to memorise)
```python
import random

options = ["blue", "clear", "falling", "green"]

# Chances from the table above
low_temp_chances = [99, 1, 0, 0]       # temperature 0.2
high_temp_chances = [47, 29, 17, 6]    # temperature 2.0

# Pick the next word 10 times, following the chances
low_picks = random.choices(options, weights=low_temp_chances, k=10)
high_picks = random.choices(options, weights=high_temp_chances, k=10)

print("Low temperature: ", low_picks)    # almost always "blue"
print("High temperature:", high_picks)   # a mix, changes every run
```
