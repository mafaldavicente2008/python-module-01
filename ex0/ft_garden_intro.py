#!/usr/bin/env python3

def main() -> None:
    name = "Rose"
    height = 25
    age = 30
    print("=== Welcome to My Garden ===")
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print("=== End of Program ===")


# uses __name__ == "__main__" because the function wasn't imported
if __name__ == "__main__":
    main()
