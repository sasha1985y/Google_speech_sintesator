import pyttsx3
from gtts import gTTS
from langdetect import detect
import os
import subprocess
import shutil

def text_to_speech(input_file, output_file, language=None, speed=150, 
                   voice_index=87, use_google=False):
    """
    Комбинированный синтезатор речи
    use_google=False: использует pyttsx3 (локально)
    use_google=True: использует Google TTS (нужен интернет)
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

        if use_google:
            # Google TTS метод
            print("⏳ Используется Google TTS...")
            print("⏳ Генерирование аудио...")
            tts = gTTS(text=text, lang=language, slow=False)
            
            temp_file = "temp_audio.mp3"
            tts.save(temp_file)
            
            # Изменение скорости через FFmpeg (если нужно)
            speed_value = speed / 150.0  # Нормализация (150 = 1.0)
            if speed_value != 1.0 and shutil.which("ffmpeg"):
                print(f"⏳ Изменение скорости...")
                cmd = [
                    "ffmpeg", "-i", temp_file,
                    "-filter:a", f"atempo={speed_value}",
                    "-y", output_path
                ]
                subprocess.run(cmd, capture_output=True)
                os.remove(temp_file)
            else:
                os.rename(temp_file, output_path)
                
        else:
            # pyttsx3 метод (локально, без интернета)
            print("⏳ Используется pyttsx3...")
            engine = pyttsx3.init()
            engine.setProperty('rate', speed)
            engine.setProperty('volume', 1.0)
            
            voices = engine.getProperty('voices')
            if voice_index < len(voices):
                engine.setProperty('voice', voices[voice_index].id)
                print(f"✓ Голос: {voices[voice_index].name}")
            
            print(f"✓ Скорость: {speed}")
            print(f"⏳ Генерирование аудио...")
            
            engine.save_to_file(text, output_path)
            engine.runAndWait()

        # Проверка результата
        if os.path.exists(output_path):
            size = os.path.getsize(output_path)
            if size > 0:
                print(f"\n✓ Аудиофайл успешно сохранен!")
                print(f"  Путь: {output_path}")
                print(f"  Размер: {size/1024:.2f} KB")
            else:
                print(f"✗ Файл создан, но он пуст!")
        else:
            print(f"✗ Файл не был создан!")
            
            # Рекомендация
            if not use_google:
                print("\n💡 Совет: Попробуйте установить espeak:")
                print("   sudo apt-get install espeak espeak-ng")
                print("\n   Или используйте Google TTS:")
                print("   text_to_speech(..., use_google=True)")

    except Exception as e:
        print(f"✗ Ошибка: {type(e).__name__}: {e}")

if __name__ == "__main__":
    print(f"Текущая директория: {os.getcwd()}\n")
    
    # Попробуйте сначала это (локально)
    # text_to_speech(
    #     "input.txt",
    #     "output.wav",
    #     language="ru",
    #     speed=150,
    #     voice_index=87,
    #     use_google=False  # Сначала пытаемся локально
    # )
    
    # Если не сработает, раскомментируйте:
    text_to_speech(
        "name_your_input_file.txt",
        "name_your_output_file.mp3",
        language="ru",
        speed=200,
        use_google=True  # Если локально не работает
    )