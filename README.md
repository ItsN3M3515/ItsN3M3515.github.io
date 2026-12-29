# Pablo Tamayo, portfolio site

[![check](https://github.com/ItsN3M3515/ItsN3M3515.github.io/actions/workflows/check.yml/badge.svg)](https://github.com/ItsN3M3515/ItsN3M3515.github.io/actions/workflows/check.yml)

[Open the site](https://itsn3m3515.github.io/) · [Wiki](https://github.com/ItsN3M3515/ItsN3M3515.github.io/wiki) · [Changes](CHANGELOG.md)

This is the source of my portfolio. It shows my home lab as short animated scenes: how servers fall asleep, how a small board wakes them, how the nightly backup runs, and what went wrong on the way.

Plain HTML, CSS and one JavaScript file of about 200 lines. No framework, no build step, no tracking.

## Made with AI agents

**This site was made with the help of AI agents.** Claude (Claude Code) wrote most of its code, drawings and text. I chose what to show, asked for changes, and approved the pages.

The home lab behind it works the same way, with Claude and Codex. [The AI agents page](https://itsn3m3515.github.io/ai-agents.html) shows how: shared notes in Obsidian, private Git on Forgejo, commits that name the agent, and steps that wait for my approval. The [wiki](https://github.com/ItsN3M3515/ItsN3M3515.github.io/wiki/Working-with-AI-agents) has the details.

## Run it

You need Python 3.12 or newer. Nothing to install.

```sh
python3 tools/preview.py      # http://127.0.0.1:8780/
python3 test/check_site.py    # text length, links, footer, file versions
```

After changing a file in `assets/`, run `python3 tools/stamp.py`. It puts the new file version in every page, so a browser never pairs a new page with an old stylesheet.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | Home page and project list |
| `sleep-wake.html` | Case study: the whole system in six steps |
| `falling-asleep.html`, `waking-up.html`, `midnight-backup.html` | One scene per action |
| `incidents.html`, `results.html` | Faults with their fixes, and measured results |
| `ai-agents.html` | How AI agents work in the home lab |
| `dashboard.html` | Walkthrough of the home lab dashboard |
| `minecraft.html` | Walkthrough of the Minecraft server platform |
| `assets/scene.js` | The player, shared by all scenes |
| `assets/site.css`, `assets/scene.css` | The look of the site, and the layout of a scene |
| `assets/stage.css`, `assets/closeups.css`, `assets/animations.css` | The machines, the drawings beside the text, and how they move |
| `assets/scene-<page>.css` | What happens in each step of one page |
| `test/`, `tools/` | Checks, local preview, file versions |

## License

The code is under the [MIT license](LICENSE). My name, contact details and the written case studies are not: please write your own.
