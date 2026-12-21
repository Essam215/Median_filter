import numpy as np
import scipy.io.wavfile as wavfile
from scipy.signal import wiener

fs, noisy_signal = wavfile.read("C:\Users\EsaamEldeen.Omasa\Desktop\python-Projects\Median_filter\noisy_audio.wav")
fs, noisy_signal = wavfile.read("noisy_audio.wav")

noisy_signal = noisy_signal / np.max(np.abs(noisy_signal))

filtered_signal = wiener(noisy_signal, noise=1e-1)

filtered_signal = (filtered_signal * 32767).astype(np.int16)

wavfile.write("filtered_audio.wav", fs, filtered_signal)