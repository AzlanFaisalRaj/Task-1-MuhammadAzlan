# Jarvis — Rule-Based AI Chatbot

**DecodeLabs Internship | Project 1**  
**Developer:** Azlan  
**Architecture:** IPO Model with Dictionary-Based Knowledge Base

---

## Overview

Jarvis is a rule-based AI assistant built as the first project of the DecodeLabs AI internship program. It follows the classic IPO model — Input, Process, Output — where every response is driven by deterministic logic rather than machine learning or probabilistic inference. The name stands for Just Another Rather Very Intelligent System.

The project demonstrates how a clean, well-structured architecture can power a capable conversational assistant without relying on any external AI model or training data.

---

## How It Works

The chatbot operates on three core phases:

**Input** — The user provides a command either by typing it in the terminal or speaking it through a microphone. Raw input is sanitized by converting it to lowercase and stripping extra whitespace before any processing begins.

**Process** — The cleaned input is passed through an intent-matching engine that evaluates it against a priority-ordered set of rules. It checks for exit commands, dynamic queries like time and date, browser actions like opening websites or playing music, news fetching, and finally a dictionary lookup against the knowledge base.

**Output** — The matched response is printed to the terminal and spoken aloud using the text-to-speech engine.

---

## Features

- Conversational responses across greetings, identity, AI concepts, and general utility
- Dynamic time and date retrieval
- One-command website launcher for 11 popular sites
- Music player that opens YouTube links by song name
- Live news headlines fetched from NewsAPI
- Text mode for keyboard interaction
- Voice mode with wake word detection using microphone input
- Clean dictionary-based knowledge base with O(1) lookup — no if-elif chains

---

## Project Structure

```
main.py
    |
    |-- Phase 0 : Text-to-Speech Engine Setup (pyttsx3)
    |-- Phase 1 : Knowledge Base (Dictionary)
    |       |-- KNOWLEDGE_BASE   (conversational responses)
    |       |-- WEBSITES         (site name -> URL map)
    |       |-- MUSIC_LIBRARY    (song name -> YouTube URL map)
    |       |-- EXIT_COMMANDS    (set of termination keywords)
    |
    |-- Phase 2 : Input Sanitization (sanitize function)
    |-- Phase 3 : Process — Intent Matching Engine (process_command)
    |-- Utility : News Fetcher (fetch_news)
    |-- Modes   : run_text_mode / run_voice_mode
    |-- Entry   : __main__ block with mode selection
```

---

## Installation

Make sure you have Python 3.8 or above installed, then install the required dependencies:

```bash
pip install pyttsx3 speechrecognition requests pyaudio
```

For voice mode, PyAudio requires system-level support. On Windows it typically installs without issues. On Linux, you may need to run:

```bash
sudo apt-get install python3-pyaudio
```

---

## Running the Project

```bash
python main.py
```

When prompted, choose a mode:

- Enter `1` for Text Mode (keyboard input in the terminal)
- Enter `2` for Voice Mode (microphone with wake word detection)

In voice mode, say "Jarvis" to activate the assistant, then speak your command.

---

## Supported Commands

| Category | Example Commands |
|---|---|
| Greetings | hello, hi, good morning, good night |
| Identity | who are you, what can you do, are you human |
| AI Concepts | what is ai, what is machine learning, what is nlp |
| Utility | what time is it, what is the date, tell me a joke |
| Open Website | open youtube, open github, open gmail |
| Play Music | play faded, play believer, play alone |
| News | get news, latest news, what is in the news |
| Exit | bye, goodbye, exit, quit |

---

## Dependencies

| Library | Purpose |
|---|---|
| `pyttsx3` | Text-to-speech engine (offline, SAPI5 on Windows) |
| `speech_recognition` | Microphone input and speech-to-text via Google API |
| `requests` | HTTP calls to NewsAPI |
| `webbrowser` | Opens URLs in the default browser |
| `datetime` | Dynamic time and date responses |
| `os` | Standard system operations |

---

## Design Decisions

**Dictionary over if-elif** — The knowledge base uses a Python dictionary for O(1) average-case lookup instead of a long chain of conditional statements. This keeps the matching logic fast, readable, and easy to extend.

**Priority-ordered intent matching** — The process_command function checks intents in a deliberate order: exit first, then dynamic queries, then action commands, then the knowledge base, and finally a fallback. This prevents ambiguous inputs from hitting the wrong handler.

**Separation of concerns** — Input sanitization, intent matching, speech output, news fetching, and the main loops are each isolated into their own functions. This makes the codebase easy to test, debug, and build on top of.

**No external AI model** — Every response is fully deterministic. Given the same input, the system will always produce the same output. This makes it transparent, explainable, and suitable as a learning project for understanding how rule-based systems work before moving into ML-based approaches.

---

## Limitations

- Responses are limited to exact or near-exact keyword matches. Paraphrased or complex queries will hit the fallback.
- Voice mode requires an active internet connection for Google Speech Recognition.
- The music library and website list are hardcoded and need manual updates to expand.
- News fetching depends on a NewsAPI key which may expire or hit rate limits on the free tier.

---

## About DecodeLabs

DecodeLabs is the organization running the AI internship program in which this project was built. Jarvis serves as Project 1 — the foundational phase — establishing core concepts like the IPO model, dictionary-based data structures, and modular code design before moving into more advanced AI techniques in later projects.

---

## License

This project was built for educational purposes as part of the DecodeLabs internship program.
