class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        growth_rate: float,
    ) -> None:
        self._name = name

        self._height = 0.0
        self._age_days = 0
        self._growth_rate = 0.0

        if self._is_valid_height(height):
            self._height = height
        if self._is_valid_age(age_days):
            self._age_days = age_days
        if self._is_valid_growth_rate(growth_rate):
            self._growth_rate = growth_rate

    def _is_valid_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            return False
        return True

    def _is_valid_age(self, age_days: int) -> bool:
        if age_days < 0:
            print(f"{self._name}: Error, age can't be negative")
            return False
        return True

    def _is_valid_growth_rate(self, growth_rate: float) -> bool:
        if growth_rate < 0:
            print(f"{self._name}: Error, growth_rate can't be negative")
            return False
        return True

    def set_height(self, height: float) -> None:
        if not self._is_valid_height(height):
            print("Height update rejected")
            return
        self._height = height
        print(f"Height updated: {height}cm")

    def set_age(self, age: int) -> None:
        if not self._is_valid_age(age):
            print("Age update rejected")
            return
        self._age_days = age
        print(f"Age updated: {age} days")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age_days

    def show(self) -> None:
        print(
            f"{self._name}: {self._height:.1f}cm, ",
            f"{self._age_days} days old",
            sep="",
        )

    def grow(self) -> None:
        self._height += self._growth_rate

    def age(self) -> None:
        self._age_days += 1


def main() -> None:
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15.0, 10, 0.8)

    print("Plant created: ", end="")
    rose.show()
    print()

    rose.set_height(25)
    rose.set_age(30)
    print()

    rose.set_height(-4.2)
    rose.set_age(-42)
    print()

    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
