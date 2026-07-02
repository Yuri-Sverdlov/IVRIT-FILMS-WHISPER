# IVRIT-FILMS-WHISPER — синхронный перевод иврит → русский

> Пайплайн для просмотра фильмов на иврите с синхронным переводом на русский язык.
> Локально на ПК, через WhisperLiveKit (ASR) + Gemini Flash (перевод) + piper-tts (озвучка).

---

## Архитектура

```
Источник звука → WASAPI loopback → WhisperLiveKit ASR
                                       ↓
                              translate_bridge.py (Gemini Flash)
                                       ↓
                              piper-tts (русский голос)
                                       ↓
                                    Наушники
```

## Сценарии использования

| Сценарий | Описание |
|----------|---------|
| **🏠 Дома на ПК** | Захват системного звука через WASAPI loopback → перевод в наушники |
| **📺 ТВ в другой комнате** | Микрофон телефона → WebSocket на ПК → перевод обратно в наушники |

## Быстрый старт

```bash
# 1. Установка
pip install whisperlivekit sounddevice piper-tts openai websocket-client

# 2. ASR-сервер
wlk --model base --language he --host 0.0.0.0 --port 8000

# 3. Запуск пайплайна (в другом терминале)
python scripts/pipeline_orchestrator.py --mic          # через микрофон
python scripts/pipeline_orchestrator.py --loopback 14   # через системный звук
```

## Требования

- **ОС:** Windows 10+
- **GPU:** NVIDIA (RTX 4060 и выше, для быстрого ASR)
- **Python:** 3.11+
- **API ключ:** OpenRouter (Gemini Flash) — положить в `.openrouter_key`

## Статус

- ✅ ASR (WhisperLiveKit, модель base) — иврит распознаётся
- ✅ Перевод (Gemini Flash через OpenRouter)
- ✅ TTS (piper-tts, голос irina-medium)
- ⏳ NLLB fallback (локальный перевод без API) — в разработке
- ⏳ WebSocket-клиент для Android — в планах

## Структура проекта

```
├── scripts/
│   ├── translate_bridge.py         # Перевод через Gemini Flash
│   ├── pipeline_orchestrator.py    # Live-пайплайн
│   ├── test_audio_capture.py       # Диагностика WASAPI устройств
├── voices/                         # TTS-модели (скачиваются отдельно)
├── output/                         # Тестовые файлы
├── tasks/
│   ├── TASK.md                     # Текущее задание
│   ├── REPORT.md                   # Отчёт о выполнении
├── AGENTS.md                       # Устав для кодера
├── CONTEXT.md                      # Память проекта
└── README.md
```

## Связанные проекты

- [WhisperLiveKit](https://github.com/QuentinFuxa/WhisperLiveKit) — ASR-движок
- [piper-tts](https://github.com/rhasspy/piper) — синтез речи
- [OpenRouter](https://openrouter.ai) — API для LLM
