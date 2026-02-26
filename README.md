# 🎯 Number Guessing Game (CLI Version)

A command-line based number guessing game built with Python.

This project includes multiple difficulty levels, a scoring system, and a persistent Top 5 leaderboard stored in a JSON file.

---

## 📌 Features

- Three difficulty levels:
  - Easy (1–50, 7 attempts)
  - Medium (1–100, 5 attempts)
  - Hard (1–200, 3 attempts)
- Dynamic scoring system based on remaining attempts
- Persistent leaderboard (Top 5 players)
- JSON-based score storage
- Input validation with exception handling
- Hint system based on distance from correct number
- Replay functionality

---

## 🧠 Concepts Demonstrated

This project showcases understanding of:

- Functions and modular design
- Conditional logic and loops
- Exception handling (`try/except`)
- File handling
- JSON data storage
- Sorting and ranking algorithms
- Basic state management
- CLI user interaction

---

## 🏆 Scoring System

Score is calculated as:

Multipliers:
- Easy → 10
- Medium → 20
- Hard → 30

Only the Top 5 highest scores are stored in `leaderboard.json`.

---

## 🚀 How to Run

Make sure you have Python 3 installed.

Run the game:

```bash
guess game.py
