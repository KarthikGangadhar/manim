# Audio Narration in ManimGL Scenes

This document explains how narrated audio was integrated into the ManimGL animation scenes in this project, and the exact steps needed to reproduce or extend it.

---

## Overview

ManimGL supports embedding audio into exported video via `self.add_sound()`. When a scene is exported with the `-o` flag, ManimGL uses **FFmpeg** to mux the audio track(s) into the output `.mp4`. Audio is **not** played in the interactive (live) window — it only appears in the exported file.

In this project, narration MP3 files are pre-generated using **gTTS (Google Text-to-Speech)** and stored in the `sounds/` directory. Each scene calls `self.add_sound()` at key moments to sync speech with the animation.

---

## Prerequisites

### 1. FFmpeg
FFmpeg must be installed and available on your `PATH`. Install via Homebrew:

```bash
brew install ffmpeg
```

Verify:
```bash
ffmpeg -version
```

### 2. gTTS
gTTS must be installed in the project's Python virtual environment:

```bash
.venv/bin/pip install gTTS
```

> ⚠️ **Important**: Always use `.venv/bin/python3.11` (not the system `python3` or `python`). The system Python on macOS may be 3.9 (Xcode) and will not see the venv packages.

### 3. LaTeX (for running scenes)
BasicTeX is required for rendering math formulas. If not already set up:

```bash
brew install --cask basictex
```

Add LaTeX to your PATH before running ManimGL:

```bash
eval "$(/usr/libexec/path_helper)"
```

Or add it permanently to `~/.zshrc`:

```bash
echo 'eval "$(/usr/libexec/path_helper)"' >> ~/.zshrc
source ~/.zshrc
```

---

## Step 1 — Generate Narration Audio

Run the narration generator script:

```bash
.venv/bin/python3.11 generate_narration.py
```

This creates the following MP3 files in the `sounds/` directory:

| File | Used In | Content |
|------|---------|---------|
| `geo_intro.mp3` | `GeometricSeries` | Introduces the geometric series |
| `geo_converge.mp3` | `GeometricSeries` | Explains convergence to 2 |
| `basel_intro.mp3` | `BaselProblem` | Introduces the Basel problem |
| `basel_converge.mp3` | `BaselProblem` | Explains convergence to π²/6 |
| `leibniz_intro.mp3` | `LeibnizPi` | Introduces the Leibniz formula |
| `leibniz_converge.mp3` | `LeibnizPi` | Explains convergence to π/4 |
| `fourier_intro.mp3` | `FourierSeries` | Introduces Fourier series |
| `fourier_n1.mp3` | `FourierSeries` | N=1 term commentary |
| `fourier_n3.mp3` | `FourierSeries` | N=3 terms commentary |
| `fourier_n7.mp3` | `FourierSeries` | N=7 terms commentary |
| `fourier_n39.mp3` | `FourierSeries` | N=39 terms commentary |

> The `sounds/` directory is committed to the repository so you do not need to re-generate unless you want to change the narration text. If you do, just edit `generate_narration.py` and re-run it.

---

## Step 2 — How `self.add_sound()` Works

### Signature
```python
self.add_sound(sound_file, time_offset=0, gain=None)
```

| Parameter | Description |
|-----------|-------------|
| `sound_file` | Filename **without extension**, relative to the `sounds/` directory (ManimGL appends `.mp3` automatically) |
| `time_offset` | Seconds to delay playback from the current animation time (default `0`) |
| `gain` | Optional volume gain in dB |

ManimGL resolves audio files from the path configured in `default_config.yml` under `directories.sounds`, which defaults to `./sounds/`.

### Usage Pattern

Call `self.add_sound()` **just before** the animation you want narrated, then use `self.wait()` long enough for the audio to finish before moving on:

```python
self.add_sound("geo_intro", time_offset=0)   # start narration
self.play(Write(title))                        # animation plays simultaneously
self.wait(4)                                   # wait for narration to finish
```

> ⚠️ If the scene ends before the audio clip finishes, the audio will be cut off in the exported video. Always ensure `self.wait()` duration ≥ audio clip length.

---

## Step 3 — Export with Audio

Audio is **only embedded** when you export to a file using the `-o` flag:

```bash
eval "$(/usr/libexec/path_helper)"
.venv/bin/manimgl my_scenes.py <SceneName> -o
```

Output is saved to:
```
videos/<SceneName>.mp4
```

### Export All Scenes at Once

```bash
eval "$(/usr/libexec/path_helper)"
for scene in HelloWorld BouncingBall PythagoreanTheorem SineWave GeometricSeries BaselProblem LeibnizPi FourierSeries; do
    .venv/bin/manimgl my_scenes.py $scene -o
done
```

### Interactive Mode (no audio)

```bash
eval "$(/usr/libexec/path_helper)"
.venv/bin/manimgl my_scenes.py <SceneName>
```

The live window renders without audio.

---

## Step 4 — Adding Narration to a New Scene

1. **Write your narration text** and add it to `generate_narration.py`:

```python
narrations = {
    "my_scene_intro": "Welcome to my new scene.",
    "my_scene_end":   "And that concludes the demonstration.",
}
```

2. **Re-run the generator**:
```bash
.venv/bin/python3.11 generate_narration.py
```

3. **Call `self.add_sound()` in your scene**:
```python
class MyScene(Scene):
    def construct(self):
        self.add_sound("my_scene_intro", time_offset=0)
        self.play(Write(some_text))
        self.wait(5)
        # ... more animations ...
        self.add_sound("my_scene_end", time_offset=0)
        self.play(FadeOut(some_text))
        self.wait(4)
```

4. **Export**:
```bash
eval "$(/usr/libexec/path_helper)"
.venv/bin/manimgl my_scenes.py MyScene -o
```

---

## Troubleshooting

### `FileNotFoundError: sounds/xyz.mp3`
- Run `generate_narration.py` first.
- Check that `sounds/` directory exists and contains the expected files.
- Verify `default_config.yml` has `sounds_dir: sounds` (or the correct path).

### Audio missing from exported video
- Make sure you used the `-o` flag (not interactive mode).
- Confirm FFmpeg is installed: `ffmpeg -version`.

### gTTS `ModuleNotFoundError`
- Use `.venv/bin/python3.11 generate_narration.py`, **not** `python3`.
- Re-install if needed: `.venv/bin/pip install gTTS`.

### Audio cuts off early
- Increase the `self.wait()` duration after the `self.add_sound()` call.
- Check actual audio length with: `ffprobe sounds/my_clip.mp3`.

---

## File Structure Reference

```
manim/
├── generate_narration.py   # Script to generate all narration MP3s via gTTS
├── my_scenes.py            # All 8 animated scenes with self.add_sound() calls
├── sounds/                 # Pre-generated narration audio files
│   ├── geo_intro.mp3
│   ├── geo_converge.mp3
│   ├── basel_intro.mp3
│   ├── basel_converge.mp3
│   ├── leibniz_intro.mp3
│   ├── leibniz_converge.mp3
│   ├── fourier_intro.mp3
│   ├── fourier_n1.mp3
│   ├── fourier_n3.mp3
│   ├── fourier_n7.mp3
│   └── fourier_n39.mp3
├── videos/                 # Exported .mp4 files (generated, not committed)
└── AUDIO_NARRATION.md      # This document
```
