# Brand: Teardown canvas

Shareef Padar's one brand for every visual: carousels, posts, newsletter covers, banner, thumbnails, video.

| File | What it is |
|---|---|
| `BRAND.md` | **The rules.** Read this first. Section 11 is the prompt to paste into any AI tool. |
| `tokens.json` / `tokens.css` | Every colour, font, size and format as values. |
| `kit.py` | Code for every component and format (Python + headless Chrome). |
| `guide/guide.pdf` | The visual brand guide, 9 pages. |
| `examples/png/` | One real example per format. |
| `assets/` | Avatar (`face.jpg`), portrait (`portrait.jpg`) and the captured store screens used in the examples (`screens/`, see `notes.md`). |
| `references/` | Finished, approved pieces as worked examples (start with carousel 1). |
| `AGENTS.md` | Short instructions for AI tools and agents. |
| `PLAN.md` | How the system was planned. |

**Giving it to an AI tool (ChatGPT, Gemini, Canva, Figma AI, another Claude):** attach `BRAND.md`, `tokens.json`, `guide/guide.pdf` and the example PNG closest to what you want, then paste section 11 of BRAND.md as the first message. Ask it to list the rules it will follow before it designs.

**Pointing a tool at this repo:** give it https://github.com/ShareefPadar/brand-system and say:
"Use this repo as my brand. Read AGENTS.md and BRAND.md first, follow them exactly, and match the closest example in examples/png."
Raw links for tools that read files directly:
- https://raw.githubusercontent.com/ShareefPadar/brand-system/main/BRAND.md
- https://raw.githubusercontent.com/ShareefPadar/brand-system/main/tokens.json

**Rebuilding:** `python3 examples/build.py` and `python3 guide/build.py` (needs Pillow and Google Chrome on macOS).
