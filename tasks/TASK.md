# TASK — активное задание (архитектор → кодер)

> **Перед выполнением** прочитай: `CONTEXT.md` → `AGENTS.md` → этот `TASK.md`.
> Отчёт — в `tasks/REPORT.md`.

---

## Задание — Push проекта на GitHub

Репозиторий: `https://github.com/Yuri-Sverdlov/IVRIT-FILMS-WHISPER` (уже создан, пуст)

1. Перейди в корень проекта:
```bash
cd /g/AI/_MY_PROGRAMMING_IVRIT/IVRIT-FILMS-WHISPER
```

2. Проверь `.gitignore` — он уже создан (исключает ключи, .mp4, .wav, voices/*.onnx)

3. Выполни:
```bash
git init
git remote add origin https://github.com/Yuri-Sverdlov/IVRIT-FILMS-WHISPER.git
git add -A
git status   # убедись, что не попали .openrouter_key, *.mp4, *.wav, voices/
git commit -m "init: IVRIT-FILMS-WHISPER — синхронный перевод иврит→русский"
git push -u origin main
```

4. Проверь: файлы появились на https://github.com/Yuri-Sverdlov/IVRIT-FILMS-WHISPER

---

## Важно
- `.openrouter_key`, `CCC1.mp4`, `CCC.mp4`, `AAA.ts`, `output/*.wav`, `voices/*.onnx` — **не коммитить** (уже в .gitignore)
- Если `git push` ругается на непустой remote: `git pull origin main --allow-unrelated-histories` перед push