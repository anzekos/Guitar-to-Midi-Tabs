import math
from typing import List, Tuple, Optional

# Preprosta util funkcija: frekvenca -> MIDI note (zaokroženo)
def freq_to_midi(freq: float) -> int:
    if freq is None or freq <= 0:
        # return a value that's unlikely to match any open note
        return -1000
    return int(round(69 + 12 * math.log2(freq / 440.0)))

# Ustvari fretboard: seznam (string_index [1..6], fret, midi_note)
# Popravek: string 1 bo sedaj najvišja struna (npr. E4), string 6 najnižje (E2),
# kar ustreza običajnemu številčenju kitarskih strun.
def build_fretboard(tuning_midi: List[int], max_fret: int = 20) -> List[Tuple[int,int,int]]:
    board = []
    # enumerate reversed tuning so that index 1 = highest string (E4)
    for s_idx, open_midi in enumerate(reversed(tuning_midi), start=1):
        for fret in range(0, max_fret + 1):
            board.append((s_idx, fret, open_midi + fret))
    return board

# Najdi vse pozicije, ki ustrezajo target_midi
def find_positions(board: List[Tuple[int,int,int]], target_midi: int) -> List[Tuple[int,int,int]]:
    return [p for p in board if p[2] == target_midi]

# Stroškovna funkcija za pozicijo
def score_position(pos: Tuple[int,int,int],
                   prev_pos: Optional[Tuple[int,int,int]],
                   next_positions: List[Tuple[int,int,int]],
                   initial_open_bonus: float = 2.0,
                   prev_high_fret_threshold: int = 7) -> float:
    string, fret, _ = pos

    # osnovni strošek: linearno glede na fretanost + lahka preferenca za srednje strune
    base_cost = fret * 1.0 + (0.0 if string in (3,4) else 0.2)

    # bonus za prazno struno (če je prazna prečka)
    open_bonus = -initial_open_bonus if fret == 0 else 0.0

    # prehodni strošek od prejšnje pozicije (če obstaja)
    transition = 0.0
    if prev_pos is not None:
        prev_s, prev_f, _ = prev_pos
        # razdalja kot absolutna razlika fretov in kazen za menjavo strune
        transition = abs(fret - prev_f) * 0.7 + (0.5 if prev_s != string else 0.0)

    # lookahead: oceni minimalno razdaljo do naslednje note (če je podana)
    lookahead_penalty = 0.0
    if next_positions:
        # poiščemo najbližjo pozicijo naslednje note glede na fret razdaljo in menjavo strune
        min_dist = min(abs(fret - np_pos[1]) + (0.5 if string != np_pos[0] else 0.0) for np_pos in next_positions)
        # kazen narašča s to razdaljo; če je izbrana pozicija odprta in min_dist velika, to zniža bonuse
        lookahead_penalty = min_dist * 0.9

    # Če ni prejšnje note (ali prejšnje niso visoke), obravnavaj open_bonus kot veljaven;
    # če je bila predhodna visoka prečka, odstrani začetni bonus (simulacija zgodnjega legata)
    prev_high_adjust = 0.0
    if prev_pos is not None:
        if prev_pos[1] >= prev_high_fret_threshold:
            prev_high_adjust = abs(open_bonus)  # odstranimo bonus

    total = base_cost + transition + lookahead_penalty + open_bonus + prev_high_adjust
    return total

# Glavna funkcija: izberi najboljšo pozicijo za target frekvenco
def choose_best_position(freq: float,
                         prev_pos: Optional[Tuple[int,int,int]] = None,
                         prev_high_fret_threshold: int = 7,
                         next_freqs: Optional[List[float]] = None) -> Tuple[int,int,int]:
    # standardna uglašenost v MIDI: E2 A2 D3 G3 B3 E4
    tuning_notes = [40, 45, 50, 55, 59, 64]  # MIDI številke za E2..E4
    board = build_fretboard(tuning_notes, max_fret=20)
    target_midi = freq_to_midi(freq)
    candidates = find_positions(board, target_midi)
    if not candidates:
        # če ni točno ujemanja, poiščemo najbližji pitch (lahka nadgradnja)
        # preprosto vrnemo najbližjo po višini
        candidates = sorted(board, key=lambda p: abs(p[2] - target_midi))[:6]

    # pripravimo naslednje pozicije za lookahead, če so podane
    next_positions = []
    if next_freqs:
        for nf in next_freqs:
            nm = freq_to_midi(nf)
            next_positions.extend(find_positions(board, nm))
        if not next_positions:
            # če ni natančnih ujemanj, omejimo na nekaj najbližjih
            next_positions = sorted(board, key=lambda p: abs(p[2] - freq_to_midi(next_freqs[0])))[:6]

    # če ni prejšnjih not, uporabimo open bonus; sicer preverimo, če je bila predhodna visoka prečka
    initial_open_bonus = 2.0
    prev_for_scoring = prev_pos
    if prev_pos is not None and prev_pos[1] >= prev_high_fret_threshold:
        # če smo prej igrali visoko, ukinemo open bonus
        initial_open_bonus = 0.0

    best = min(candidates, key=lambda p: score_position(p, prev_for_scoring, next_positions, initial_open_bonus, prev_high_fret_threshold))
    return best

# Primer uporabe:
if __name__ == "__main__":
    # cilj: D3 (146.83 Hz)
    target_freq = 146.83
    # primer: ni predhodnih not (prva nota) in naslednja nota je npr. A3
    chosen = choose_best_position(target_freq, prev_pos=None, next_freqs=[220.0])  # A3 = 220 Hz
    print("Izbrana pozicija (string, fret, midi):", chosen)