# Open Grand FM-1

Experimental physical-modeling piano firmware project for M-VAVE FM-1, inspired by Open Grand by Oliver Zhu.

## Status
Phase 0 — feasibility research. No firmware binary is available or approved for flashing.

## Requirements
- Offline operation, MIDI note velocity, sustain and piano presets.
- Preserve the original resonance behavior as far as technically possible; any sonic compromises require explicit approval.
- Verify upstream code and asset licenses before incorporating or distributing them.
- Develop and test through emulation first; no physical FM-1 is currently available.

## Feasibility gates
1. Identify exact hardware revision, SDK, toolchain, memory map, audio callback and firmware packaging requirements from upstream sources.
2. Verify emulator capabilities and distinguish functional emulation from cycle-accurate performance measurement.
3. Audit Open Grand source, resonance data, dependencies and licensing.
4. Measure flash/RAM footprint, worst-case audio workload, latency, polyphony and sustain behavior; compare rendered audio against the original.
5. Establish recovery procedure before producing any flashable candidate.
6. Require physical hardware validation before declaring a stable release.

## Development policy
This repository is public by owner decision. Use standard public GitHub-hosted runners for bounded automated tests. Never commit credentials. Do not modify unrelated repositories. No claims of hardware compatibility until verified.

## Credits
Oliver Zhu — original Open Grand project: https://github.com/o-zhu/open_grand

Potential emulator reference (compatibility not yet verified): https://github.com/stevez0r/fm-1
