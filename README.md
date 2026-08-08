# 🎮 Hangman Game (Python)

A fully interactive command-line **Hangman Game** built with Python. The player must guess the hidden word one letter at a time before running out of lives. This project focuses on strengthening Python fundamentals through hands-on implementation of game logic, input validation, loops, conditionals, and modular programming.

---

## 📸 Game Preview

![Hangman Gameplay](screenshots/gameplay.png)

---

## ✨ Features

- 🎲 Random word selection every game
- ❤️ Lives system with visual heart indicator
- 🎨 ASCII Hangman drawing that updates after each wrong guess
- 🔁 Play Again option
- 📊 Scoreboard (Games Played, Won & Lost)
- 🚫 Duplicate guess detection
- ✅ Input validation (accepts only one alphabet)
- 🏆 Win & Game Over screens
- 🍀 Interactive terminal interface
- 📁 Modular project structure using multiple Python files

---

## 🛠️ Built With

- Python 3
- Colorama
- Random Module

---

## 📂 Project Structure

```text
hangman-game/
│
├── main.py              # Main game logic
├── words.py             # List of secret words
├── hangman_art.py       # ASCII Hangman drawings
├── screenshots/
│   └── gameplay.png
├── README.md
└── .gitignore
```

---

## 🚀 Getting Started

### Clone the repository

```bash
git clone https://github.com/your-username/hangman-game-python.git
```

### Navigate to the project

```bash
cd hangman-game-python
```

### Install dependencies

```bash
pip install colorama
```

### Run the game

```bash
python main.py
```

---

## 🎮 How to Play

1. A random word is selected.
2. Guess **one letter** at a time.
3. Correct guesses reveal letters in the word.
4. Incorrect guesses reduce your lives and draw the Hangman.
5. Guess the complete word before all lives are lost.
6. Choose **Play Again** to start a new game.

---

## 🧠 Python Concepts Practiced

- Variables
- Strings
- Lists
- Loops (`while`, `for`)
- Conditional Statements (`if`, `else`)
- User Input
- Built-in functions and methods (`len()`, `isalpha()`, `append()`, `join()`)
- Modules and Imports
- Random Module (`random.choice()`)
- Input Validation
- Game Logic
- Python Modules and Project Organization

---

## 🌟 Future Improvements

- Difficulty Levels (Easy, Medium, Hard)
- Categories (Animals, Movies, Programming, Sports)
- Timer Mode
- Hints System
- Sound Effects
- GUI Version using Tkinter
- Web Version using Flask / React

---

## 📚 What I Learned

Through this project, I gained practical experience with:

- Designing game logic from scratch
- Breaking a project into multiple Python modules
- Managing user input and validation
- Working with loops and conditional statements
- Improving terminal-based user experience
- Organizing a Python project for GitHub

---

## 👩‍💻 Author

**Tahiya Raza**

Final Year B.E. Artificial Intelligence & Data Science Student

Passionate about Python, Frontend Development, and AI.
