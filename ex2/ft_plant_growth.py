class Plant():
    name: str
    height: float
    days: int

    def __init__(self, name: str, height: float, days: int) -> None:
        self.name = name
        self.height = height
        self.days = days

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.days} days old")

    def age(self) -> None:
        self.days += 1

    def grow(self, tall: float) -> None:
        self.height = round(self.height + tall, 1)


def main() -> None:
    growth: float
    Rose = Plant("Rose", 25.0, 30)

    growth = 0
    print("=== Garden Plant Growth ===")
    Rose.show()
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        Rose.age()
        Rose.grow(0.8)
        Rose.show()
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    main()
