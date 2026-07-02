# Test Report: IVRIT-FILMS-WHISPER Pipeline

> Дата: 2026-07-01
> Файл теста: `CCC1.mp4` (4 мин, иврит, AAC 48кГц)

---

## Результаты

| Компонент | Статус | Описание |
|-----------|--------|----------|
| **ASR** (WhisperLiveKit base + CUDA) | ✅ | REST API `/v1/audio/transcriptions` — иврит распознан |
| **Перевод** (Gemini Flash / OpenRouter) | ✅ | `translate_bridge.py` — иврит→русский |
| **TTS** (piper-tts, ru_RU-irina-medium) | ✅ | `output/test_translate_tts.wav` (129 KB) |
| **Извлечение звука** (ffmpeg) | ✅ | AAC 48кГц → WAV 16кГц моно |

## Процедура

```bash
# 1. Извлечение WAV из MP4
ffmpeg -i CCC1.mp4 -ar 16000 -ac 1 -sample_fmt s16 output/ccc1_test.wav

# 2. Транскрипция через WLK REST API
curl -X POST http://localhost:8000/v1/audio/transcriptions \
  -F "file=@output/ccc1_test.wav" -F "language=he"

# 3. Перевод через Gemini Flash
echo "<ивритский текст>" | python scripts/translate_bridge.py

# 4. TTS через piper
echo "<русский текст>" | python -m piper \
  -m voices/ru_RU-irina-medium.onnx \
  -c voices/ru_RU-irina-medium.onnx.json \
  -f output/result.wav
```

## Транскрипция (иврит)

```
ומצטייפה למיצב 22 נפקעת מחוסת אליווי ושלום טוב...
[весь 4-минутный файл транскрибирован успешно]
```

## Перевод (русский)

```
"этот день начался очень тяжело — два убийства..."
```

## Артефакты

- `output/ccc1_test.wav` — аудио 16кГц моно (из CCC1.mp4)
- `output/test_translate_tts.wav` — синтезированная речь

## Замечания

- WLK `--target-language` помечен как **Not functional yet** — не используется
- Оркестратор (`pipeline_orchestrator.py --mic`) не даёт вывода в фоновом режиме — требуется отладка
- NLLB fallback (Шаг 9) не реализован
