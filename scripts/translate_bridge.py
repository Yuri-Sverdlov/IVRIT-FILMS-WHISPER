"""
translate_bridge.py — получает ивритский текст из stdin,
переводит на русский через OpenRouter (Gemini Flash),
выводит результат в stdout.

Запуск: echo "текст на иврите" | python scripts/translate_bridge.py
"""
import sys
from openai import OpenAI

API_KEY_PATH = r"G:\AI\_MY_PROGRAMMING\HERMES-AGENT\.openrouter_key"

with open(API_KEY_PATH) as f:
    api_key = f.read().strip()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

system_prompt = {
    "role": "system",
    "content": (
        "Ты — синхронный переводчик. "
        "Переводи входящую речь с иврита на русский язык. "
        "Максимально быстро и точно. "
        "Без комментариев. Только перевод. "
        "Сохраняй пунктуацию оригинала."
    )
}

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        response = client.chat.completions.create(
            model="google/gemini-3.5-flash",
            messages=[
                system_prompt,
                {"role": "user", "content": f"Переведи с иврита на русский: {line}"}
            ],
            temperature=0.1,
            max_tokens=512,
        )
        translation = response.choices[0].message.content.strip()
        print(translation, flush=True)
    except Exception as e:
        print(f"[ОШИБКА] {e}", flush=True)
