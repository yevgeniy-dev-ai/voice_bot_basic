import whisper
from pathlib import Path

print("Тестирую Whisper...")

try:
    model = whisper.load_model("base")
    print("✅ Модель загружена")

    # Попробуй разные варианты пути
    audio_path = str(Path("test.wav").absolute())
    print(f"Путь: {audio_path}")

    result = model.transcribe(audio_path, language="en")
    print(f"✅ Распознано: {result['text']}")
except Exception as e:
    print(f"❌ Ошибка: {e}")
    import traceback

    traceback.print_exc()