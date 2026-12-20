from __future__ import annotations
import random
from decorators import log_action, timer
from planets import Planet, planet_generator, resource_generator
from ships import SpaceShip


class Expedition:
    def __init__(self, ship: SpaceShip):
        self.ship = ship
        self.planets_gen = planet_generator()
        self.resources_gen = resource_generator()
        self.current_planet: Planet | None = None
        self.planets_visited = 0
        self.planets_explored = 0
        self.total_resources_collected = 0

    @log_action
    def travel_to_planet(self) -> None:
        if not self.ship.travel():
            print(f"Not enough fuel! Need {self.ship.fuel_cost}, have {self.ship.fuel}.")
            return

        self.current_planet = next(self.planets_gen)
        self.planets_visited += 1
        print(f"Traveling to {self.current_planet.name}...")
        print(f"Fuel consumed: {self.ship.fuel_cost} | Remaining fuel: {self.ship.fuel}")

    @timer
    @log_action
    def explore_planet(self) -> None:
        if self.current_planet is None:
            print("You haven't traveled to any planet yet!")
            return

        if self.current_planet.explored:
            print(f"{self.current_planet.name} has already been explored!")
            return

        print(f"Exploring {self.current_planet.name}...")
        damage = random.randint(0, self.current_planet.danger)
        self.ship.take_damage(damage)
        print(f"Danger level: {self.current_planet.danger} | Hull damage: {damage}")

        if not self.ship.is_operational():
            print("CRITICAL DAMAGE! Spaceship destroyed!")
            return

        self.current_planet.explored = True
        self.planets_explored += 1
        self.ship.research_points += self.current_planet.research_points

        num_resources = random.randint(1, 3)
        found_resources = [next(self.resources_gen) for _ in range(num_resources)]
        found_names = [res.name for res in found_resources]
        print(f"Resources found: {', '.join(found_names)}")

        for res in found_resources:
            if self.ship.cargo.add_resource(res):
                self.total_resources_collected += 1
            else:
                print(f"Not enough cargo space for {res.name} (Weight: {res.weight})!")

        print(f"Research points earned: {self.current_planet.research_points}")

    @log_action
    def use_usable_resource(self) -> None:
        usable_items = [
            item for item in self.ship.cargo.items
            if item.name in ("Fuel Cell", "Repair Kit")
        ]

        if not usable_items:
            print("No usable resources (Fuel Cell or Repair Kit) in cargo hold.")
            return

        print("Available usable resources:")
        for idx, item in enumerate(usable_items, 1):
            print(f"{idx}. {item.name}")

        choice = input("Select resource number to use (or 0 to cancel): ").strip()
        if not choice.isdigit():
            print("Invalid input.")
            return

        idx = int(choice)
        if idx == 0:
            return
        if 1 <= idx <= len(usable_items):
            selected = usable_items[idx - 1]
            if selected.name == "Fuel Cell":
                self.ship.refuel(25)
                print(f"Used Fuel Cell! Fuel restored by 25 ({self.ship.fuel}/{self.ship.max_fuel}).")
            elif selected.name == "Repair Kit":
                self.ship.repair(30)
                print(f"Used Repair Kit! HP restored by 30 ({self.ship.hp}/{self.ship.max_hp}).")
            self.ship.cargo.remove_resource(selected)
        else:
            print("Invalid selection.")
