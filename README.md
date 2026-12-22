# AI Engineering Learning

My notes and Python practice while learning AI application engineering.
The practice code adds AI features to AgentHub, my FastAPI + PostgreSQL project for managing banking agents and their support tickets.

## Lessons
| Lesson | Topic | Files |
|---|---|---|
| 1 | Tokens: counting, limits and cost | [Notes](part_a_ticket_assistant/lesson01_tokens/notes.md) · [Code](part_a_ticket_assistant/lesson01_tokens/token_tools.py) |

## Run the code
```bash
pip install -r requirements.txt
python part_a_ticket_assistant/lesson01_tokens/token_tools.py
```

The first run needs internet, because `tiktoken` downloads its tokenizer file.
