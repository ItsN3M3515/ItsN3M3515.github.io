# Working with AI agents

Claude and Codex write most of the code and notes in my home lab, this site included. [The AI agents page](https://itsn3m3515.github.io/ai-agents.html) shows it as a scene.

| Step | How it works |
| --- | --- |
| Up to date first | One command wakes the main server, waits for file sync, fetches Git and looks for conflicting edits. If it fails, the agent stops. |
| Shared notes | Rules, task board, machine notes and session logs are Markdown files that I open in Obsidian. Agents read them at the start and update them at the end. |
| Who decides | Agents edit, test and commit. Server settings, new permissions, firmware and anything public wait for my approval. |
| Commit checks | Git hooks look for secrets, broken scripts and a missing agent name. A commit that fails is refused. |
| Signed work | Every commit names who made it. A script counts them. |
| Second look | One agent reviews the other's work. Repeated mistakes become a checklist in the rules. |

## What I do

I choose the work, set the rules, decide what may run, and check the result on my own screen. For this site I picked the look, sent back drawings that did not explain anything, and approved the pages.

## Numbers

Up to 22 December 2026, the three main repositories of the home lab had 973 commits: 751 by Claude, 141 by Codex, 80 from before commits named an agent, and 1 by me. These repositories are private.
