# AGENTS — IVRIT-FILMS-WHISPER

## Роли

### Архитектор (default profile, deepseek-v4-flash)
- Проектирует архитектуру
- Пишет TASK.md
- Проверяет REPORT.md
- Работает в этом чате (Desktop Hermes / Dashboard)

### Кодер (coder profile, gemini-3.5-flash)
- Читает TASK.md
- Выполняет шаги: установка, настройка, тестирование
- Пишет REPORT.md
- Работает в терминале WinSurf: `hermes --profile coder`

## Правила взаимодействия

1. Кодер не проектирует — только исполняет
2. Если задание невыполнимо — написать в REPORT.md почему
3. Все пути — абсолютные (G:\...)
4. После выполнения каждого шага — писать промежуточный результат в REPORT.md
