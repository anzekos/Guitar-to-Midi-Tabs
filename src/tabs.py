import numpy as np

STRINGS = {
    6: 82.41,   # E2
    5: 110.00,  # A2
    4: 146.83,  # D3
    3: 196.00,  # G3
    2: 246.94,  # B3
    1: 329.63   # E4
}

MAX_FRET = 20

def possible_tabs(freq, tolerance=2.0):
    """
    Vrne vse (struna, prečka, frekvenca), ki ustrezajo dani frekvenci.
    tolerance = koliko Hz razlike še štejemo kot veljavno
    """
    matches = []
    for string, base_freq in STRINGS.items():
        for fret in range(MAX_FRET + 1):
            f = base_freq * (2 ** (fret / 12))
            if abs(f - freq) <= tolerance:
                matches.append((string, fret, f))
    
    # If no matches found, return the closest match
    if not matches:
        best_match = None
        min_diff = float('inf')
        for string, base_freq in STRINGS.items():
            for fret in range(MAX_FRET + 1):
                f = base_freq * (2 ** (fret / 12))
                diff = abs(f - freq)
                if diff < min_diff:
                    min_diff = diff
                    best_match = (string, fret, f)
        if best_match:
            matches.append(best_match)
    
    return matches

def cost(prev, curr):
    """
    Strošek prehoda iz ene pozicije v drugo:
    - razdalja med prečkami šteje več
    - velika razlika med strunami tudi šteje
    - prednost imajo odprte strune (fret 0)
    """
    if prev is None:
        # For the first note, prioritize open strings and lower frets
        string, fret, _ = curr
        base_cost = fret * 2  # Higher penalty for higher frets
        if fret == 0:
            base_cost -= 10  # Big bonus for open strings
        return base_cost
    
    (s1, f1, _) = prev
    (s2, f2, _) = curr
    
    # Calculate transition cost
    transition_cost = abs(f1 - f2) + abs(s1 - s2) * 0.5
    
    # Add bonus for open strings
    if f2 == 0:
        transition_cost -= 5  # Bonus for ending on an open string

    print(f"Transition from {prev} to {curr} costs {transition_cost}")
    
    return transition_cost