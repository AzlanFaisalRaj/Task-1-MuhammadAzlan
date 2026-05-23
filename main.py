import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import datetime
import os

# ============================================================
#   DECODELABS - PROJECT 1 : RULE-BASED AI CHATBOT
#   Developer  : Azlan
#   Concept    : IPO Model (Input → Process → Output)
#   Architecture: Dictionary-based Knowledge Base (O(1) Lookup)
# ============================================================


# ─────────────────────────────────────────────
#  PHASE 0 : TEXT-TO-SPEECH ENGINE SETUP
# ─────────────────────────────────────────────
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)
engine.setProperty('rate', 155)

def speak(text):
    """Output layer — converts text to speech + prints it."""
    print(f"\nJarvis: {text}")
    engine.say(text)
    engine.runAndWait()


# ─────────────────────────────────────────────
#  PHASE 1 : KNOWLEDGE BASE (Dictionary O(1))
#  Rule-based response map — 10+ intents
#  Anti-pattern avoided: NO if-elif ladder used
# ─────────────────────────────────────────────
KNOWLEDGE_BASE = {
    # --- Greetings ---
    "hello"             : "Hello! Jarvis online and ready, sir.",
    "hi"                : "Hi there! How can I assist you today?",
    "hey"               : "Hey! What can I do for you?",
    "good morning"      : "Good morning! Hope you have a productive day ahead.",
    "good evening"      : "Good evening! How may I assist you tonight?",
    "good night"        : "Good night! Rest well, sir.",

    # --- Identity ---
    "who are you"       : "I am Jarvis, your rule-based AI assistant built at DecodeLabs.",
    "what is your name" : "My name is Jarvis. Just Another Rather Very Intelligent System.",
    "what can you do"   : "I can open websites, play music, fetch news, answer questions, and have a conversation with you.",
    "are you human"     : "No sir, I am a rule-based AI — pure logic, zero hallucinations.",
    "are you ai"        : "Yes! I am an Artificial Intelligence assistant built on deterministic rule-based logic.",

    # --- AI Knowledge Base (Project theme) ---
    "what is ai"        : "Artificial Intelligence is the simulation of human intelligence by machines using logic, learning, and reasoning.",
    "what is machine learning" : "Machine Learning is a subset of AI where systems learn from data instead of following hard-coded rules.",
    "what is deep learning"    : "Deep Learning uses neural networks with multiple layers to learn complex patterns from large datasets.",
    "what is a chatbot"        : "A chatbot is a program that simulates conversation. I am a rule-based chatbot — I follow explicit if-else logic.",
    "difference between ai and ml" : "AI is the broad concept of machines being intelligent. ML is a specific technique to achieve AI through data-driven learning.",
    "what is nlp"       : "Natural Language Processing is a branch of AI that helps machines understand and respond to human language.",
    "what is a neural network" : "A neural network is a system of algorithms modeled after the human brain that recognizes patterns in data.",

    # --- DecodeLabs Context ---
    "what is decodelabs": "DecodeLabs is the organization running this AI internship program where I was built as Project 1.",
    "what is project 1" : "Project 1 is the Rule-Based AI Chatbot — the foundation phase of the DecodeLabs AI internship.",

    # --- Utility ---
    "what time is it"   : None,   # handled dynamically below
    "what is the date"  : None,   # handled dynamically below
    "tell me a joke"    : "Why do programmers prefer dark mode? Because light attracts bugs!",
    "motivate me"       : "Every expert was once a beginner. Keep building, keep learning.",
    "thank you"         : "You are welcome, sir. Always at your service.",
    "thanks"            : "Anytime! That is what I am here for.",

    # --- Farewell / Exit ---
    "bye"               : "Goodbye! Shutting down Jarvis. See you next time.",
    "goodbye"           : "Farewell, sir. Jarvis signing off.",
    "exit"              : "Exiting now. Stay curious, keep building!",
    "quit"              : "Shutting down. It was a pleasure assisting you.",
}

# --- Website Map ---
WEBSITES = {
    "google"    : "https://google.com",
    "youtube"   : "https://youtube.com",
    "facebook"  : "https://facebook.com",
    "instagram" : "https://instagram.com",
    "linkedin"  : "https://linkedin.com",
    "snapchat"  : "https://snapchat.com",
    "chatgpt"   : "https://chatgpt.com",
    "gmail"     : "https://gmail.com",
    "github"    : "https://github.com",
    "w3schools" : "https://w3schools.com",
    "tamasha"   : "https://tamashaweb.com",
}

# --- Music Library ---
MUSIC_LIBRARY = {
    "alone"       : "https://youtu.be/k4V3Mo61fJM",
    "faded"       : "https://youtu.be/60ItHLz5WEA",
    "believer"    : "https://youtu.be/7wtfhZwyrcc",
    "counting stars": "https://youtu.be/hT_nvWreIhg",
}

# --- News API ---
NEWS_API_KEY = "f0f0e2247a85431db4c5e1f93f3e29e1"

# --- Exit Keywords ---
EXIT_COMMANDS = {"bye", "goodbye", "exit", "quit"}


# ─────────────────────────────────────────────
#  PHASE 2 : INPUT SANITIZATION
#  Normalize raw input → clean lowercase string
# ─────────────────────────────────────────────
def sanitize(raw: str) -> str:
    """Phase 1 of IPO — clean and normalize user input."""
    return raw.lower().strip()


# ─────────────────────────────────────────────
#  PHASE 3 : PROCESS — INTENT MATCHING ENGINE
#  Priority order:
#    1. Exit commands
#    2. Dynamic intents (time/date)
#    3. Website opener
#    4. Music player
#    5. News fetcher
#    6. Dictionary lookup (O(1))
#    7. Fallback response
# ─────────────────────────────────────────────
def process_command(clean_input: str) -> str:
    """Core logic engine — matches intent and returns response."""

    # --- 1. Exit check ---
    if clean_input in EXIT_COMMANDS:
        return KNOWLEDGE_BASE.get(clean_input, "Goodbye!")

    # --- 2. Dynamic: Time ---
    if "time" in clean_input:
        now = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {now}, sir."

    # --- 3. Dynamic: Date ---
    if "date" in clean_input:
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {today}."

    # --- 4. Website opener ---
    if clean_input.startswith("open "):
        site_name = clean_input.replace("open ", "").strip()
        if site_name in WEBSITES:
            webbrowser.open(WEBSITES[site_name])
            return f"Opening {site_name.capitalize()} for you, sir."
        else:
            return f"Sorry, {site_name} is not in my website list."

    # --- 5. Music player ---
    if clean_input.startswith("play "):
        song = clean_input.replace("play ", "").strip()
        if song in MUSIC_LIBRARY:
            webbrowser.open(MUSIC_LIBRARY[song])
            return f"Playing {song.title()} now!"
        else:
            return f"Sorry, I don't have '{song}' in my music library."

    # --- 6. News fetcher ---
    if "news" in clean_input:
        return fetch_news()

    # --- 7. Dictionary Lookup O(1) — The Professional Approach ---
    response = KNOWLEDGE_BASE.get(clean_input)
    if response:
        return response

    # --- 8. Fallback (unknown input) ---
    return "I do not understand that command. Try asking me about AI, or say 'what can you do'."


# ─────────────────────────────────────────────
#  UTILITY : NEWS FETCHER
# ─────────────────────────────────────────────
def fetch_news() -> str:
    """Fetches top 5 headlines from NewsAPI."""
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
        r = requests.get(url, timeout=5)
        if r.status_code == 200:
            articles = r.json().get("articles", [])
            if articles:
                headlines = [a.get("title", "") for a in articles[:5]]
                return "Here are today's top headlines: " + ". ".join(headlines)
        return "Sorry, I could not fetch the news right now."
    except Exception:
        return "News service is unavailable at the moment."


# ─────────────────────────────────────────────
#  TEXT MODE — Keyboard Input Loop
# ─────────────────────────────────────────────
def run_text_mode():
    """Rule-based chatbot in text/terminal mode."""
    print("\n" + "="*55)
    print("JARVIS — RULE-BASED AI CHATBOT")
    print("DecodeLabs Internship | Project 1")
    print("Type 'what can you do' to see commands")
    print("Type 'exit' or 'quit' to terminate")
    print("="*55 + "\n")

    speak("Jarvis Rule-Based Chatbot initialized. Ready for input.")

    # ── INFINITE INPUT LOOP (Heartbeat) ──
    while True:
        try:
            raw = input("  You: ")

            # Sanitization
            clean = sanitize(raw)

            if not clean:
                continue

            # Process + Output
            response = process_command(clean)
            speak(response)

            # Exit check after response
            if clean in EXIT_COMMANDS:
                break

        except KeyboardInterrupt:
            speak("Keyboard interrupt detected. Shutting down Jarvis.")
            break


# ─────────────────────────────────────────────
#  VOICE MODE — Microphone Input Loop
# ─────────────────────────────────────────────
def run_voice_mode():
    """Voice-activated Jarvis with wake word detection."""
    recognizer = sr.Recognizer()
    speak("Jarvis voice mode active. Say 'Jarvis' to wake me up.")
    print("\nListening for wake word: 'Jarvis'...\n")

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

            word = recognizer.recognize_google(audio)
            print(f"  Heard: {word}")

            if "jarvis" in word.lower():
                speak("Yes sir, I am listening.")
                with sr.Microphone() as source:
                    audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)

                command = recognizer.recognize_google(audio)
                print(f"  Command: {command}")

                clean = sanitize(command)
                response = process_command(clean)
                speak(response)

                if clean in EXIT_COMMANDS:
                    break

        except sr.UnknownValueError:
            print("Could not understand audio.")
        except sr.RequestError as e:
            print(f"Speech API error: {e}")
        except Exception as e:
            print(f"Error: {e}")


# ─────────────────────────────────────────────
#  MAIN ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("\n  Select Mode:")
    print("  [1] Text Mode  (keyboard input)")
    print("  [2] Voice Mode (microphone input)")
    choice = input("\n  Enter choice (1 or 2): ").strip()

    if choice == "2":
        run_voice_mode()
    else:
        run_text_mode()