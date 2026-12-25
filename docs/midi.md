# External MIDI performance requirements

Required: note-on/off (including velocity-zero note-on), MIDI notes 21–108, velocity 1–127, selectable channel (default 1), CC64 sustain with continuous values 0–127, CC66 sostenuto, CC67 soft pedal. Preserve original Lune damping and sympathetic bridge behavior; do not substitute a generic envelope. CC7 volume, CC120 immediate silence, CC123 note release respecting pedals, CC121 reset controllers. DIN, USB and BLE inputs subject to verified target support. No stuck notes on disconnect or input overflow; provide panic control.

## Emulator acceptance tests (not yet run)
- Send note-on 90 3C 64, then note-off 80 3C 00; capture WAV.
- Send B0 40 7F before note-off; verify continued ringing, then B0 40 00 and verify original damping.
- Repeat with CC64 values 0, 32, 63, 64, 96, 127 and compare to original solver.
- Test CC66 captures only already-held notes; CC67 affects subsequent strikes.
- Test repeated notes, 5–8 note chords and fast arpeggios with pedal held, all presets, channel filtering and velocity-zero note-on.
- Test CC120, CC123 and CC121 separately; verify no stuck notes and no clipping or missed audio deadlines.
- Repeat via emulated DIN and USB; BLE requires separate validation if not modeled.

## Status
Requirements only. No target implementation or emulator execution yet. Full resonance preservation remains mandatory; no sonic compromise without owner approval.
