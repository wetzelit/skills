#!/usr/bin/env python3
"""contact_sheets.py: timestamped review stills for the video-cut-review skill.

ffmpeg (fps, scale, drawtext, tile filters) does the image work. Shot
boundaries come from a JSON cut list or are skipped if none is given.
This file is glue only. Read-only on the input video. Writes JPEGs into
--out only. No network, no credentials.

Usage:
  contact_sheets.py cut.mp4 --out DIR [--shots cuts.json] [--fps 2] [--cols 6] [--rows 5] [--font PATH]
    --shots  JSON with "shots": [[start, end], ...] or a list of [start, end].
             Without it, only the whole-film strip is made (per-shot frames are
             skipped, and the index says so).
    --font   Font file for timestamp stamps. If omitted, CONTACT_SHEETS_FONT is
             used when that file exists. If neither path exists, ffmpeg's
             default font is used (the drawtext filter omits fontfile=).
Outputs:
  DIR/film_NNN.jpg   whole film at --fps, small tiles, each stamped with its timestamp
  DIR/shot_NNN.jpg   per shot: 2 large frames (at 30% and 70% of the shot), stamped with shot id and time
  DIR/index.json     what was made, for the reviewers' brief
"""
import argparse, json, os, subprocess, sys

def resolve_font(explicit=None):
    """Return a font file path, or None to use ffmpeg's default font.

    Order: --font, then the CONTACT_SHEETS_FONT environment variable.
    A path is used only if that file exists. Otherwise return None so
    drawtext omits fontfile= and ffmpeg uses its default font.
    """
    candidates = []
    if explicit:
        candidates.append(explicit)
    env = os.environ.get("CONTACT_SHEETS_FONT")
    if env:
        candidates.append(env)
    for path in candidates:
        if path and os.path.isfile(path):
            return path
        if path:
            print(f"font file not found, using ffmpeg default: {path}", file=sys.stderr)
    return None

def probe_duration(path):
    # stream metadata only; can disagree with the real frame count
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=duration",
                        "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    if r.returncode != 0 or not r.stdout.strip():
        sys.exit(f"ffprobe failed on {path}: {r.stderr.strip()}")
    return float(r.stdout.strip())

def stamp(expr, font=None):
    fontopt = f"fontfile={font}:" if font else ""
    return (f"drawtext={fontopt}text='{expr}':x=8:y=8:fontsize=h/12:"
            "fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=4")

def film_strip(src, out, fps, cols, rows, font=None):
    # %{pts\:hms} prints the frame's own time, so every tile carries its timestamp.
    vf = (f"fps={fps},scale=320:-2," + stamp(r"%{pts\:hms}", font) + f",tile={cols}x{rows}:padding=4:color=black")
    pat = os.path.join(out, "film_%03d.jpg")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", vf, "-q:v", "4", pat],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"film strip failed: {r.stderr.strip()}")
    return sorted(f for f in os.listdir(out) if f.startswith("film_"))

def hms(t):
    m, s = divmod(t, 60)
    return f"{int(m)}\\:{s:06.3f}"

def shot_frames(src, out, shots, font=None):
    made = []
    for i, (a, b) in enumerate(shots, 1):
        times = [a + 0.3 * (b - a), a + 0.7 * (b - a)]
        tmp = []
        for k, t in enumerate(times):
            p = os.path.join(out, f".s{i:03d}_{k}.jpg")
            label = f"shot {i:03d}  {hms(t)}"
            r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.3f}", "-i", src, "-frames:v", "1",
                                "-vf", "scale=960:-2," + stamp(label, font), "-q:v", "3", p],
                               capture_output=True, text=True)
            if r.returncode != 0 or not os.path.exists(p):
                sys.exit(f"frame grab failed at {t:.3f}s: {r.stderr.strip()}")
            tmp.append(p)
        dst = os.path.join(out, f"shot_{i:03d}.jpg")
        r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp[0], "-i", tmp[1],
                            "-filter_complex", "hstack=inputs=2", "-q:v", "3", dst], capture_output=True, text=True)
        for p in tmp:
            os.remove(p)
        if r.returncode != 0:
            sys.exit(f"shot sheet failed for shot {i}: {r.stderr.strip()}")
        made.append({"shot": i, "start": round(a, 3), "end": round(b, 3), "file": os.path.basename(dst)})
    return made

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--out", required=True)
    ap.add_argument("--shots"); ap.add_argument("--fps", type=float, default=2.0)
    ap.add_argument("--cols", type=int, default=6); ap.add_argument("--rows", type=int, default=5)
    ap.add_argument("--font", help="Font file for timestamp stamps (overrides CONTACT_SHEETS_FONT)")
    a = ap.parse_args()
    if not os.path.isfile(a.video):
        sys.exit(f"no such file: {a.video}")
    font = resolve_font(a.font)
    os.makedirs(a.out, exist_ok=True)
    dur = probe_duration(a.video)
    film = film_strip(a.video, a.out, a.fps, a.cols, a.rows, font)
    shots, note = [], "per-shot frames skipped: no --shots file (pass a cut list to include them)"
    if a.shots:
        d = json.load(open(a.shots))
        shots = d["shots"] if isinstance(d, dict) else d
        note = ""
    made = shot_frames(a.video, a.out, shots, font) if shots else []
    idx = {"video": os.path.basename(os.path.abspath(a.video)), "duration_meta_s": round(dur, 3), "fps": a.fps,
           "film_sheets": film, "seconds_per_film_sheet": a.cols * a.rows / a.fps,
           "shots": made, "note": note}
    json.dump(idx, open(os.path.join(a.out, "index.json"), "w"), indent=1)
    print(json.dumps({"film_sheets": len(film), "shot_sheets": len(made), "duration_meta_s": idx["duration_meta_s"], "note": note}))

if __name__ == "__main__":
    main()
