# Number Guessing Game

[راهنمای فارسی](README_FA.md)

Guess the computer’s secret number in a terminal. The number can be anywhere from 0 to 100, and you have 10 valid guesses.

## Quick install on Ubuntu

Run this command in your terminal. It needs `curl` and Python 3.8 or later.

```bash
bash -o pipefail -c 'curl -fsSL https://raw.githubusercontent.com/seetaayeesh/number-guessing-game/main/install.sh | bash'
```

Then launch the program.

```bash
~/.local/bin/number-guessing-game
```

The installer uses your home directory. Run the same install command to update. If a prerequisite is missing, run `sudo apt update && sudo apt install curl python3` first.

## Run the game

Use Python 3.8 or later. From this repository’s folder, run the following command.

```bash
python3 main.py
```

On Windows, use `py main.py`. No extra packages are required.

## Play a round

Enter a whole number between 0 and 100. If your guess is too low, try a larger number. If it is too high, try a smaller one. Invalid input does not use up a guess. The game reveals the secret after the tenth unsuccessful guess. Press Ctrl+C to stop.

In this sample round, the secret number is 42.

```text
Your guess [10 tries left]: 20
Too low! Guess higher.
Your guess [9 tries left]: 42
You got it! 42 was the number (2 guesses).
```

## How the code works

`random.randint()` picks the secret. The loop validates each guess before counting it and ends as soon as you guess correctly or use all 10 guesses.

[MIT license](LICENSE)
