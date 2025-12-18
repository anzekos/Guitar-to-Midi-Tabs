import librosa
import numpy as np

# Slovar not (frekvence so v Hz)
NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 
              'F#', 'G', 'G#', 'A', 'A#', 'B']

def freq_to_note(freq):
    """
    Pretvori frekvenco (Hz) v ime note (npr. 146 Hz -> D3).
    """
    if freq <= 0:
        return "Unknown"
    
    # formula: midi = 69 + 12*log2(freq/440Hz)
    try:
        midi_number = int(round(69 + 12 * np.log2(freq / 440.0)))
        note_name = NOTE_NAMES[midi_number % 12]
        octave = midi_number // 12 - 1  # MIDI octave offset
        return f"{note_name}{octave}"
    except:
        return "Unknown"

def detect_pitch(filename):
    """
    Naloži audio datoteko in vrne povprečno osnovno frekvenco + ime note.
    """
    try:
        y, sr = librosa.load(filename, sr=22050)
        
        # pitch detection z YIN algoritmom
        f0 = librosa.yin(y, fmin=50, fmax=1000, sr=sr)
        
        # odstrani None vrednosti
        f0 = f0[~np.isnan(f0)]
        
        # izračunaj povprečje (za stabilen rezultat)
        if len(f0) > 0:
            freq = np.median(f0)
            return freq, freq_to_note(freq)
        else:
            return 0, "Unknown"
    except Exception as e:
        print(f"Napaka pri obdelavi zvoka: {e}")
        return 0, "Unknown"