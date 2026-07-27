import soundfile as sf
from pathlib import Path

wav_file = "test.wav"

print(f"Проверяю файл: {wav_file}")
print(f"Существует: {Path(wav_file).exists()}")
print(f"Размер: {Path(wav_file).stat().st_size} байт")

try:
    data, samplerate = sf.read(wav_file)
    print(f"✅ Файл корректный!")
    print(f"   Частота дискретизации: {samplerate} Hz")
    print(f"   Длительность: {len(data) / samplerate:.2f} сек")
    print(f"   Каналы: {data.ndim}")
except Exception as e:
    print(f"❌ Ошибка чтения файла: {e}")