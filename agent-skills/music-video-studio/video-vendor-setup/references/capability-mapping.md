# Example capability mapping

## Terms used in this file

- mcp: Model Context Protocol, a connected app tool.
- API: application programming interface.
- HTML / SVG: markup for motion graphics and text.
- Remotion: a local render tool.
- demucs: a local stem splitter.
- ffmpeg and ffprobe: free local media tools.
- luma: brightness.

Skills in this set call capabilities, never vendors. This table shows how one person might fill them. Suno and Runway are examples only. Neither is required, and any other vendor or a local tool can fill the same capability. Features, plans and prices change: confirm each row in the vendor's own current documentation and plan page before relying on it (the mapping below is an example, not a statement of what any plan includes).

| Capability | What it does | Example tool that may fill it | Method to record in vendors.yaml |
|---|---|---|---|
| generate_still | Makes a still image from a prompt and optional references | An image model in an account you already pay for (for example Runway's image models) | mcp, browser or manual |
| image_to_video | Animates a start still into a clip | A video model in the same kind of account (for example Runway's image-to-video models) | mcp, browser or manual |
| text_to_video | Makes a clip from a prompt alone; non-face plates only | A text-to-video model (for example one offered in Runway) | mcp, browser or manual |
| lip_sync | Matches a face to an isolated vocal stem | A lip-sync feature in a video vendor, or a separate lip-sync vendor | mcp, browser or manual |
| frame_control | Pins start, end or mid keyframes | A model that supports end or keyframes (check per model) | mcp, browser or manual |
| upscale | Raises resolution without overwriting the original | An upscaler in a video vendor, or a local upscaler | mcp, browser, manual or local |
| generate_song | Makes a song take from a lyric package and a style line | A song vendor (for example Suno); the user presses Create by default | manual by default; mcp only if the user opts in |
| split_stems | Separates vocal, drums, bass and other | A song vendor's stem tool (for example Suno's), or local demucs | manual, mcp or local |
| voice_tts | Speaks an approved script (optional; never on music-video shots) | A text-to-speech vendor | mcp, browser or manual |
| align_words | Forced alignment of lyric words to the vocal stem | `audio/align_lyrics.py` in the helpers repo, or any local aligner | local |
| edit_assemble | Assembles excerpt and master | ffmpeg or Remotion on your machine | local |
| render_text_overlay | Renders on-screen text as a separate layer | Remotion, HTML or SVG, or ffmpeg drawtext | local |
| measure_audio | Loudness, silence, balance, stutter | ffmpeg filters (ebur128, silencedetect) and `qa/gates.py` | local |
| measure_video | Cut times, luma, black, flash, face boxes | ffmpeg, ffprobe and the `qa/` scripts in the helpers repo | local |

Rules that do not change with the vendor:

1. A capability with no vendor is refused, never substituted.
2. Check every call against the allowed and never lists, per model, not per platform.
3. Estimate cost as units times unit cost, with the source and the date checked, and get the user's yes on the total before any paid call (hub spend rule).
4. Never ask for, store, or echo an API key, password, or payment card number.

The helpers repo has a blank profile to copy: `vendor/vendors.example.yaml`, plus `vendor/capabilities.md` and `vendor/adapter-pattern.md` ( https://github.com/wetzelit/music-video-studio-helpers ).
