from src.pitch_detection import detect_pitch
from src.sequence_solver import solve_sequence

if __name__ == "__main__":
    filename = "audio/moja_kitara.wav"  # <- tvoj posnetek

    # 1. zaznaj frekvenco iz posnetka
    freq, note = detect_pitch(filename)
    print(f"Prepoznana frekvenca: {freq:.2f} Hz ({note})")

    # 2. pošlji v sequence solver (kot seznam)
    freqs = [freq]
    best_tabs = solve_sequence(freqs)

    # 3. izpiši tablature
    print("Optimalno tablaturiranje:")
    for f, tab in zip(freqs, best_tabs):
        string, fret, actual = tab
        print(f"{f:.2f} Hz -> struna {string}, prečka {fret} (≈ {actual:.2f} Hz)")