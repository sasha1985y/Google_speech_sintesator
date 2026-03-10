from gtts import gTTS
from langdetect import detect
import os

def text_to_speech(input_file, output_file, language=None):
    try:
        # Проверка наличия файла
        if not os.path.exists(input_file):
            raise FileNotFoundError(f"Файл {input_file} не найден.")

        # Чтение текста из файла
        with open(input_file, 'r', encoding='utf-8') as file:
            text = file.read().strip()

        # Проверка, что текст не пуст
        if not text:
            raise ValueError("Файл не содержит текста.")

        # Автоматическое определение языка, если он не задан
        if not language:
            language = detect(text)
            print(f"Определен язык текста: {language}")

        # Преобразование текста в речь
        tts = gTTS(text=text, lang=language)

        # Сохранение аудио в файл
        tts.save(output_file)

        print(f"Аудиофайл успешно сохранен как {output_file}")

    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
    except ValueError as e:
        print(f"Ошибка: {e}")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    input_file = "name_your_input_file.txt"
    output_file = "name_your_output_file.mp3"

    # Укажите язык (например, "ru" для русского или "en" для английского)
    # Если язык не указан, программа попытается определить его автоматически
    language = None  # или укажите явно: language = "ru"

    text_to_speech(input_file, output_file, language)