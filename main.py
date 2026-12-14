#!/usr/bin/env python3
"""Write one reusable AI-video character-consistency formula (<=1000 chars)."""
import os
from pathlib import Path

ENTRY = """LOCK THE LOOK: AI video formula
1) REF SHEET: front/side/back/3-4 + neutral/smile/shock/run. Ex Miko,9: round face, teal bob+red clip, amber eyes, freckles, yellow raincoat, navy shorts, white boots; #0FA3A3/#FFD23F/#E63946; head:body 1:3. Paste 5 anchors verbatim every prompt.
2) SHOT: '[anchors],[one action],[place],locked 35mm eye-level,soft noon,flat 2D anime clean lines; neg:extra fingers,outfit/face change,blur,watermark.' 3-5s/shot.
3) CONTINUITY: fixed seed+refs(sheet+last frame); LoRA/adapter 0.7-0.9; same wardrobe/props/bg plate; cut on motion, match eyeline/direction.
4) SOUND: one voice profile(age/pitch/accent/speed); TTS first, time shots to lines, lip-sync last; constant room tone, music -18dB, SFX on action.
5) QC: upscale 2x, interpolate 24fps, deflicker, fix hands/face drift, export 1080x1920 H.264 -14LUFS. Check any 3 frames: same clip/coat/eyes?
FIX: drift>raise ref/LoRA,lower motion; swap>repeat anchors+neg; flicker>lock seed/light; voice shift>reuse profile."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
