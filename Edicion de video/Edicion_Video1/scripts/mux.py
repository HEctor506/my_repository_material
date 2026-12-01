# -*- coding: utf-8 -*-
"""Pega la voz al master (desplazada 3 s por la apertura) y saca 1080p + preview 720p."""
import os, subprocess, sys
FF  = os.path.abspath("tools/ffmpeg_x/ffmpeg-8.0-essentials_build/bin/ffmpeg.exe")
FP  = os.path.abspath("tools/ffmpeg_x/ffmpeg-8.0-essentials_build/bin/ffprobe.exe")
SRC = "work/master_mudo.mp4"
VOZ = "../Materiales/speech.mp3"
OPEN_D = 3.0

def dur(p):
    return float(subprocess.run([FP, "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip())

vd = dur(SRC)
print(f"master mudo: {vd:.2f} s")

os.makedirs("out", exist_ok=True)
FINAL  = "out/Video1_Como_cotizar_Quoteflow_1080p.mp4"
PREVIEW= "out/Video1_Como_cotizar_Quoteflow_PREVIEW_720p.mp4"

# 1080p final: la voz entra justo al acabar la apertura; se rellena con silencio al final
cmd = [FF, "-v", "error", "-stats", "-y", "-i", SRC, "-i", VOZ,
       "-filter_complex",
       f"[1:a]adelay={int(OPEN_D*1000)}:all=1,apad,atrim=0:{vd:.3f},"
       f"afade=t=out:st={vd-0.6:.3f}:d=0.6,aresample=48000[a]",
       "-map", "0:v", "-map", "[a]",
       "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
       "-movflags", "+faststart", FINAL]
subprocess.run(cmd, check=True)
print("->", FINAL, f"{dur(FINAL):.2f} s")

# preview 720p a partir del master final
cmd = [FF, "-v", "error", "-stats", "-y", "-i", FINAL,
       "-vf", "scale=1280:720:flags=lanczos",
       "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", PREVIEW]
subprocess.run(cmd, check=True)
print("->", PREVIEW, f"{dur(PREVIEW):.2f} s")

for p in (FINAL, PREVIEW):
    info = subprocess.run([FP, "-v", "error", "-show_entries",
                           "stream=codec_name,width,height,r_frame_rate,channels,sample_rate",
                           "-show_entries", "format=duration,size", "-of", "default=nw=1", p],
                          capture_output=True, text=True).stdout
    print("\n==", p, "\n" + info.strip())
