from datetime import datetime


def think(command):
    command = command.lower().strip()

    if command in ["hi", "hello", "hey"]:
        return "Hello Saketh."

    elif "how are you" in command:
        return "I am functioning perfectly."

    elif "your name" in command:
        return "I am Jarvis."

    elif "time" in command:
        current_time = datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}."

    elif "date" in command:
        today = datetime.now().strftime("%d %B %Y")
        return f"Today is {today}."

    else:
        return "I'm sorry. I don't know how to respond to that yet."
