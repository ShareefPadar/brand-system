# Teardown canvas: Shareef Padar's brand system

Version 1.0 · 17 December 2026 · owner: Shareef Padar (Senior Product Designer, marketplaces & e-commerce, Dubai)

This file is the single source of truth for every visual Shareef publishes: LinkedIn carousels, single post images, newsletter covers, the profile banner, video thumbnails, video overlays and captions.
It is written so that a person **or an AI tool** can follow it exactly. Rules use **MUST** and **NEVER**. Numbers are exact. If something is not covered here, copy the nearest example in `examples/png/` and do not invent a new style.

Machine-readable values: `tokens.json` (and `tokens.css`). Code that builds every component: `kit.py`. Reference images: `examples/png/` and `guide/png/`.

---

## 1. The idea in one line

**Real screens, marked up by a designer.** Every piece looks like a real app screenshot taped to a dotted paper canvas, with a red marker showing the problem, a lime highlighter on the key words, and Shareef's handwritten notes.

Three principles:
1. **Show the real thing.** Real screenshots carry the story. Text is short and sits around them.
2. **Mark what matters.** One problem, circled in red. One or two key words, highlighted in lime.
3. **Be fair.** Compare and credit. Every brand shown gets a fair line. Never mock.

---

## 2. Colour (exact hex, each colour has one job)

| Token | Hex | Job (use ONLY for this) |
|---|---|---|
| paper | `#F1EFEA` | Background of every piece |
| paper-dot | `#C9C5BC` | Dot grid: 1.6 px dots every 36 px |
| ink | `#121212` | Headlines, body text, the "why" card background |
| ink-soft | `#4A4740` | Footer, subtitles |
| muted | `#6B675E` | Small print, table headers |
| white | `#FFFFFF` | Screenshot cards, comment bubbles, tables, caption pills |
| marker | `#E5322D` | A problem: rings, arrows, red stamps |
| lime | `#D4FF3A` | Highlighter behind key words; the label on the "why" card; "my version" sticky |
| cobalt | `#2440FF` | Shareef's own fix or concept: the "My version" tag, links |
| good | `#17733A` on `#E3F6E8` | What works: ticks, green stamp, good chip |
| warn | `#9A5B00` on `#FFF1D6` | Not broken, not great: amber chip |
| sticky | `#FFE14D` | Shareef's handwritten notes |
| sticky-fair | `#DCEBFF` | The "to be fair" note that credits a brand |
| tape | `rgba(240,228,196,.82)` | Masking tape on screenshots |

Rules:
- MUST keep the paper background with the dot grid and a faint paper grain on every static piece.
- MUST use red only for problems and lime only for emphasis. NEVER use red as decoration or for headlines.
- NEVER add other colours, gradients, neon, glows, glass effects or dark backgrounds (exception: the "why" card and video footage).
- Brand colours inside screenshots are the brands' own; leave them untouched.

---

## 3. Type

| Role | Font | Weight | Size on a 1080 px wide canvas | Tracking / leading |
|---|---|---|---|---|
| Headline | SF Pro Display (fallback: Inter) | 850 (Heavy/Black) | 86 px (cover up to 104 px) | −0.03em / 1.02 |
| Sub-headline | SF Pro Display | 850 | 56 px | −0.02em / 1.08 |
| Bubble, caption text | SF Pro Text (fallback: Inter) | 600 | 38–44 px | 0 / 1.22 |
| Chip | SF Pro Text | 800 | 34 px | — |
| Body | SF Pro Text | 500 | 30 px | 1.35 |
| Small print | SF Pro Text | 500 | 22–26 px, colour muted | 1.4 |
| Handwriting (sticky notes only) | Bradley Hand (fallback: Caveat) | 700 | 38–50 px | 1.12 |

Rules:
- MUST write in **sentence case**. NEVER use ALL CAPS labels, eyebrows or kickers above headlines (Shareef calls them "AI slop").
- MUST write numbers as digits: 60 min, AED 41, 9h 16m.
- Headlines: 2–7 words per line, maximum 3 lines, maximum 10 words in total.
- Handwriting font ONLY on sticky notes. NEVER for headlines or body.
- Other formats scale the sizes by width (for example, the 1920 px newsletter cover uses a 104 px headline; the 1584 px banner uses 62 px).

---

## 4. The canvas (layout)

- Margin: **80 px** on all sides (1080 px canvas). Grid unit: 8 px.
- Headline top-left at x 80, y 84. Content starts at y ≈ 330.
- Elements are slightly rotated, between **−4° and +5°**, so it feels hand-placed. NEVER more than 6°.
- Shadows: screenshots and cards `0 2px 0 rgba(0,0,0,.06), 0 18px 40px rgba(0,0,0,.14)`; stickies `0 14px 26px rgba(0,0,0,.16)`.
- Radius: screenshots 18 px, cards 22 px, chips and pills 999 px.
- One clear focal point per slide. At most **2 stickies, 2 rings, 1 arrow** per slide.
- Footer on carousels and single posts: avatar 48 px + "**Shareef Padar** · Marketplace UX patterns" left, page count right ("1/7 · swipe →" on slide 1), 28 px, ink-soft, at 56 px from the bottom.

---

## 5. Components (exact specs; `kit.py` function in brackets)

1. **Screenshot** (`screen`): a crop of a real screen at readable size (text inside it must be at least 22 px after scaling). White background, radius 18, shadow as above, rotation −2° to +2°.
2. **Masking tape** (`tape`): 120–170 × 46 px strip, colour tape, over one or two corners of a screenshot, rotated 8–14° against the screenshot. NEVER cover text in the screenshot.
3. **Marker ring** (`ring`): hand-drawn red ellipse, stroke 7 px, `#E5322D`, two passes (second at 55% opacity), around the ONE problem element.
4. **Arrow** (`arrow`): hand-drawn red curve with an open arrowhead, stroke 6 px, from a note to its target.
5. **Highlighter** (`hl`): lime band behind the lower 40% of the text (from 52% to 92% of the line height). On 1–3 key words of a headline. NEVER a whole sentence.
6. **Sticky note** (`sticky`): square-ish paper, padding 32/34/38 px, handwriting 38–50 px, rotation −4° to +5°. Yellow = Shareef's thought. Blue = "to be fair" credit. Lime = "my version". Maximum 12 words.
7. **Comment bubble** (`bubble`): Shareef's round avatar (104 px, 5 px white border) + white bubble (radius 8/30/30/30), 38–44 px, weight 600. For the takeaway and the closing question. Maximum 15 words.
8. **Stamp** (`stamp`): a number that matters, in a bordered box (9 px border, radius 22), 70–100 px heavy, red for bad, green for good, rotated ±6°.
9. **Verdict chip** (`chip`): pill with a round icon. Good ✓ (green), meh – (amber), bad ✕ (red). Maximum 6 words.
10. **"My version" tag** (`mine`): cobalt `#2440FF` box, white 34 px heavy text, radius 14. Marks Shareef's own concept. NEVER on a real brand's screen.
11. **Why card** (`why`): ink `#121212` card, radius 22, rotated −1.5°. Lime label "Why it hurts" (or "Why it works") 26 px, title 52 px heavy white, body 34 px `#D8D5CE`. One per piece, at the pain moment. Must state a real, checkable principle.
12. **Scorecard** (`scorecard`): white table, 42 px rows, criteria as columns, apps as rows, green ✓ or grey —, best row tinted `#F4FFD0`. Closing slide. Every tick must match the captured screens.
13. **Taped photo** (`photo`): Shareef's portrait as a white-bordered print (16 px border, 56 px bottom), rotated −4°, with tape. Thumbnails and covers only.
14. **Caption** (`caption`): video only. White pill, radius 26, SF Pro 850, 72–90 px, 2–4 words, the spoken key word in lime highlighter.
15. **Signature** (`signature`): avatar + "Shareef Padar" in heavy. The only logo. NEVER a monogram, icon or wordmark lockup.

---

## 6. Story (every piece)

MUST open with a hook, then tell a story:
1. **Hook**: the most surprising, concrete moment (slide 1, first line of the post, first 3 seconds of a video). Example: "Now" is slower than "Rapid".
2. **It's not just this one.**
3. **The pain**, as a feeling ("Order at 11 pm. Still today?"), with the why card.
4. **More pain, kept fair** (with a blue "to be fair" note where earned).
5. **The one that gets it right** (payoff).
6. **Shareef's fix** (cobalt "My version").
7. **Scorecard + an easy question** anyone can answer in 2 words.

Voice: first person, plain, short sentences, a designer's opinion. No hype, no emojis in visuals, no "Here's why 👇", no "game-changer".

---

## 7. Formats

| Format | Size (px) | Notes |
|---|---|---|
| Carousel | 1080 × 1350 | 6–8 slides, exported as one PDF. Footer on every slide. |
| Single post image | 1080 × 1350 | One opinion + one proof screenshot + bubble. Footer. |
| Newsletter cover | 1920 × 1080 | Headline left (104 px, highlight 1–2 words), "Other Side of the Marketplace · Edition N", signature bottom-left, taped screens right. |
| Profile banner | 1584 × 396 | Keep x 0–560 free of content (the profile photo covers it). Headline at x 600, 62 px. Small taped screens right. |
| Video thumbnail | 1280 × 720 | Taped portrait left, 3-line headline 104 px right, 1–2 stamps. |
| Vertical video | 1080 × 1920 | Footage full-bleed. Taped screen card top third, sticky note, captions in the lower third (y ≈ 1440). No paper background. |

---

## 8. Video (same brand)

- Captions: `caption` pills, SF Pro 850, the key word highlighted lime as it is spoken. 2–4 words per caption. (Archivo Black is retired.)
- Screens: taped white cards (`screen` + `tape`), slightly rotated, never floating "glass" cards.
- Problems: red marker ring or arrow drawn on, sticky notes for asides, stamps for numbers.
- Thumbnail: the thumbnail format above.
- Still true from earlier feedback: no uppercase labels, no source/date lines on screen, natural pace ~150 wpm, sparse sound effects.

---

## 9. Never (instant rejection)

- Brutalist posters, hard black offset shadows, starbursts, pixel fonts.
- Clean type-only slides with no real screen ("AI slop").
- ALL CAPS labels, eyebrows above headlines, "SWIPE ➜" banners, emoji decorations.
- Stock photos, 3D renders, AI-generated people or UI. Screens MUST be real captures (or Shareef's own mock-up, tagged "My version").
- Mocking a brand, or a claim the screenshot does not show.
- More than one red ring per problem, or red used for anything but a problem.
- Centered walls of text, text under 22 px, more than ~40 words on a slide.

---

## 10. Checklist before posting

- [ ] Slide 1 / line 1 is the hook, and they say the same thing.
- [ ] Every slide has a real screen or Shareef's tagged mock-up.
- [ ] Red marks only problems; lime only the 1–3 key words.
- [ ] Every brand has a fair line; every claim matches the screenshot.
- [ ] Sentence case, digits, no eyebrows.
- [ ] Nothing under 22 px; it reads on a phone.
- [ ] The last slide ends with an easy question.
- [ ] Capture date is in the small print on the last slide (carousels only).

---

## 11. For AI tools: paste this

> You are designing for Shareef Padar's brand, "Teardown canvas". Follow BRAND.md exactly; do not invent a new style.
> Canvas: paper #F1EFEA with a #C9C5BC dot grid (1.6 px dots every 36 px) and faint paper grain. Margin 80 px on 1080 px width.
> Headline: SF Pro Display weight 850 (fallback Inter Black), 86 px, tracking −0.03em, sentence case, ink #121212, max 10 words; put 1–3 key words on a lime #D4FF3A highlighter band (lower 40% of the line).
> Content: real app screenshots as white cards (radius 18, soft shadow), rotated −2° to +2°, held by beige masking tape strips. Mark the one problem with a hand-drawn red #E5322D ellipse (7 px stroke) and a hand-drawn red arrow. Add Shareef's thoughts on yellow #FFE14D sticky notes in a handwriting font (Bradley Hand / Caveat), max 12 words. Credit brands on a blue #DCEBFF "to be fair" sticky. Shareef's own fix gets a cobalt #2440FF "My version" tag. Psychology goes on a black #121212 card with a lime label "Why it hurts". Close with a scorecard table and a comment bubble with Shareef's round avatar asking an easy question.
> Footer: avatar + "Shareef Padar · Marketplace UX patterns", page count right.
> Never: ALL CAPS labels, eyebrows, emojis, gradients, glass, neon, brutalist shadows, stock or AI-generated images, mocking a brand.
> Attach: `examples/png/carousel-1.png` and `guide/png/guide-*.png` as visual references.
