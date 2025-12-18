from guitar_path import choose_best_position

def solve_sequence(frequencies):
    """
    Najde optimalno tablaturiranje za dano zaporedje frekvenc.
    frequencies = seznam float frekvenc [Hz]
    Greedy pristop: za vsako noto izbere najboljšo pozicijo glede na prejšnjo in lookahead (naslednjo noto).
    """
    if not frequencies:
        return []
    
    result = []
    prev = None

    for i, freq in enumerate(frequencies):
        # pripravi lookahead: naslednja frekvenca (če obstaja)
        next_freqs = [frequencies[i+1]] if i + 1 < len(frequencies) else None

        # izberi najboljšo pozicijo z upoštevanjem prejšnje pozicije in lookahead
        best = choose_best_position(freq, prev_pos=prev, next_freqs=next_freqs)
        result.append(best)
        prev = best

        # kratek debug izpis (lahko odstraniš pozneje)
        try:
            s, fr, midi = best
            print(f"Freq {freq:.2f} Hz -> struna {s}, prečka {fr}, midi {midi}")
        except:
            print(f"Freq {freq:.2f} Hz -> best: {best}")

    return result