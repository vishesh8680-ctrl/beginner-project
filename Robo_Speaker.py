import win32com.client as wincom


def list_voices(speaker):
    """Return list of (index, display_name) for each installed SAPI voice."""
    voices = speaker.GetVoices()
    items = []
    for i in range(voices.Count):
        v = voices.Item(i)
        desc = v.GetDescription()
        items.append((i, desc))
    return items


def pick_voice(speaker):
    voices = list_voices(speaker)
    if not voices:
        return

    print("\nInstalled voices (pick a number, or Enter for default):")
    for i, desc in voices:
        print(f"  [{i}] {desc}")
    choice = input("Voice number: ").strip()
    if not choice.isdigit():
        return
    idx = int(choice)
    if 0 <= idx < len(voices):
        speaker.Voice = speaker.GetVoices().Item(idx)
        print(f"Using: {voices[idx][1]}\n")
    else:
        print("Invalid choice, using default voice.\n")


if __name__ == "__main__":
    print("Welcome to robo speaker 1.1 Created by Vishesh")

    speaker = wincom.Dispatch("SAPI.SpVoice")
    pick_voice(speaker)

    while True:
        x = input("Enter what you want me to speak (type 'exit' to quit): ")

        if x.lower() == "exit":
            speaker.Speak("Goodbye!")
            break
        speaker.Speak(x)