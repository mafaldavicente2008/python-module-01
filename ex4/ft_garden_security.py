class Plant():
    def __init__(self, name: str, height: float, days: int) -> None:
        self._name = name
        self._days = 0
        self._height = 0.0
        self.set_height(height)
        self.set_age(days)

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._days} days old")

    def age(self) -> None:
        self._days += 1

    def grow(self, tall: float) -> None:
        self._height = round(self._height + tall, 1)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days

    def set_height(self, height: float) -> bool:
        if (height < 0):
            print(f"{self._name}: Error, height can't be negative")
            return False
        self._height = round(height, 1)
        return True

    def set_age(self, days: int) -> bool:
        if (days < 0):
            print(f"{self._name}: Error, age can't be negative")
            return False
        self._days = days
        return True


def main() -> None:
    print("=== Garden Security System ===")
    Rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    Rose.show()
    if (Rose.set_height(25)):
        print(f"\nHeight updated: {Rose.get_height()}cm")
    if (Rose.set_age(30)):
        print(f"Age updated: {Rose.get_age()} days\n")
    if not Rose.set_height(-15):
        print("Height update rejected")
    if not Rose.set_age(-2):
        print("Age update rejected")
    print("\nCurrent state: ", end="")
    Rose.show()


if __name__ == "__main__":
    main()
