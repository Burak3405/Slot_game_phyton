# Slot Haven CLI Game

A command-line interface (CLI) slot machine game built with Python. 

## Features
* Random symbol generation using Python's `random` module.
* Dynamic betting system with balance tracking.
* Different payout multipliers for different symbols.
* Color-coded terminal outputs for win/loss states using the `colorama` library.

## Requirements
* Python 3.x
* `colorama` library

## Installation & Usage
1. Install the required library to enable colored text:
```bash
   pip install colorama
```

2. Run the game:
```bash
    python main.py
```

## Rules and Payouts
If all three symbols match, the payout is calculated based on the bet amount multiplied by the symbol's rate:

* 🍒 : 3x

* 🍑 : 2x

* 🍇 : 4x

* 🍍 : 5x

* 🔔 : 10x