# Monty Hall Simulator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Math](https://img.shields.io/badge/Category-Math%20Puzzle-orange)

Play and simulate the famous Monty Hall problem: 3 doors, 1 car, 2 goats. Should you stay or switch?

## Features

- Play interactive rounds against the host
- Run a 10,000-trial simulation comparing the stay vs switch strategies
- Proves switching wins ~2/3 of the time, staying only ~1/3
- Built-in `demo` mode with a fixed seed for reproducible results

## How to Run

```bash
python3 monty_hall_simulator.py
```

For a quick non-interactive demo:

```bash
python3 monty_hall_simulator.py demo
```

## Example Output

```
--- Monty Hall simulation (10000 trials each) ---
Stay strategy:    3331 wins (33.3%)
Switch strategy:  6669 wins (66.7%)
Verdict: switching wins about 2/3 of the time — always switch!
```

## Author

Shabd Vyas
