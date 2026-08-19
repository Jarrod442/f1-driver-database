# F1 Driver Database

A terminal-based Python program to browse the 2025 Formula 1 grid — pick a team, pick a driver, and see their profile (country, age, car number).

## How it works

1. Run the program
2. Select a team from the numbered list
3. Select one of that team's two drivers
4. View their profile (country, age, race number)
5. Navigate back to drivers, back to teams, or exit at any point

All data is hardcoded in a nested dictionary, keyed by team name, with each driver's info stored as a sub-dictionary.

## Usage

```bash
python f1_dictionary.py
```

Then follow the on-screen prompts — enter the number next to the option you want.

## Example

```
2025 F1 Teams
1. Red Bull Racing
2. Mercedes-AMG Petronas
...
5. Alpine
...

Select a team (number): 5

=== ALPINE DRIVERS ===
1. Pierre Gasly
2. Franco Colapinto
3. Back to Teams
4. Exit Program

Select a driver (number): 2

=== FRANCO COLAPINTO PROFILE ===
Team: Alpine
Country: Argentina
Age: 22
Number: 43
```

## Possible extensions

- Pull live data from an F1 API instead of hardcoded values
- Add more stats (points, wins, podiums, team principal)
- Build a simple GUI or web version instead of terminal-only
- Add search by driver name instead of only browsing by team
