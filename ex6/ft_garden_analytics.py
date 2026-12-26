class Plant():
    class _Stats:
        def __init__(self) -> None:
            self._grows = 0
            self._ages = 0
            self._shows = 0

        def add_grow(self) -> None:
            self._grows += 1

        def add_age(self) -> None:
            self._ages += 1

        def add_show(self) -> None:
            self._shows += 1

        def display(self) -> None:
            print(f"Stats: {self._grows} grow, {self._ages} age, "
                  f"{self._shows} show")

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._age = 0
        self._height = 0.0
        self._stats = Plant._Stats()
        self.set_height(height)
        self.set_age(age)

    def show(self) -> None:
        self._stats.add_show()
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def age(self) -> None:
        self._age += 1
        self._stats.add_age()

    def grow(self, tall: float) -> None:
        self._stats.add_grow()
        self._height = round(self._height + tall, 1)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def get_name(self) -> str:
        return self._name

    def set_height(self, height: float) -> bool:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = round(height, 1)
        return True

    def set_age(self, age: int) -> bool:
        if (age < 0):
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._age = age
        return True

    @staticmethod
    def is_older_than_a_year(age: int) -> bool:
        print(f"Is {age} days more than a year? -> ", end="")
        if (age > 365):
            return True
        return False

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    def get_stats(self) -> "Plant._Stats":
        return self._stats


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloom = False

    def bloom(self) -> None:
        self._bloom = True

    def get_bloom(self) -> bool:
        return self._bloom

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if (self.get_bloom()):
            print(f"{self.get_name()} is blooming beautifully!")
        else:
            print(f"{self.get_name()} has not bloomed yet")


class Tree(Plant):
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shades = 0

        def add_shade(self) -> None:
            self._shades += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shades} shade")

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        self._trunk_diameter = round(trunk_diameter, 1)
        self._shade = 0
        self._tree_stats = Tree._TreeStats()
        self._stats = self._tree_stats

    def get_trunk(self) -> float:
        return self._trunk_diameter

    def produce_shade(self) -> None:
        self._tree_stats.add_shade()
        print(f"Tree {self._name} now produces a shade\
 of {self._height}cm long and\
 {self._trunk_diameter}cm wide.")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, age)
        self._nutritional_value = 0
        self._harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest Season: {self._harvest_season}")
        print(f"Nutricional Value: {self._nutritional_value}")

    def grow(self, tall: float) -> None:
        super().grow(tall)
        self._nutritional_value += 1

    def age(self) -> None:
        super().age()
        self.grow(2.1)


class Seed (Flower):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        color: str
    ) -> None:
        super().__init__(name, height, age, color)
        self._seeds = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.get_stats().display()


def main() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    if (Plant.is_older_than_a_year(30)):
        print("True")
    else:
        print("False")
    if (Plant.is_older_than_a_year(400)):
        print("True")
    else:
        print("False")
    print("==Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)
    rose.bloom()
    rose.grow(8.0)
    rose.show()
    display_stats(rose)
    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)
    oak.produce_shade()
    display_stats(oak)
    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    sunflower.grow(10.0)
    for i in range(20):
        sunflower.age()
    sunflower.bloom()
    sunflower.show()
    display_stats(sunflower)
    print("\n=== Anonymous")
    anonymous = Plant.anonymous()
    anonymous.show()
    display_stats(anonymous)


if __name__ == "__main__":
    main()
