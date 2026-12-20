class Resource:
    def __init__(self, name: str, weight: int, value: int, rarity: str):
        self.name = name
        self.weight = weight
        self.value = value
        self.rarity = rarity

    def __str__(self) -> str:
        return f"{self.name} (Weight: {self.weight}, Value: {self.value}, Rarity: {self.rarity})"

    def __repr__(self) -> str:
        return f"Resource('{self.name}', {self.weight}, {self.value}, '{self.rarity}')"


class CargoHold:
    def __init__(self, owner_ship):
        self.owner_ship = owner_ship
        self.items: list[Resource] = []

    @property
    def max_capacity(self) -> int:
        return self.owner_ship.capacity

    def get_total_weight(self) -> int:
        return sum(item.weight for item in self.items)

    def get_total_value(self) -> int:
        return sum(item.value for item in self.items)

    def add_resource(self, resource: Resource) -> bool:
        if self.get_total_weight() + resource.weight <= self.max_capacity:
            self.items.append(resource)
            return True
        return False

    def remove_resource(self, resource: Resource) -> bool:
        if resource in self.items:
            self.items.remove(resource)
            return True
        return False

    def show_resources(self) -> None:
        if not self.items:
            print("Cargo hold is empty.")
            return
        print(f"--- Cargo Hold ({self.get_total_weight()}/{self.max_capacity}) ---")
        for idx, item in enumerate(self.items, 1):
            print(f"{idx}. {item}")
