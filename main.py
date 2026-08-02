from core.voice import speak
from core.brain import think

print("=" * 40)
print("JARVIS ONLINE")
print("Type 'exit' to quit")
print("=" * 40)

while True:
    command = input("\nYou: ")

    if command.lower() == "exit":
        speak("Goodbye Saketh. Shutting down.")
        print("Jarvis: Goodbye!")
        break

    response = think(command)

    print(f"Jarvis: {response}")

    speak(response)
