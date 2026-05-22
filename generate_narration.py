"""
Run this script once to generate all narration MP3 files:
    .venv/bin/python3 generate_narration.py
"""
from gtts import gTTS
import os

SOUNDS_DIR = "sounds"
os.makedirs(SOUNDS_DIR, exist_ok=True)

narrations = {
    # GeometricSeries
    "geo_intro": (
        "Let's visualize the geometric series. "
        "We're summing one half to the power of n, for n starting at zero."
    ),
    "geo_converge": (
        "Each colored box is exactly half the size of the previous one. "
        "Together they fill the entire rectangle, "
        "proving the sum converges to exactly 2."
    ),

    # BaselProblem
    "basel_intro": (
        "This is the Basel problem, one of the most famous results in mathematics. "
        "We're summing one over n squared, for all positive integers n."
    ),
    "basel_converge": (
        "Watch the partial sums creep toward the red line. "
        "Euler proved in 1734 that this infinite sum equals pi squared over 6, "
        "approximately 1.6449."
    ),

    # LeibnizPi
    "leibniz_intro": (
        "The Leibniz formula for pi. "
        "We alternate adding and subtracting fractions with odd denominators."
    ),
    "leibniz_converge": (
        "The yellow dot zigzags on the number line, "
        "jumping right, then left, then right again, each time getting closer. "
        "This sum converges to pi over 4."
    ),

    # FourierSeries
    "fourier_intro": (
        "The Fourier series. "
        "We can approximate any periodic function using only sine waves."
    ),
    "fourier_n1": "With just one term, we get a simple sine wave.",
    "fourier_n3": "Adding the third harmonic, the shape starts to square off.",
    "fourier_n7": "By the seventh harmonic, the square wave is clearly emerging.",
    "fourier_n39": (
        "With 39 terms, the approximation is remarkably close to a perfect square wave. "
        "This is the magic of Fourier series."
    ),
}

print("Generating narration audio files...")
for name, text in narrations.items():
    path = os.path.join(SOUNDS_DIR, f"{name}.mp3")
    tts = gTTS(text=text, lang="en", slow=False)
    tts.save(path)
    print(f"  ✓ {path}")

print(f"\nDone! {len(narrations)} files saved to '{SOUNDS_DIR}/'")
