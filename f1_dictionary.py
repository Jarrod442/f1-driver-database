# F1 2025 grid teams and drivers

f1_2025 = {
    "Red Bull Racing": {
        "drivers": {
            "Max Verstappen": {"country": "Netherlands", "age": 27, "number": 1},
            "Yuki Tsunoda": {"country": "Japan", "age": 25, "number": 22}
        }
    },
    "Mercedes-AMG Petronas": {
        "drivers": {
            "George Russell": {"country": "United Kingdom", "age": 27, "number": 63},
            "Kimi Antonelli": {"country": "Italy", "age": 18, "number": 12}
        }
    },
    "McLaren": {
        "drivers": {
            "Lando Norris": {"country": "United Kingdom", "age": 25, "number": 4},
            "Oscar Piastri": {"country": "Australia", "age": 24, "number": 81}
        }
    },
    "Aston Martin": {
        "drivers": {
            "Fernando Alonso": {"country": "Spain", "age": 43, "number": 14},
            "Lance Stroll": {"country": "Canada", "age": 26, "number": 18}
        }
    },
    "Alpine": {
        "drivers": {
            "Pierre Gasly": {"country": "France", "age": 29, "number": 10},
            "Franco Colapinto": {"country": "Argentina", "age": 22, "number": 43}
        }
    },
    "Scuderia Ferrari": {
        "drivers": {
            "Charles Leclerc": {"country": "Monaco", "age": 27, "number": 16},
            "Lewis Hamilton": {"country": "United Kingdom", "age": 40, "number": 44}
        }
    },
    "Williams": {
        "drivers": {
            "Alex Albon": {"country": "Thailand", "age": 29, "number": 23},
            "Carlos Sainz": {"country": "Spain", "age": 30, "number": 55}
        }
    },
    "Kick Sauber": {
        "drivers": {
            "Nico Hulkenberg": {"country": "Germany", "age": 37, "number": 27},
            "Gabriel Bortoleto": {"country": "Brazil", "age": 20, "number": 5}
        }
    },
    "Racing Bulls": {
        "drivers": {
            "Liam Lawson": {"country": "New Zealand", "age": 23, "number": 40},
            "Isack Hadjar": {"country": "France", "age": 20, "number": 6}
        }
    },
    "Haas": {
        "drivers": {
            "Esteban Ocon": {"country": "France", "age": 28, "number": 31},
            "Ollie Bearman": {"country": "United Kingdom", "age": 19, "number": 87}
        }
    }
}

# ----------------- FUNCTIONS -----------------

# Show all teams
def show_teams():
    print("\n2025 F1 Teams")
    teams = list(f1_2025.keys())

    # Display teams with numbers
    for i, team in enumerate(teams, 1):
        print(f"{i}. {team}")
    print(f"{len(teams) + 1}. Exit Program")

    # Get user input
    try:
        choice = int(input("\nSelect a team (number): "))
        if 1 <= choice <= len(teams):
            selected_team = teams[choice - 1]
            show_drivers(selected_team)
        elif choice == len(teams) + 1:
            print("Thank you for using the F1 2025 Database! Goodbye.")
        else:
            print("Invalid choice, please try again.")
            show_teams()
    except ValueError:
        print("Please enter a valid number.")
        show_teams()

# Show drivers for a specific team
def show_drivers(team_name):
    print(f"\n=== {team_name.upper()} DRIVERS ===")

    drivers = list(f1_2025[team_name]["drivers"].keys())

    # Display drivers
    for i, driver in enumerate(drivers, 1):
        print(f"{i}. {driver}")

    print(f"{len(drivers) + 1}. Back to Teams")
    print(f"{len(drivers) + 2}. Exit Program")

    # User choice
    try:
        choice = int(input("\nSelect a driver (number): "))
        if 1 <= choice <= len(drivers):
            selected_driver = drivers[choice - 1]
            show_driver_info(team_name, selected_driver)
        elif choice == len(drivers) + 1:
            show_teams()
        elif choice == len(drivers) + 2:
            print("Thank you for using the F1 2025 Database! See you soon.")
        else:
            print("Invalid choice, please try again.")
            show_drivers(team_name)
    except ValueError:
        print("Please enter a valid number.")
        show_drivers(team_name)

# Show information about a specific driver
def show_driver_info(team_name, driver_name):
    driver_info = f1_2025[team_name]["drivers"][driver_name]

    print(f"\n=== {driver_name.upper()} PROFILE ===")
    print(f"Team: {team_name}")
    print(f"Country: {driver_info['country']}")
    print(f"Age: {driver_info['age']}")
    print(f"Number: {driver_info['number']}")

    # Options to go back or exit
    print("\n1. Back to Drivers")
    print("2. Back to Teams")
    print("3. Exit Program")

    # Handle user choice
    try:
        choice = int(input("\nSelect an option: "))
        if choice == 1:
            show_drivers(team_name)
        elif choice == 2:
            show_teams()
        elif choice == 3:
            print("Thank you for using the F1 2025 Database! Goodbye.")
        else:
            print("Invalid choice. Returning to teams.")
            show_teams()
    except ValueError:
        print("Please enter a valid number. Returning to teams.")
        show_teams()

# Main function
def main():
    print("Welcome to the F1 2025 Driver Database!")
    print("Explore teams and drivers from the 2025 Formula 1 season.")
    show_teams()

# ----------------- START PROGRAM -----------------
if __name__ == "__main__":
    main()
