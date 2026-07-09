# Scrabble Score Tracker

A clean, functional Python script designed to automate the process of tracking players, words, and point totals in a game of Scrabble. This project demonstrates core programming principles including dictionary manipulation, list comprehensions, case-insensitive data parsing, and clean terminal data presentation.

## Features

- **Dynamic Word Scoring:** Automatically maps letters to their official Scrabble point values using zipped collections and safely processes spaces or unexpected inputs.
- **Case-Insensitive Input:** Seamlessly handles both uppercase and lowercase words by programmatically extending the core scoring dictionary via dictionary comprehensions.
- **Live Standings Leaderboard:** Features a dedicated reporting module that automatically sorts players from highest to lowest scores and prints a formatted, professional scoreboard directly to the terminal.
- **Extensible Architecture:** Designed with isolated modular functions (`play_word`, `update_point_totals`, `display_leaderboard`) making it easy to integrate into larger applications or interactive command-line gameplay loops.

## Code Architecture

The script relies on isolated, functional blocks to separate core lookup configuration from runtime logic:
1. **Point Map Generation:** Merges individual arrays for characters and points, injecting structural rules for blank spaces and casing.
2. **Scoring Logic:** Dynamically loops through strings to safely pull values from the master lookup dictionary.
3. **State Management:** Keeps active track of multi-player entries and forces fresh aggregate recalculations every time a turn is committed.

## Getting Started

### Prerequisites
- Python 3.x

### How to Run
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/scrabble-score-tracker.git](https://github.com/YOUR_USERNAME/scrabble-score-tracker.git)
