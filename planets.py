import random
from resources import Resource


class Planet:
    def __init__(self, name: str, planet_type: str, danger: int, research_points: int):
        self.name = name
        self.planet_type = planet_type
        self.danger = danger
        self.research_points = research_points
        self.explored = False

    def __str__(self) -> str:
        return f"{self.name} ({self.planet_type}) - Danger: {self.danger}, RP: {self.research_points}"


PLANETS_DATA = [
    ("Mars Prime", "Desert", 10, 15),
    ("Ice World", "Ice", 15, 25),
    ("Volcanus", "Volcanic", 30, 40),
    ("Green Nova", "Forest", 5, 10),
    ("Crystal Moon", "Crystal", 20, 35),
    ("Dark Planet", "Unknown", 40, 60),
]

RESOURCES_DATA = [
    ("Iron", 10, 20, "Common"),
    ("Titanium", 15, 50, "Uncommon"),
    ("Crystal", 5, 100, "Rare"),
    ("Fuel Cell", 8, 40, "Common"),
    ("Repair Kit", 10, 60, "Uncommon"),
    ("Alien Artifact", 3, 300, "Legendary"),
]


def planet_generator():
    """Генератор планет, що повертає випадковий об'єкт Planet через yield."""
    while True:
        data = random.choice(PLANETS_DATA)
        yield Planet(*data)


def resource_generator():
    """Генератор ресурсів, що повертає випадковий об'єкт Resource через yield."""
    while True:
        data = random.choice(RESOURCES_DATA)
        yield Resource(*data)
