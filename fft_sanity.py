import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import rfft, rfftfreq

# 1. Signal parameters
fs = 1000              # Sampling rate (Hz)
T = 1.0                # Duration (seconds)
N = int(fs * T)        # Total samples
t = np.linspace(0, T, N, endpoint=False)

# 2. Generate 50 Hz + 120 Hz sine waves + Gaussian noise
rng = np.random.default_rng(42)
clean = 1.0 * np.sin(2 * np.pi * 50 * t) + 0.6 * np.sin(2 * np.pi * 120 * t)
noisy = clean + rng.normal(0, 0.8, size=N)

# 3. Compute one-sided FFT and normalize amplitudes
freqs = rfftfreq(N, d=1/fs)
mag = (2.0 / N) * np.abs(rfft(noisy))

# 4. Print top 2 detected frequencies
top_idx = np.argsort(mag)[-2:][::-1]
for idx in top_idx:
    print(f"Peak at {freqs[idx]:.1f} Hz -> Amplitude: {mag[idx]:.2f}")

# 5. Plot time domain (first 100 ms) vs. frequency domain
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 6))

ax1.plot(t[:100] * 1000, noisy[:100], label="Noisy Signal", alpha=0.8)
ax1.plot(t[:100] * 1000, clean[:100], label="Clean Signal", linewidth=1.5)
ax1.set_title("Time Domain (First 100 ms)")
ax1.set_xlabel("Time (ms)")
ax1.set_ylabel("Amplitude")
ax1.legend()
ax1.grid(True)

ax2.plot(freqs, mag)
ax2.set_title("Frequency Domain (One-Sided FFT)")
ax2.set_xlabel("Frequency (Hz)")
ax2.set_ylabel("Magnitude")
ax2.set_xlim(0, 250)
ax2.grid(True)

plt.tight_layout()
plt.savefig("fft_sanity.png", dpi=150)
plt.show()
