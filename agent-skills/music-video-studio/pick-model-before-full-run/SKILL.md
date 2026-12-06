---
name: pick-model-before-full-run
description: "Method for choosing which video generation model to use before a full run: shortlist two or three models from a public leaderboard, run the hardest shot on each with matched settings, score blind clips against a written checklist, and let the user pick before any batch spend. Use after first frames or keyframes are locked and before any batch or full-run generation, in any video pipeline."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Pick the model before the full run

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in the other skills of this set) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

Do this after first frames or keyframes are locked (for text-to-video, after the shot prompt is locked) and before any batch or full-run generation. It does not replace the H1 test clip or the reference-match sample. Use only models vendors.yaml already allows, on plans the user already pays for.

- Shortlist 2–3 models from Arena's public Image-to-Video leaderboard (https://arena.ai/leaderboard/video/image-to-video), or the Text-to-Video board (https://arena.ai/leaderboard/video/text-to-video) if the job is not starting from stills. Apply the user's vendor rules. Leaderboards change often, so re-check when the board updates. Arena rankings come from crowd votes on short generic clips: they make a shortlist, not a verdict.
- Run the project's hardest shot on each shortlisted model, with the same start still (when starting from a still), the same prompt (changed only to fit each model's limits), and comparable duration and resolution.
- Before the test, show the cost quote for every test clip and the total, and get the user's yes on that total (see hub spend rule); re-check the on-screen quote before each generation. Never top up a balance or buy usage to run the test; the user makes any plan or balance change. Give every model the same number of takes: one each for the test, with no regenerations (retry cap). Do not start the full run, or commit its spend, until the user has picked a winner; the full run needs its own yes on the total shown (see hub spend rule).
- Make the clips match before scoring: same length, resolution and frame rate, each clip's own audio removed (for a music video, lay the same song stretch under every clip so the beat can be scored), file names and metadata stripped of model or vendor names, and any watermark cropped the same way on every clip. Label them A, B (and C with three models) in random order, not leaderboard order, so the scorer does not know which model made which. Keep the letter-to-model key in a separate file that the reviewer never gets, and name no models in the reviewer's brief. A separate reviewer (a fresh check with no shared context; see Checker and status in the hub) scores them against a written checklist: formation or count correct, identity consistent, motion on the beat (music video), no morphing or extra limbs, feet grounded, faces as briefed.
- Keep unreleased work out of Arena's public battles (its open side-by-side voting pages). Entering any work there counts as posting (see hub H5).
