# 8W8 for MPC / Force

MPC OS VST plugin port of [8W8](https://github.com/athousanddetails/schwung-8W8) by athousanddetails (TR-808 style drum machine). Manufacturer: athousanddetails. GPL-3.0, see `LICENSE` and `THIRD_PARTY.md` (if present) and `VENDORED.md`. The DSP is the upstream's, unmodified; this folder adds the MPC wrapper settings (`vst.json`), the skin (`layout.conf`) and a MIDI pad-note remap (`src/mpc_pads_engine.c`).

- **Voices:** 16 voices (pads 1-16). By default pad n plays voice n (MIDI notes 36-51, C1 upward; or 0-15 from the drum-pad layout); since 1.3.0 every voice's note can be changed on the NOTES page.
- **Skin:** the 808-style panel drawn by `tools/drum_skin.py` (`skin/style.py`): four voice pages, FX/MASTER (with STEMS), PUNCH (the Punch kick) and NOTES.
- **NOTES (1.3.0, this fork):** each voice's MIDI note can be set (knob, LEARN, or the C1 / GM layouts); a note no voice has is ignored. See the main README, "NOTES".

## Optional: 16-pad drum layout (firmware patch)

Out of the box MPC shows this plugin with the keyboard (melodic) pad layout. There is an **optional, advanced** patch for MPC OS 3.9.1.2 that gives it the 16-pad drum layout. It modifies Akai's factory `/usr/bin/MPC`, is not part of the normal plugin install or release, and is a separate standalone script with warnings, backups and an uninstall: see [tools/mpc_patch in mpc-vst-plugins](https://github.com/sd88me/mpc-vst-plugins/tree/main/tools/mpc_patch). Read the warnings there before using it.
