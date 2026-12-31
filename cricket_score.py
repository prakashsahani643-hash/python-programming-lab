"""Simulate a short cricket match. Each ball is legal, with no extras."""

import random


def play_innings(team, overs, target=None):
    runs = wickets = 0
    print(f"\n{team} batting")
    for over in range(overs):
        events = []
        for ball in range(1, 7):
            event = random.choice([0, 0, 0, 1, 1, 1, 1, 2, 2, 3, 4, 4, 6, "W"])
            events.append(str(event))
            if event == "W":
                wickets += 1
            else:
                runs += event

            if wickets == 10 or (target is not None and runs >= target):
                break

        progress = str(over + 1) if ball == 6 else f"{over}.{ball}"
        print(f"{progress} ov | {' '.join(events):12} | {runs}/{wickets}")
        if wickets == 10 or (target is not None and runs >= target):
            break
    return runs, wickets


def main():
    print("Cricket Score Simulator")
    while True:
        try:
            overs = int(input("Overs per team (1-20): "))
            if 1 <= overs <= 20:
                break
        except ValueError:
            pass
        print("Enter a whole number from 1 to 20.")

    first, _ = play_innings("Team A", overs)
    print(f"Target for Team B: {first + 1}")
    second, wickets = play_innings("Team B", overs, first + 1)

    if second > first:
        margin = 10 - wickets
        print(f"Team B won by {margin} wicket{'s' if margin != 1 else ''}.")
    elif first > second:
        margin = first - second
        print(f"Team A won by {margin} run{'s' if margin != 1 else ''}.")
    else:
        print("Match tied.")


if __name__ == "__main__":
    main()
