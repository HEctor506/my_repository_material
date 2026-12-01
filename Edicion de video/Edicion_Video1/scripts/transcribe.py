import json, sys, os, wave, array
from faster_whisper import WhisperModel

AUDIO, OUT = sys.argv[1], sys.argv[2]
MODEL = sys.argv[3] if len(sys.argv) > 3 else "medium"

w = wave.open(AUDIO, "rb")
assert w.getsampwidth()==2 and w.getnchannels()==1 and w.getframerate()==16000, (w.getsampwidth(), w.getnchannels(), w.getframerate())
raw = w.readframes(w.getnframes()); w.close()
a = array.array("h"); a.frombytes(raw)
import numpy as np
audio = np.asarray(a, dtype=np.float32) / 32768.0
print("audio samples", len(audio), len(audio)/16000.0, "s", flush=True)

m = WhisperModel(MODEL, device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 8)
segments, info = m.transcribe(audio, language="es", word_timestamps=True,
                              vad_filter=False, beam_size=5, condition_on_previous_text=False)
segs = []
for s in segments:
    segs.append({"id": s.id, "start": round(s.start,3), "end": round(s.end,3), "text": s.text,
                 "words": [{"w": x.word, "s": round(x.start,3), "e": round(x.end,3), "p": round(x.probability,3)} for x in (s.words or [])]})
    print(f"[{s.start:7.2f} -> {s.end:7.2f}] {s.text}", flush=True)
json.dump({"duration": info.duration, "segments": segs}, open(OUT,"w",encoding="utf-8"), ensure_ascii=False, indent=1)
print("WROTE", OUT, len(segs), flush=True)
