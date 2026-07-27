\# Voice Assistant Pipeline (ASR → LLM → TTS)



Первый проект из серии разработки голосовых ИИ-ассистентов для автоматизации телефонии и клиентского сервиса. 



\## 📝 Описание проекта

Скрипт реализует последовательный конвейер (pipeline) обработки человеческой речи в режиме реального времени. Проект демонстрирует базовые принципы интеграции ИИ-моделей разного типа (распознавание, мышление, синтез) в единую экосистему.



\### Архитектура пайплайна:

1\. \*\*ASR (Automatic Speech Recognition)\*\*: Локальная модель \*\*OpenAI Whisper (base)\*\* принимает аудиофайл формата `.wav` (16kHz, mono) и преобразует его в текст.

2\. \*\*LLM (Large Language Model)\*\*: Текст отправляется через сверхбыстрое API \*\*Groq\*\* в модель \*\*Llama 3.3 70B\*\*. Модель обрабатывает запрос и генерирует лаконичный текстовый ответ.

3\. \*\*TTS (Text-to-Speech)\*\*: Текст ответа передается в API \*\*ElevenLabs (модель eleven\_flash\_v2\_5)\*\*, которая за доли секунды синтезирует реалистичный человеческий голос и сохраняет его в рабочий файл `output.mp3`.



\## 🛠️ Стек технологий

\* \*\*Language\*\*: Python 3.12

\* \*\*ASR\*\*: OpenAI Whisper (Local Inference)

\* \*\*LLM\*\*: Groq Cloud API (Llama-3.3-70b-versatile)

\* \*\*TTS\*\*: ElevenLabs API (Eleven Flash v2.5)

\* \*\*Audio Processing\*\*: FFmpeg



\## 🚀 Инструкция по запуску



\### 1. Подготовка окружения

Убедитесь, что в вашей системе установлен утилита `ffmpeg`.

```bash

python -m venv venv

source venv/bin/activate  # Для Windows: venv\\Scripts\\activate

pip install -r requirements.txt

```



\### 2. Настройка ключей

Создайте файл `.env` в корневой папке проекта:

```env

GROQ\_API\_KEY=your\_groq\_api\_key

ELEVENLABS\_API\_KEY=your\_elevenlabs\_api\_key

```



\### 3. Запуск конвейера

Положите тестовый файл `test.wav` в корень папки и выполните:

```bash

python voice\_bot\_basic.py test.wav

```

Результат будет сохранен на диске как `output.mp3`.



