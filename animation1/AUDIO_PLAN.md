# Audio handoff — From Rule Images to a Running Controller

## Intended direction

- A scene-timed narration draft is in `VOICEOVER.md`; it adapts the screenplay rather than reading every on-screen label. Use one warm, clear, neutral English narrator with a measured, conversational delivery—curious and precise, never salesy. Preserve room for the source images, real Simulink screenshot, plots, and circuit diagram. Do not speed-read dense technical phrases.
- A measured instrumental pulse can carry the 169.565166667-second explainer if music is approved later. The music should feel curious and quietly assured: warm, restrained, lightly mechanical/electronic, with a simple evolving motif and a gradual harmonic lift. No vocals, lyrics, corporate anthem, aggressive trailer drums, or exaggerated “computer” effects. Aim around 90–96 BPM if composing to tempo; use a natural pulse rather than forcing every edit to the beat.
- Let the opening breathe beneath the title-first hold. Add a subtle pulse through OCR and vocabulary; keep the Simulink screenshot musically distinct but within the same bed; introduce a little more rhythmic detail for the FIS-to-C tables and fixed-point explanation; open the harmony over the membership curves; keep the ADC and Rule 41 beats precise and restrained; broaden gently as the centroid result routes through the PIC circuit; resolve without a loud sting on the separate final “Read the rules. Let the controller act.” / READ → INFER → DRIVE scene. Keep the score continuous across scene cuts and through speech pauses.
- The opening holds the main title alone for 1.1 seconds, then reveals the subtitle; if a track is later added, its first accent should respect that title-first pause.
- Sparse, quiet ticks may mark visible count/value arrivals and the sequential input/output signal paths in the integrated centroid/circuit scene; one low impact may mark the rule/output payoff. No fake mouse/keyboard sounds, synthesized chimes, or repeated generic whooshes.

## Current readiness

- The voiceover is approved by the user. Twelve active clips are mounted on one lane in `index.html`; take 10's residual ending phrase and redundant take 13 are omitted from the mix. The 169.565166667-second guide is `renders/voiceover-timing-preview.wav`; an 80 ms pause joins takes 10–11, and the retained closing scene remains silent. Original source takes remain unchanged.
- No user-provided audio files or reusable project/global voice/BGM candidates were found. `ffmpeg` and local Kokoro are available; no HeyGen sign-in or provider credentials are configured.
- CPU MusicGen dependencies are installed in `/home/marcos/.venvs/hyperframes-audio` (Python 3.11), but the music model download was stopped before completion and no music was generated. The official [`facebook/musicgen-small` model card](https://huggingface.co/facebook/musicgen-small) identifies the model as **CC BY-NC 4.0** (non-commercial) and says it is intended for AI music-generation research; confirm this film is non-commercial and attribution is acceptable before proceeding with that model, or choose another permitted music source.
- The current preview has narration only: no music or sound effects have been added. Do not generate/add music until the user returns to that decision, and do not silently switch to an unrelated voice/track.

## Handoff before final preview/render

1. Narration and narrator delivery are approved; no further VO approval is pending.
2. The user approved the mounted Kokoro narration and the shortened OCR line. No more VO approval is pending.
3. Confirm the soundtrack license route before MusicGen generation: confirm this use is non-commercial and CC BY-NC 4.0 attribution is acceptable, or choose a different permitted music source.
4. If the user returns to the music decision, select/confirm an instrumental bed; inspect its opening and later phrases, measure duration, edit/loop plan, loudness and true peak before locking beats. Keep a single continuous bed across the 169.565166667-second cut.
5. The narration is already mounted contiguously and the standalone guide has been rebuilt; do not invent word-level timestamps. If music is later added, duck it under speech and restore it gently in the brief opening and closing holds; carve the music only if needed for intelligibility.
6. Resolve only action-tied SFX actually used; keep them on their own edit lane and align accents just after the visible action. Preserve quiet gaps; avoid generic UI/electrical sounds.
7. Verify the final mix after render with HyperFrames audio inspection. Report it as measured, not heard, unless a person listens to it.

Visual animation can proceed while this handoff is pending, but soundtrack integration and final delivery render remain pending.