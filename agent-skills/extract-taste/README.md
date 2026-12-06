# extract-taste

Turn a visual reference (a website, image, video or app) into a canvas of its
taste in real code: palette, fonts, type scale, a signature moment and key
elements, for an agent to build from.

This folder is a fork of the `extract-taste` skill from
[ibelick/skills](https://github.com/ibelick/skills), commit
`aa3806d9817883d1c9d7a0a31d14d22d2da06571`, MIT Licence,
Copyright (c) 2026 Julien Thibeaut. See `LICENSE` and `NOTICE`.

## Use

You need Node 18+ and a Chromium browser. Set `CHROME_PATH` if it is not found.

```sh
node measure.mjs site https://example.com ./taste/example
# Copy canvas/ into the output folder, then build index.html from the digest and shots, as SKILL.md describes
cp -R canvas/. ./taste/example/
```

`node measure.mjs` with no arguments prints the commands. The method is in `SKILL.md`.

Do not copy or link a source's font files. Do not use a source's logo or other
brand marks except in the `Source ·` comparison piece, and do not share that file.

## Applied in this fork

Small, scripted fixes only. Larger work is listed in `ROADMAP.md`.

- Named errors when a page will not open or times out after 30s, plus warnings
  when canvas, video or iframe cover 15% or more of the first screen, a truncated tall page, a login gate, a local
  file, and a font list that came only from families used on the page (including when every web font fails), and a "Fonts declared but not loaded" section in `digest.md`.
- A formatted command list for `measure.mjs`.
- Hex conversion for modern Cascading Style Sheets (CSS) colours such as `oklab()`, not only `rgb()`.
- A Web Content Accessibility Guidelines (WCAG) 2.2 contrast section in `digest.md` (ink against the page ground and
  the main solid fills).
- Wait for the browser font list before measuring, and fall back to families
  actually used on the page when that list is empty.
- A licence-and-marks rule in `SKILL.md`, and setup notes that do not assume a
  particular installer.

## Licence

MIT. Keep `LICENSE` and `NOTICE` with every copy.
