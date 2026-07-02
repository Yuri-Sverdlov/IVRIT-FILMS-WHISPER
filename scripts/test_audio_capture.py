"""
test_audio_capture.py — Проверка WASAPI loopback (системный звук Windows)

Ищет WASAPI выходные устройства, которые можно открыть в режиме loopback,
и тестирует захват системного звука с первого найденного.
"""
import sounddevice as sd
import numpy as np

print("Доступные WASAPI устройства:")
wasapi_api_idx = None
for i, api in enumerate(sd.query_hostapis()):
    if 'wasapi' in api['name'].lower():
        wasapi_api_idx = i
        break

if wasapi_api_idx is None:
    print("❌ ОШИБКА: WASAPI host API не найден! Убедись, что ты на Windows.")
    exit(1)

# Ищем ВЫХОДНЫЕ устройства (колонки/наушники) — их можно открыть в loopback
print("\n🔊 Выходные устройства (можно открыть в loopback для захвата системного звука):")
loopback_candidates = []
for i, dev in enumerate(sd.query_devices()):
    if dev['hostapi'] == wasapi_api_idx and dev['max_output_channels'] > 0:
        loopback_candidates.append((i, dev['name']))
        print(f"  [{i}] {dev['name']} (каналов={dev['max_output_channels']})")

print("\n🎤 Входные устройства (микрофоны):")
for i, dev in enumerate(sd.query_devices()):
    if dev['hostapi'] == wasapi_api_idx and dev['max_input_channels'] > 0:
        print(f"  [{i}] {dev['name']} (каналов={dev['max_input_channels']})")

# Тестируем loopback: открываем первое выходное устройство как вход (loopback)
if loopback_candidates:
    test_id, test_name = loopback_candidates[0]
    print(f"\n--- Тест WASAPI loopback на устройстве [{test_id}] {test_name} ---")
    print("  Убедись, что на ПК играет какой-нибудь звук (музыка, видео)!")
    try:
        duration = 3  # секунды
        with sd.InputStream(device=test_id, channels=1, samplerate=16000) as stream:
            print(f"  Поток открыт! Записываю {duration} сек системного звука...")
            data, _ = stream.read(int(16000 * duration))
            print(f"  ✅ Успешно! Получено {len(data)} семплов ({(len(data)/16000):.1f} сек)")
            print(f"     Макс. амплитуда: {np.max(np.abs(data)):.4f}")
            print(f"     Средняя амплитуда: {np.mean(np.abs(data)):.4f}")
            if np.max(np.abs(data)) < 0.001:
                print("     ⚠️ Тишина — возможно, на устройстве нет звука.")
                print("     Включи видео/музыку и попробуй другое устройство из списка.")
            else:
                print("  ✅ WASAPI loopback работает отлично!")
    except Exception as e:
        print(f"  ❌ Ошибка loopback на устройстве [{test_id}]: {e}")
        print("     Попробуй другое устройство из списка выше.")
else:
    print("\n❌ Нет выходных WASAPI устройств для loopback")
