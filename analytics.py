from resources import Resource
from ships import SpaceShip


def sort_resources_by_value(resources: list[Resource]) -> list[Resource]:
    return sorted(resources, key=lambda r: r.value, reverse=True)


def filter_valuable_resources(resources: list[Resource], min_value: int = 100) -> list[Resource]:
    return list(filter(lambda r: r.value >= min_value, resources))


def get_resource_names(resources: list[Resource]) -> list[str]:
    return list(map(lambda r: r.name, resources))


def get_light_resources(resources: list[Resource], max_weight: int = 10) -> list[Resource]:
    return [r for r in resources if r.weight <= max_weight]


def count_resources_by_type(resources: list[Resource]) -> dict[str, int]:
    unique_names = {r.name for r in resources}
    return {name: sum(1 for r in resources if r.name == name) for name in unique_names}


def calculate_total_value(resources: list[Resource]) -> int:
    return sum(r.value for r in resources)


def get_top_resources(resources: list[Resource], top_n: int = 3) -> list[Resource]:
    return sorted(resources, key=lambda r: r.value, reverse=True)[:top_n]


def print_expedition_report(
    ship: SpaceShip,
    planets_visited: int,
    planets_explored: int,
    total_collected: int
) -> None:
    cargo_items = ship.cargo.items
    total_value = calculate_total_value(cargo_items)
    top_3 = get_top_resources(cargo_items, 3)
    expedition_score = total_value + ship.research_points

    print("\n" + "=" * 12 + " EXPEDITION REPORT " + "=" * 12)
    print(f"Ship: {ship.name}")
    print(f"Ship type: {ship.__class__.__name__}\n")

    print(f"Planets visited: {planets_visited}")
    print(f"Planets explored: {planets_explored}")
    print(f"Resources collected: {total_collected}")
    print(f"Total resource value: {total_value}")
    print(f"Research points: {ship.research_points}\n")

    print(f"Remaining HP: {ship.hp}/{ship.max_hp}")
    print(f"Remaining fuel: {ship.fuel}/{ship.max_fuel}")
    print(f"Cargo weight: {ship.cargo.get_total_weight()}/{ship.capacity}\n")

    print("TOP 3 RESOURCES:")
    if not top_3:
        print("No resources in cargo hold.")
    else:
        for idx, res in enumerate(top_3, 1):
            print(f"{idx}. {res.name} - {res.value}")

    print(f"\nExpedition score: {expedition_score}")
    print("=" * 43 + "\n")
