import array
import json
import math
import sys
import wave

with wave.open(sys.argv[1], "rb") as w:
    assert w.getsampwidth() == 2
    rate, channels, frames = w.getframerate(), w.getnchannels(), w.getnframes()
    samples = array.array("h", w.readframes(frames))
if sys.byteorder != "little":
    samples.byteswap()

def metrics(start, end):
    s = samples[int(start*rate)*channels:int(end*rate)*channels]
    return {"peak": max(map(abs,s), default=0), "rms": math.sqrt(sum(x*x for x in s)/max(1,len(s))), "nonzero": sum(x != 0 for x in s), "samples": len(s)}

print(json.dumps({"rate":rate,"channels":channels,"frames":frames,"before_note":metrics(1,1.4),"note":metrics(1.6,1.95),"pedal_held":metrics(2.1,2.9),"after_pedal":metrics(3.1,3.8)},indent=2))
