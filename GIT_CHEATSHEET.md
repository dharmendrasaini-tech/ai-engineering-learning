# Git cheat sheet

## Daily workflow
| Command | What it does |
|---|---|
| `git status` | Shows changed, new and staged files. Run it often. |
| `git add <file>` | Stages one file (marks it for the next commit) |
| `git add .` | Stages all changes in the current folder |
| `git commit -m "message"` | Saves the staged changes as one snapshot |
| `git push` | Sends your commits to GitHub |
| `git pull` | Downloads new commits from GitHub |

## Checking history and changes
| Command | What it does |
|---|---|
| `git log --oneline` | Short list of past commits |
| `git diff` | Shows changes not yet staged |
| `git diff --staged` | Shows changes staged for the next commit |

## Fixing mistakes
| Command | What it does |
|---|---|
| `git restore <file>` | Discards unsaved changes in a file (cannot be undone) |
| `git restore --staged <file>` | Unstages a file, keeps your changes |
| `git commit --amend -m "new message"` | Changes the last commit message (only before you push) |

## Branches
| Command | What it does |
|---|---|
| `git switch -c <name>` | Creates a new branch and moves to it |
| `git switch main` | Moves back to the main branch |
| `git branch` | Lists branches |

## Good commit messages
Start with a verb, say what changed, keep it short.
- Good: `Add token cost estimator for lesson 1`
- Bad: `update`, `final code`, `changes`

## Two rules
1. Keep `venv/`, `__pycache__/` and `.env` in `.gitignore`. Never commit API keys.
2. Run `git status` before every commit, so you know exactly what you are saving.
