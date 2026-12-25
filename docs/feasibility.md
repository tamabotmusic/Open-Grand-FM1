# Phase 1 — preliminary feasibility

## Verified upstream documentation
- https://github.com/m-vave/fm1_open/blob/main/README.md : V14 SDK, Windows x64 JieLi 2.5.3 PI32v2 clang 4.0.1, r3 target; manifest checks must remain enabled.
- https://github.com/stevez0r/fm-1 : native and browser emulation; batch WAV output; FM1_STRICT=1 models measured instruction cycles and peripheral timing. Actual hardware remains necessary for final validation.
- https://github.com/o-zhu/open_grand/blob/main/docs/engines.md : C modal solver, 125119 modes, 195–512 per strike, 5 velocity sets across 88 keys, coupled 88-string bridge and stereo room.

## Resource risk
At 48 kHz, eight concurrent strikes of 512 modes require up to 196608000 modal updates per second before bridge, room and other overhead. This is a workload estimate, not a measured benchmark. The original packed parameter bank may exceed available flash; confirm exact file size and target partition budget. Lossless packing, exact state retirement and equivalent arithmetic are the first avenues. No mode pruning, sample replacement, reduced sample rate or lossy quantization without owner approval. Do not promise full fidelity if budgets cannot be met.

## Test sequence
1. Pin upstream revisions and verify licenses, toolchain and flash layout.
2. Boot known recovery package in emulator; record MIDI-triggered WAV and strict timing.
3. Build unmodified C solver on host; capture reference dry and room renders for 88 keys, five velocities, repeated strikes and sustain.
4. Measure bank size and state memory, evaluate reversible compression and decode costs.
5. Prototype target arithmetic and measure strict emulator deadlines for 1, 4, 8 and 16 concurrent notes. Compare reference waveforms and decay; document all numerical differences.
6. Stop and seek approval if full-resonance requirements cannot fit. No flashable release before recovery and hardware checks.

## Licensing
Open Grand code MIT; calibration references and adaptations CC BY 4.0; retain applicable notices. FM1 APP GPLv3 with SDK linking exception; proprietary binary engine separately licensed for FM1 devices. Review whether emulator use of proprietary components is covered before incorporating them; prefer open alternatives where possible. See https://github.com/m-vave/fm1_open/blob/main/THIRD_PARTY.md .

## Status
Documentation inspected only. No emulator execution, target build, benchmark or firmware produced. No GitHub Actions used.
