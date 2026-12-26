class Plant():
    name: str
    height: float
    age: int

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:
    growth: float
    Rose = Plant("Rose", 25.0, 30)

    growth = 0
    print("=== Garden Plant Growth ===")
    Rose.show()
    for i in range(7):
        print(f"=== Day {i + 1} ===")
        growth = round(growth + 0.8, 1)
        Rose.height = round(Rose.height + 0.8, 1)
        Rose.age += 1
        Rose.show()
    print(f"Growth this week: {growth}cm")


if __name__ == "__main__":
    main()
