import sounddevice as sd
import soundfile as sf
import numpy as np

# Параметры записи
duration = 10  # 10 секунд
sample_rate = 16000  # Частота дискретизации

print("🎤 Начинаю запись...")
print("Скажи: 'Hello, what is the capital of France?'")
print("У тебя есть 10 секунд...")

# Записать звук
audio = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype='float32')
sd.wait()  # Ждём пока закончится запись

# Сохранить в файл
sf.write('test.wav', audio, sample_rate)
print("✅ Файл сохранён: test.wav")