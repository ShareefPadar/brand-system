# Brand system plan: "Teardown canvas"

**What it is:** a brand system (some call it brand guidelines; a design system is the same idea for product UI).
One set of rules + one toolkit, so every carousel, post image, cover, banner, thumbnail and video overlay looks like Shareef, without redesigning each time.
**Built from:** carousel 1 v2 (approved 17 Dec 2026) + what's already agreed for videos (lime, cobalt, sentence case, no eyebrows).

## The gap it closes
| | Carousels today | Videos today |
|---|---|---|
| Lime | #D4F542 highlighter | #D4FF3A |
| Accent | red marker #E5322D | cobalt #2440FF |
| Headline type | SF Pro Heavy | Archivo Black |
One lime, one red, one cobalt, one headline font, each with one job.

## Deliverables (folder `Linkedin/brand/`)
1. **BRAND.md**: the guidelines. Idea, voice, colour (with each colour's job), type, the canvas, components, layout grid, formats, do / don't, a checklist before posting.
2. **tokens.css + tokens.json**: every colour, font, size and spacing value in one place (usable in code, Figma, Canva).
3. **kit.py**: the component library: canvas, screenshot + tape, marker ring, arrow, highlighter, sticky note, comment bubble, stamp, verdict chip, "why it hurts" card, scorecard, footer, plus one page() per format. Every new piece is built from this.
4. **Format templates**, each rendered as a real example:
   - Carousel slide 1080 × 1350 (cover + inner)
   - Single post image 1080 × 1350
   - Newsletter cover 1920 × 1080 (Edition 4)
   - LinkedIn profile banner 1584 × 396
   - Video thumbnail 1280 × 720
   - Vertical video frame 1080 × 1920 (captions, taped screen card, note + arrow)
5. **Visual brand guide**: the guidelines shown in the style itself, as pages (PNG + one PDF), so it can be skimmed in 2 minutes.

## Order of work
1. Lock tokens (colour roles, type scale, spacing, formats).
2. Move the v2 helpers into a single brand kit; old carousel builds keep working.
3. Write BRAND.md.
4. Render templates + the visual guide.
5. Review as a scroller, fix, send.

## Decisions I'm making (change any)
- **Lime = #D4FF3A** (your existing brand lime) everywhere, including the highlighter.
- **Cobalt #2440FF = "Shareef's answer"**: your fix, your version, your links. Red = a problem. Green = what works.
- **Headline font = SF Pro Display Heavy** (what you approved in the carousel), for everything.
- **Videos move to this brand too** (your call, 17 Dec): captions in SF Pro Heavy with the lime highlighter (Archivo Black retired), screens as taped paper cards, red marker for problems, sticky notes for asides.
- Sentence case only, no eyebrow labels, digits for numbers (already your rules).
