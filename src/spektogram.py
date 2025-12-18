import librosa
import librosa.display
import matplotlib.pyplot as plt
import numpy as np

# 1. Naloži audio datoteko
#   - sr = 22050 pomeni, da bomo vse zvoke pretvorili na 22.050 Hz (standard za analizo)
#   - če želiš obdržati originalni sample rate, daj sr=None
y, sr = librosa.load("moja_kitara.wav", sr=22050)

print(f"Signal dolžina: {len(y)} vzorcev")
print(f"Sample rate: {sr} Hz")
print(f"Trajanje: {len(y)/sr:.2f} sekund")

# 2. Naredi "Short-Time Fourier Transform" (STFT)
#   - to je pretvorba, ki pokaže frekvence skozi čas (osnova za spektrogram)
D = np.abs(librosa.stft(y))

# 3. Pretvori v decibele, da bo bolj človeško berljivo
DB = librosa.amplitude_to_db(D, ref=np.max)

# 4. Nariši spektrogram
plt.figure(figsize=(12, 6))
librosa.display.specshow(DB, sr=sr, x_axis='time', y_axis='hz', cmap="magma")
plt.ylim(0, 1500)  # prikaži samo do 1500 Hz
plt.colorbar(format="%+2.0f dB")
plt.title("Spektrogram (omejen do 1500 Hz)")
plt.show()

