import speech_recognition as sr
import pyttsx3
import random
import time

# ================================
# SAFE SPEAK FUNCTION (FIXED)
# ================================
def speak(text):
    print("Bot:", text)

    engine = pyttsx3.init("sapi5")  # 🔥 re-init EVERY time
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)
    engine.setProperty("rate", 135)
    engine.setProperty("volume", 1.0)

    engine.say(text)
    engine.runAndWait()
    engine.stop()   # 🔥 critical
    time.sleep(0.4)

# ================================
# SPEECH RECOGNITION
# ================================
recognizer = sr.Recognizer()
mic = sr.Microphone()

def listen():
    with mic as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.6)
        print("🎤 Listening...")
        audio = recognizer.listen(source, phrase_time_limit=10)

    try:
        return recognizer.recognize_google(audio)
    except:
        return None

# ================================
# EMOTION DETECTION
# ================================
def detect_emotion(text):
    text = text.lower()

    if any(w in text for w in ["lonely", "alone", "empty", "nobody", "no one"]):
        return "lonely"
    if any(w in text for w in ["sad", "cry", "hurt", "broken"]):
        return "sad"
    if any(w in text for w in ["angry", "mad", "furious"]):
        return "angry"
    if any(w in text for w in ["stress", "pressure", "tired"]):
        return "stressed"
    if any(w in text for w in ["happy", "good", "relieved"]):
        return "happy"

    return "neutral"

# ================================
# DEEP EMPATHETIC RESPONSES
# ================================
responses = {
    "lonely": [
        "I hear you. Loneliness can feel really heavy, and I’m glad you’re talking to me.",
        "You don’t have to face this alone right now. I’m right here with you.",
        "Feeling lonely doesn’t mean something is wrong with you."
    ],
    "sad": [
        "That sounds really painful. I’m sorry you’re going through this.",
        "It’s okay to feel sad. You don’t need to hide it here.",
        "Take a slow breath. I’m listening."
    ],
    "angry": [
        "Something must have hurt you deeply. Your feelings make sense.",
        "It’s okay to feel angry. You’re allowed to feel this.",
        "I’m here with you. Let’s slow this moment down."
    ],
    "stressed": [
        "That sounds overwhelming. You’ve been carrying a lot.",
        "You don’t have to fix everything right now.",
        "Pause for a moment. You’re safe here."
    ],
    "happy": [
        "That’s really nice to hear. I’m happy for you.",
        "You deserve moments like this.",
        "Tell me more about it."
    ],
    "neutral": [
        "I’m listening. Take your time.",
        "You can say whatever you’re feeling.",
        "I’m here."
    ]
}

# ================================
# START BOT
# ================================
speak("Hey. I’m here with you. You can talk to me.")

while True:
    user_text = listen()

    if user_text is None:
        speak("I’m still here. Take your time.")
        continue

    print("You:", user_text)

    if "exit" in user_text.lower() or "quit" in user_text.lower():
        speak("I’m really glad you talked to me. Take care.")
        break

    emotion = detect_emotion(user_text)
    speak(random.choice(responses[emotion]))
