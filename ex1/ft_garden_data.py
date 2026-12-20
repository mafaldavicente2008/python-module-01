class Plant():
    name : str
    height: int
    age: int

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def main() -> None:
    Rose = Plant()
    Sunflower = Plant()
    Cactus = Plant()

    Rose.name = "Rose"
    Rose.height = 35
    Rose.age = 30
    Sunflower.name = "Sunflower"
    Sunflower.height = 80
    Sunflower.age = 45
    Cactus.name = "Cactus"
    Cactus.height = 15
    Cactus.age = 120

    print("=== Garden Plant Registry ===")
    Rose.show()
    Sunflower.show()
    Cactus.show()


if __name__ == "__main__":
    main()
