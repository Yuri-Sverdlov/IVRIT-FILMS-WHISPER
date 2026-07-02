"""pipeline_orchestrator.py — ASR (ws) → Gemini Flash → piper-tts"""
import asyncio
import sys
import argparse
import subprocess
import websocket
import json
import sounddevice as sd
import numpy as np

WHISPER_WS = "ws://localhost:8000/asr"
TRANS    = [sys.executable, "scripts/translate_bridge.py"]
TTS_CMD  = [sys.executable, "-m", "piper", "-m", "voices/ru_RU-irina-medium.onnx", "-c", "voices/ru_RU-irina-medium.onnx.json", "-f", "-"]

def translate(he: str) -> str:
    r = subprocess.run(TRANS, input=he.encode(), capture_output=True, timeout=10)
    return r.stdout.decode().strip()

def speak(ru: str):
    r = subprocess.run(TTS_CMD, input=ru.encode(), capture_output=True, timeout=30)
    if not r.stdout:
        return
    import io
    import wave
    try:
        with wave.open(io.BytesIO(r.stdout)) as wf:
            sd.play(np.frombuffer(wf.readframes(wf.getnframes()), np.int16), wf.getframerate())
            sd.wait()
    except Exception as e:
        print(f"[TTS ОШИБКА] Не удалось воспроизвести звук: {e}", flush=True)

async def _run(dev=None):
    ws = websocket.WebSocket()
    print(f"Подключение к ASR WebSocket на {WHISPER_WS}...")
    try:
        ws.connect(WHISPER_WS)
        print("Успешно подключено к ASR серверу!")
    except Exception as e:
        print(f"Ошибка подключения к ASR: {e}")
        return

    # WLK WebSocket (/asr) принимает только сырые PCM-байты — никаких JSON-конфигов.
    # Язык и модель задаются при запуске сервера (`wlk --language he`).

    # Получаем характеристики аудиоустройства для авто-ресемплинга
    device_info = sd.query_devices(dev, 'input')
    device_sr = int(device_info['default_samplerate'])
    print(f"Используем устройство ввода: {device_info['name']}")
    print(f"Аппаратная частота дискретизации устройства: {device_sr} Гц")

    # Функция callback для захвата и ресемплинга в 16000 Гц
    def cb(indata, frames, time, status):
        if status:
            print(f"[Статус аудио]: {status}", flush=True)
        try:
            # Преобразуем из входящей частоты в 16000 Гц
            if device_sr == 48000:
                # Децимация в 3 раза (48000 / 3 = 16000)
                out_data = indata[::3]
            elif device_sr == 32000:
                # Децимация в 2 раза
                out_data = indata[::2]
            elif device_sr == 16000:
                out_data = indata
            else:
                # Простейший линейный ресемплинг для прочих частот (например, 44100)
                indices = np.round(np.linspace(0, len(indata) - 1, int(len(indata) * 16000 / device_sr))).astype(int)
                out_data = indata[indices]
                
            ws.send_binary(out_data.tobytes())
        except Exception as e:
            print(f"[Ошибка отправки аудио]: {e}", flush=True)

    print(f"Запуск InputStream на частоте {device_sr} Гц...")
    stream = sd.InputStream(device=dev, samplerate=device_sr, channels=1, callback=cb, dtype='int16')
    stream.start()
    print("Аудиопоток запущен. Распознавание активно. Нажмите Ctrl+C для выхода.")

    try:
        while True:
            try:
                msg = ws.recv()
                if not msg:
                    continue
                d = json.loads(msg)
                
                # Обрабатываем ответы сервера WhisperLiveKit
                # В WLK типы ответов: 'partial' (промежуточный) и 'transcript' (финальный сегмент)
                if d.get("type") in ["transcript", "partial", "utterance"]:
                    t = d.get("text", "").strip()
                    if t:
                        print(f"ASR (Иврит): {t}", flush=True)
                        # В WLK финальным сегментом является "transcript" или флаг завершения фразы
                        # Так как 'partial' постоянно обновляется, перевод мы делаем по подтвержденной фразе
                        if d.get("type") == "transcript" or d.get("final", False):
                            print("Отправка подтвержденной фразы на перевод...", flush=True)
                            ru = translate(t)
                            print(f"Перевод (Русский): {ru}", flush=True)
                            if ru:
                                print("Озвучка...", flush=True)
                                speak(ru)
            except websocket.WebSocketConnectionClosedException:
                print("ASR Соединение закрыто сервером.")
                break
            except Exception as e:
                print(f"[Ошибка обработки сообщения]: {e}", flush=True)
                await asyncio.sleep(0.1)
    except KeyboardInterrupt:
        print("\nОстановка оркестратора...")
    finally:
        ws.close()
        stream.stop()
        stream.close()
        print("Оркестратор остановлен.")

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--mic", action="store_true")
    p.add_argument("--loopback", type=int)
    a = p.parse_args()
    if a.mic:
        asyncio.run(_run())
    elif a.loopback is not None:
        asyncio.run(_run(a.loopback))
    else:
        p.print_help()
