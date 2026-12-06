# Proposed work

These are not done. Each item is kept only where a test run on nts.live,
apple.com/macbook-air, x.com/SpaceX or spacex.com showed the gap. Effort is
S (hours), M (a day or two) or L (more than that).

## 1. Wait for first-screen media, then crop and pick automatically (M)

Problem: when the first screen is a video, canvas or iframe, the digest cannot
see inside it, and the first desktop shot can be blank.

Evidence: apple.com/macbook-air `digest.md` warned that 35% of the first screen
is canvas, video or iframe; `desktop-1.png` is a large empty field under the
navigation bar, with the product film missing. spacex.com warned 100% and the hero film
did paint, so the warning is also easy to over-fire. The skill tells the
operator to crop and pick by hand; `measure.mjs` never does it.

Fix: wait for the first video or canvas picture to paint; if it does not, say so.
Then auto-crop the media box and pick colours from that still into the digest.

## 2. Sample long pages and more than one page (M)

Problem: only the first eight 900px desktop slices and two phone slices of a
single Uniform Resource Locator (URL) are kept.

Evidence: the MacBook Air page is 32,548px tall; only 7,200px were captured,
with "rest not captured". `SETTLE` in `measure.mjs` also stops scrolling at
20,000px. No inner pages (a product configure view, a show page, a post) are
fetched.

Fix: always keep the first screen, then sample mid-page and the end, and accept
an optional list of further URLs to merge into one digest.

## 3. Write Design Tokens Community Group `tokens.json` (M)

Problem: the machine-readable output is a custom `digest.json`. Builders and
other tools cannot import a standard token file. The canvas `:root` values are
written by hand.

Evidence: each test run wrote `digest.json` only. No `$type` / `$value` token
file exists.

Fix: emit `tokens.json` in the Design Tokens Community Group format from the
measured palette, type styles, radii, spacing and easing, using role names
(`ground`, `ink`, `accent`), not the source's name.

## 4. Weight type styles by use, not footer legal copy (M)

Problem: type is ranked by character count, so a long legal footer buries the
hero styles, and a login panel can outrank the profile.

Evidence: Apple's top type row is 12px footer copy, 22,202 characters, ahead of
the 80px display line (209 characters). The X profile's type samples include
"Continue with phone" and "Log in or sign up for X". NTS body copy was reported
as Arial / generic sans-serif even though display type is Univers-Condensed.

Fix: rank by size × area, down-weight footer and consent regions, and record
fallback families separately from the intended face.

## 5. Keep small accent colours and image treatment (M)

Problem: fills are ranked by area, so a brand accent that occupies little space
is stored with weight 0 and is easy to drop. Photographs, crops and video
posters are counted, not described.

Evidence: NTS brand red `#e81717` has fill weight 0, but it is the LIVE badge
in `desktop-1.png`. Apple, SpaceX and X all use full-bleed photography the
digest only lists as "N img, N video".

Fix: always keep high-chroma colours even at low area; add a short image-treatment
list (bleed, radius, overlay gradient, poster crop).

## 6. Look-pack export for film, banners and thumbnails (M)

Problem: the canvas is built for interface pieces. It does not export a colour
grade, lower-thirds, or type styles at common banner and thumbnail sizes.

Evidence: nothing in `measure.mjs` or the canvas template emits 1500×500,
1280×720 or 9:16 layouts.

Fix: add an optional `Look pack ·` piece and a `look-pack.json` with grade
(lift, gamma, saturation from the palette), lower-third type, and those three
stills, built only from tokens, never from the source's marks.

## 7. A scripted report template (M)

Problem: step 6 of `SKILL.md` asks for a free-form reply "in under 12 lines".
Two runs on the same source can produce different write-ups, because the report
is authored by a model.

Evidence: the method has no template file and no renderer. Formatting should come from code, not from the model.

Fix: render `report.md` from `digest.json` and the header values with a fixed
template (path, Feels, palette, fonts, swaps, warnings, contrast fails, prompt
to build). The model only fills judgment fields such as Feels and Swaps.

## 8. Cache measurement runs (M)

Problem: every run re-navigates, re-scrolls and re-shoots. There is no cache.

Evidence: nts.live took 44s, the X profile about 44s, apple.com/macbook-air 175s.

Fix: key a cache on URL plus a short content digest; reuse shots and `digest.json`
when the page has not changed, with a `--fresh` flag to force a new run.

## 9. Licence check in `measure.mjs check` (M)

Problem: `SKILL.md` now states the marks rule, but `check` does not fail a canvas
that redraws a logo or links a source font file.

Evidence: every test's first desktop shot contains brand marks (NTS, Apple,
SpaceX, X). That is expected in `source.png`; the gap is that `check` will not
catch those marks if they leak into other pieces, or a linked `@font-face` to
the source.

Fix: extend `check` to flag `url()` font files, known wordmarks in piece copy,
and a missing Swaps line when the loaded families are not open-licence.

## 10. Commercial font swap table (S–M)

Problem: the skill says to swap faces that are not free to use, but it does not
help the operator choose a swap.

Evidence: NTS uses Univers-Condensed (commercial); Apple uses SF Pro (Apple);
SpaceX uses D-DIN (commercial); X uses TwitterChirp (proprietary). Apple's
`fontsLoaded` list was empty before the small fix in this fork.

Fix: ship a small table of common commercial families to open-licence
look-alikes, and print a suggested Swaps line from the digest.
