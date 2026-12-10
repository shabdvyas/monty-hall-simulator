#!/usr/bin/env python3
"""Monty Hall Simulator — play and simulate the famous 3-door brain teaser.

You pick a door. The host opens a different door revealing a goat.
Do you stay with your first pick, or switch? Switching wins 2/3 of
the time — this tool lets you play rounds and prove it by simulation.
"""
import random
import sys


def play_round(switch, rng):
    """Simulate one round; return True if the player wins the car."""
    car = rng.randrange(3)
    pick = rng.randrange(3)
    # Host opens a goat door that is neither the car nor the pick.
    host_options = [d for d in range(3) if d != car and d != pick]
    host = rng.choice(host_options)
    final = [d for d in range(3) if d != pick and d != host][0] if switch else pick
    return final == car


def simulate(trials, rng):
    stay_wins = sum(play_round(False, rng) for _ in range(trials))
    switch_wins = sum(play_round(True, rng) for _ in range(trials))
    return stay_wins, switch_wins


def interactive_round(rng):
    car = rng.randrange(3)
    print("\nThree doors: 1, 2, 3. One hides a car, the others hide goats.")
    try:
        pick = int(input("Pick a door (1-3): ")) - 1
        assert 0 <= pick < 3
    except (ValueError, AssertionError):
        print("Oops: pick 1, 2 or 3.")
        return
    host = rng.choice([d for d in range(3) if d != car and d != pick])
    print(f"You picked door {pick + 1}. The host opens door {host + 1} — a goat!")
    other = [d for d in range(3) if d != pick and d != host][0]
    choice = input(f"Stay with door {pick + 1} or switch to door {other + 1}? (stay/switch): ").strip().lower()
    final = other if choice == "switch" else pick
    print(f"\nThe car was behind door {car + 1}. "
          f"{'YOU WIN the car!' if final == car else 'Goat! Better luck next time.'}")


def demo():
    rng = random.Random(42)
    trials = 10000
    stay, switch = simulate(trials, rng)
    print(f"--- Monty Hall simulation ({trials} trials each) ---")
    print(f"Stay strategy:   {stay:>5} wins ({stay / trials:.1%})")
    print(f"Switch strategy: {switch:>5} wins ({switch / trials:.1%})")
    print("Verdict: switching wins about 2/3 of the time — always switch!")


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "demo":
        demo()
        return
    rng = random.Random()
    print("=== Monty Hall Simulator ===")
    while True:
        print("\n1. Play a round")
        print("2. Run a simulation (10,000 trials)")
        print("q. Quit")
        try:
            choice = input("Choose: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            return
        if choice == "q":
            print("Goodbye!")
            return
        if choice == "1":
            interactive_round(rng)
        elif choice == "2":
            demo()
        else:
            print("Oops: choose 1, 2 or q.")


if __name__ == "__main__":
    main()
