#!/usr/bin/env python3
"""Master the audio of finished videos for YouTube, TikTok and Instagram.

Two pass EBU R128 loudnorm to -14 LUFS integrated, -1.5 dBTP true peak,
48 kHz stereo AAC 192k. Video stream is copied untouched (no re-encode).

usage: python3 scripts/master.py file1.mp4 [file2.mp4 ...]
Files are replaced in place. Safe to run twice.
"""
import json, os, re, subprocess, sys

TARGET = dict(I=-14.0, TP=-1.5, LRA=11.0)


def measure(path):
    f = "loudnorm=I={I}:TP={TP}:LRA={LRA}:print_format=json".format(**TARGET)
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vn", "-af", f, "-f", "null", "-"],
                       capture_output=True, text=True)
    m = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", r.stderr)
    return json.loads(m[-1]) if m else None


def master(path):
    st = measure(path)
    if not st or st["input_i"] in ("-inf", "inf"):
        print("skip (no audio):", path); return
    if abs(float(st["input_i"]) - TARGET["I"]) < 0.5 and float(st["input_tp"]) <= TARGET["TP"] + 0.2:
        print(f"ok already {st['input_i']} LUFS:", path); return
    f = ("loudnorm=I={I}:TP={TP}:LRA={LRA}".format(**TARGET) +
         f":measured_I={st['input_i']}:measured_TP={st['input_tp']}:measured_LRA={st['input_lra']}"
         f":measured_thresh={st['input_thresh']}:offset={st['target_offset']}:linear=true")
    tmp = path + ".master.tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-map", "0:v?", "-map", "0:a", "-c:v", "copy",
                    "-af", f, "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, path)
    after = measure(path)
    print(f"mastered {st['input_i']} -> {after['input_i'] if after else '?'} LUFS:", path)


if __name__ == "__main__":
    for p in sys.argv[1:]:
        master(p)
