from gtts import gTTS
from langdetect import detect
import os
import subprocess
import shutil

def text_to_speech_google(input_file, output_file, language=None, speed=1.0):
    """
    Google TTS с возможностью изменения скорости
    speed: 0.5 (медленнее) ... 1.0 (нормально) ... 2.0 (быстрее)
    """
    try:
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Файл {input_file} не найден.")

        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read().strip()

        if not text:
            raise ValueError("Файл не содержит текста.")

        if not language:
            language = detect(text)
            print(f"✓ Определен язык: {language}")

        output_path = os.path.abspath(output_file)
        print(f"✓ Путь сохранения: {output_path}\n")

        # Создание аудио через Google TTS
        print("⏳ Генерирование аудио через Google TTS...")
        tts = gTTS(text=text, lang=language, slow=False)
        
        temp_file = "temp_audio.mp3"
        tts.save(temp_file)
        print(f"✓ Временный файл создан\n")

        # Если скорость отличается от нормальной и FFmpeg установлен
        if speed != 1.0 and shutil.which("ffmpeg"):
            print(f"⏳ Изменение скорости на {speed}x...")
            cmd = [
                "ffmpeg",
                "-i", temp_file,
                "-filter:a", f"atempo={speed}",
                "-y",  # Перезаписать без вопросов
                "-q:a", "9",  # Качество
                output_path
            ]
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                os.remove(temp_file)
                print(f"✓ Скорость изменена на {speed}x")
            else:
                print(f"✗ Ошибка FFmpeg: {result.stderr}")
                os.rename(temp_file, output_path)
        else:
            if speed != 1.0:
                print("⚠ FFmpeg не установлен, скорость не будет изменена")
            os.rename(temp_file, output_path)

        # Проверка
        if os.path.exists(output_path):
            size = os.path.getsize(output_path)
            print(f"\n✓ Аудиофайл успешно сохранен!")
            print(f"  Путь: {output_path}")
            print(f"  Размер: {size/1024:.2f} KB")
        else:
            print(f"✗ Файл не создан!")

    except Exception as e:
        print(f"✗ Ошибка: {type(e).__name__}: {e}")

if __name__ == "__main__":
    print(f"Текущая директория: {os.getcwd()}\n")
    
    text_to_speech_google(
        "name_your_input_file.txt",
        "name_your_output_file.mp3",
        language="ru",  # Явно укажите русский
        speed=1.5       # 0.5 = медленнее, 1.5 = быстрее
    )