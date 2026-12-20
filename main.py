from analytics import print_expedition_report
from expedition import Expedition
from ships import create_ship


def main():
    ship_name = input("Enter spaceship name: ").strip()
    if not ship_name:
        ship_name = "Explorer"

    print("Choose spaceship type:")
    print("1. Scout (HP: 80, Fuel: 150, Cargo: 50, Fuel/travel: 10)")
    print("2. CargoShip (HP: 150, Fuel: 100, Cargo: 200, Fuel/travel: 20)")
    print("3. ResearchShip (HP: 100, Fuel: 120, Cargo: 100, Fuel/travel: 15)")

    ship = None
    while ship is None:
        choice = input("Select spaceship: ").strip()
        ship = create_ship(choice, ship_name)
        if ship is None:
            print("Invalid choice. Please enter 1, 2, or 3.")

    print(f"{ship.__class__.__name__} {ship.name} created!")
    print(ship)

    expedition = Expedition(ship)

    while True:
        if not ship.is_operational():
            print("\nGame Over! Your spaceship has been destroyed.")
            break

        print("\n" + "=" * 30)
        print("       SPACE EXPEDITION       ")
        print("=" * 30)
        print("1. Travel to a new planet")
        print("2. Explore current planet")
        print("3. Show spaceship status")
        print("4. Show cargo hold")
        print("5. Use resource")
        print("6. Use special ability")
        print("7. Show expedition statistics")
        print("0. Finish expedition")

        action = input("\nSelect action: ").strip()

        if action == "1":
            expedition.travel_to_planet()
        elif action == "2":
            expedition.explore_planet()
        elif action == "3":
            print(ship)
        elif action == "4":
            ship.cargo.show_resources()
        elif action == "5":
            expedition.use_usable_resource()
        elif action == "6":
            print(ship.special())
        elif action == "7":
            print_expedition_report(
                ship,
                expedition.planets_visited,
                expedition.planets_explored,
                expedition.total_resources_collected,
            )
        elif action == "0":
            print("\nFinishing expedition...")
            break
        else:
            print("Invalid menu option. Please try again.")
            continue

    print_expedition_report(
        ship,
        expedition.planets_visited,
        expedition.planets_explored,
        expedition.total_resources_collected,
    )


if __name__ == "__main__":
    main()
