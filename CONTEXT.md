# IVRIT-FILMS-WHISPER

> Проект: синхронный перевод иврит → русский для просмотра фильмов
> Дата создания: 2026-07-01
> Архитектор: Hermes default (deepseek-v4-flash)
> Исполнитель: Hermes coder (gemini-3.5-flash)

## Цель

Собрать на ПК (RTX 4060, Windows 10) систему, которая захватывает звук фильма
(ПК или ТВ), распознаёт иврит, переводит на русский через LLM и озвучивает в наушники.

## Архитектура

```
Источник звука → WhisperLiveKit (ASR) → Gemini Flash (перевод) → piper-tts (озвучка) → наушники
```

Два сценария:
- **ПК:** WASAPI loopback (системный звук)
- **ТВ в другой комнате:** Android микрофон → WebSocket → ПК → обратно в наушники

## Железо

- GPU: NVIDIA RTX 4060 (8GB VRAM)
- CPU: Intel i9-13900
- Python 3.11.7, CUDA 13.0

## Связанные файлы

- `G:\AI\_MY_PROGRAMMING_IVRIT\deploy-playbook.md` — полная архитектура
- `tasks/TASK.md` — текущее задание для кодера
- `tasks/REPORT.md` — отчёт кодера о выполнении
- `scripts/` — скрипты пайплайна
- `output/` — тестовые файлы (wav, логи)
