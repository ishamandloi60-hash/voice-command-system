def classify_intent(text):
    text = text.lower()
    if "light" in text:
        return "Turn on the light"
    elif "music" in text or "song" in text:
        return "Play music"
    elif "browser" in text or "internet" in text:
        return "Open browser"
    elif "shutdown" in text or "off" in text or "band" in text:
        return "Shutdown system"
    elif "xbox" in text or "game bar" in text or "win g" in text or "window + G" in text:
        return "Open Xbox Game Bar"
    elif "record screen" in text or "monitor record" in text:
        return "Record Screen"
    else:
        return "Unknown"
