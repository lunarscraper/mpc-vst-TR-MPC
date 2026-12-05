# Vendored: schwung-8W8
Upstream: https://github.com/athousanddetails/schwung-8W8 at 94aa2716d4c2e5851fc7c5dbb4c17adfd133c997 (GPL-3.0). Copied unmodified, except for the local changes below.

## Local changes

**Punch kick** (a second bass drum model, not part of schwung-8W8):
- `src/dsp/sc808_bd_punch.h` (new): one phase-reset oscillator under a pitch envelope, with harmonics, pulse, noise, gate, envelope compression and a one-knob EQ.
- `src/dsp/sc808_engine.cpp`: `bd_model` picks the voice at trigger time; both models feed the one kick lane. With `bd_model` at its default (808) the output is bit-identical to upstream.
- `scripts/gen_params.py`: eight parameters (`bd_pitch`, `bd_pdecay`, `bd_harm`, `bd_pulse`, `bd_noise`, `bd_gate`, `bd_comp`, `bd_model`) registered after everything that existed, so no state-blob slot and no VST parameter index moves. `src/dsp/sc808_params.h` and `module.mpc.json` are regenerated from it.
- `src/tools/loadtest.c`: a "Punch kick" section.
- `layout.conf`: since the merge with upstream 1.1.1, the PUNCH KICK panel sits on the free fourth plate of the FX/MASTER page (`images/plate_pg5.svg`: that plate titled like the others, the title live text) with its own Q-Link page; the other pages are upstream's.

The Move-side files (`ui_chain.js`, `web_ui.html`, `help.json`) are not updated for the new page.

## Local change: STEMS (this fork, 1.2.0)

- `src/dsp/sc808_engine.cpp` / `.h`: `sc808_set_stem()`; with a buffer set, render also writes each voice's post-fader
  sample, the reverb and delay returns, the master compressor's gain and VOLUME there. The output is unchanged, bit for
  bit (checked against the unmodified engine). The wet returns and the glue are computed into named values first; the
  arithmetic and its order are the same.
- `src/dsp/sc808_plugin.cpp`: `trstem_*()`, the kit's name and voices for `src/mpc_pads_engine.c`, which records them.

## Local change: NOTES and the upstream skin (this fork, 1.3.0)

- Skin: sd88me/mpc-vst-TR-MPC's realistic 808 panel (`tools/drum_skin.py`, `skin/style.py`, `art/`, November 2026),
  extended in `skin/style.py` with this fork's pages: STEMS on FX/MASTER, PUNCH (the Punch kick, which the voice page no
  longer shows) and NOTES. Labels baked with Liberation Sans where Helvetica was not available (same metrics).
- NOTES: `ports/common/mpc_pads_engine.c` built with `-DTR_NOTE_MAP=1` (vst.json cflags; the other kits build without
  it and behave as before): params `note_<v>`, `learn_<v>`, `notes_c1`, `notes_gm`, `note_in` after STEMS
  (`tools/extract_module.py --notes ...`), saved as " #notes=..." after the STEMS tail of the state. `src/dsp/sc808_plugin.cpp`
  gains `trnote_engine_note()`: the voice is played through its Move pad note (68-95), which reaches it whatever
  note_map is set to.
- The DSP stays at schwung-8W8 1.5.0 (94aa271): 1.5.1 renames files and changes licence wording and comments only;
  the sound is the same.
- Release workflow pinned to open-mpc/mpc-vst-plugins 70c1623 (sd88me's pin for its 8W8 1.1.1), which has
  `mpc_engine_changed()` (LEARN reports the note it took) and `dynamic_display` (the note's name under its knob).
