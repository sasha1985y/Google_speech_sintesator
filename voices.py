import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty('voices')

print("Все голоса:")
for i, voice in enumerate(voices):
    print(f"{i}: {voice.name}")
    print(f"   ID: {voice.id}")
    print(f"   Языки: {voice.languages}\n")

engine.endLoop()