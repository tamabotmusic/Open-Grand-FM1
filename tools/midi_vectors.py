"""Generate timed DIN MIDI fixtures for emulator integration; no audio claims."""
import json
from pathlib import Path

def event(ms, *data):
    return {"ms": ms, "hex": bytes(data).hex()}

def fixtures():
    out = {}
    for pedal in (0, 32, 63, 64, 96, 127):
        out[f"sustain_{pedal}"] = [
            event(1000, 0x90, 60, 100),
            event(1100, 0xb0, 64, pedal),
            event(1300, 0x80, 60, 0),
            event(2500, 0xb0, 64, 0)]
    for count in (1, 4, 8, 16):
        notes = list(range(48, 48+count))
        out[f"chord_{count}"] = [event(1000, 0xb0, 64, 127)] + [
            event(1100+i, 0x90, n, 100) for i,n in enumerate(notes)] + [
            event(1500+i, 0x80, n, 0) for i,n in enumerate(notes)] + [
            event(3000, 0xb0, 64, 0)]
    out["panic"] = [event(1000, 0x90, 60, 100), event(1100, 0xb0, 64, 127), event(1200, 0xb0, 120, 0)]
    return out

if __name__ == "__main__":
    print(json.dumps(fixtures(), indent=2))
