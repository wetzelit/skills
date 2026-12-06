---
name: studio-channel-slate
description: "Use when a prompt or the video-bot router asks what a creator channel should make next, under the name studio-channel-slate: a ranked content slate, a series guide, or a draft calendar. This is the compatibility name for the channel-slate skill; follow that skill. Plans only; never posts without the user's yes on that exact post."
license: MIT
metadata:
  suite: music-video-studio
  version: "1.0.0"
---

# Studio channel slate

> Part of the Music Video Studio skill set. The hub is the `music-video-studio` skill: its house rules H1 to H8, spend rule and posting rule (H5) apply here. "Hub spend rule" and "hub H5" below mean those sections of the hub. Helper scripts (the `qa/` and `scripts/` files named in these skills) are in the helpers repo: https://github.com/wetzelit/music-video-studio-helpers . If a named script cannot be run, that check is NOT RUN, never PASS.

## Terms used in this skill

- H5: the posting rule in the `music-video-studio` hub.

## When to use this skill

- Use when an install, template or the `video-bot` router names `studio-channel-slate`.
- Do not use this file as a second copy of the steps. Follow the `channel-slate` skill in this suite for the channel line, ranked slate, kill test, series bible, four-week calendar, learn step, filing, and validation.
- Not for making one video (use the pipeline skills) and not for reviewing yesterday's post numbers.

## Compatibility

`studio-channel-slate` and `channel-slate` are the same method. This folder exists so a router or prompt that uses the studio name still loads the skill. If the two files ever disagree, `channel-slate` wins.

## Needs approval

The user picks slate items, approves any spend (hub spend rule), and gives an explicit yes on each exact post (hub H5). A recurring slate review would be a routine: propose it, do not create it.
