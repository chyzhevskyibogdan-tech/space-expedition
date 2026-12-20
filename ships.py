from __future__ import annotations
from resources import CargoHold


class SpaceShip:
    ships_created: int = 0

    def __init__(self, name: str, max_hp: int, max_fuel: int, capacity: int, fuel_cost: int):
        self.name = name
        self.max_hp = max_hp
        self.max_fuel = max_fuel
        self._hp = max_hp
        self._fuel = max_fuel
        self.capacity = capacity
        self.fuel_cost = fuel_cost
        self.cargo = CargoHold(self)
        self.special_available = False
        self.research_points = 0
        SpaceShip.ships_created += 1

    @property
    def hp(self) -> int:
        return self._hp

    @hp.setter
    def hp(self, value: int) -> None:
        self._hp = max(0, min(value, self.max_hp))

    @property
    def fuel(self) -> int:
        return self._fuel

    @fuel.setter
    def fuel(self, value: int) -> None:
        self._fuel = max(0, min(value, self.max_fuel))

    def travel(self) -> bool:
        if self.fuel < self.fuel_cost:
            return False
        self.fuel -= self.fuel_cost
        self.special_available = True
        return True

    def take_damage(self, amount: int) -> None:
        self.hp -= amount

    def repair(self, amount: int) -> None:
        self.hp += amount

    def refuel(self, amount: int) -> None:
        self.fuel += amount

    def is_operational(self) -> bool:
        return self.hp > 0

    def special(self) -> str:
        """Поліморфний метод, який перевизначається в кожному підкласі."""
        raise NotImplementedError("Subclasses must implement special()")

    def __str__(self) -> str:
        return (
            f"[{self.__class__.__name__}] {self.name} | "
            f"HP: {self.hp}/{self.max_hp} | "
            f"Fuel: {self.fuel}/{self.max_fuel} | "
            f"Cargo: {self.cargo.get_total_weight()}/{self.capacity}"
        )

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(name='{self.name}')"


class Scout(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=80, max_fuel=150, capacity=50, fuel_cost=10)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.refuel(15)
        self.special_available = False
        return f"Scout ability used! Solar sails restored 15 fuel ({self.fuel}/{self.max_fuel})."


class CargoShip(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=150, max_fuel=100, capacity=200, fuel_cost=20)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.capacity += 10
        self.special_available = False
        return f"CargoShip ability used! Cargo hold expanded by +10 (New capacity: {self.capacity})."


class ResearchShip(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=100, max_fuel=120, capacity=100, fuel_cost=15)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.research_points += 20
        self.special_available = False
        return f"ResearchShip ability used! Deep scan earned +20 RP (Total RP: {self.research_points})."


class RepairFrigate(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=140, max_fuel=110, capacity=90, fuel_cost=15)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.repair(25)
        self.special_available = False
        return f"RepairFrigate ability used! Nano-drones repaired 25 HP ({self.hp}/{self.max_hp})."


class BattleCruiser(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=200, max_fuel=90, capacity=80, fuel_cost=25)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.max_hp += 15
        self.repair(15)
        self.special_available = False
        return f"BattleCruiser ability used! Armor reinforced (+15 max HP: {self.hp}/{self.max_hp})."


class Tanker(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=130, max_fuel=250, capacity=120, fuel_cost=18)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.refuel(40)
        self.special_available = False
        return f"Tanker ability used! Fuel synthesizer produced 40 fuel ({self.fuel}/{self.max_fuel})."


class Interceptor(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=70, max_fuel=130, capacity=40, fuel_cost=12)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.fuel_cost = max(5, self.fuel_cost - 2)
        self.special_available = False
        return f"Interceptor ability used! Engine tuned, fuel cost reduced to {self.fuel_cost}."


class Flagship(SpaceShip):
    def __init__(self, name: str):
        super().__init__(name=name, max_hp=150, max_fuel=150, capacity=150, fuel_cost=18)

    def special(self) -> str:
        if not self.special_available:
            return "Special ability is not available yet. Travel first!"
        self.repair(10)
        self.refuel(10)
        self.capacity += 5
        self.research_points += 10
        self.special_available = False
        return "Flagship ability used! All systems boosted (+10 HP, +10 fuel, +5 capacity, +10 RP)."


SHIP_TYPES = {
    "1": Scout,
    "2": CargoShip,
    "3": ResearchShip,
    "4": RepairFrigate,
    "5": BattleCruiser,
    "6": Tanker,
    "7": Interceptor,
    "8": Flagship,
}


def create_ship(ship_type_choice: str, name: str) -> SpaceShip | None:
    ship_cls = SHIP_TYPES.get(ship_type_choice)
    if ship_cls:
        return ship_cls(name)
    return None
