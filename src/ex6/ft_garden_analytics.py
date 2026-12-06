DAYS_PER_YEAR = 365


class Plant:
    class _Stats:
        def __init__(self) -> None:
            self._grow_calls = 0
            self._age_calls = 0
            self._show_calls = 0

        def record_grow(self) -> None:
            self._grow_calls += 1

        def record_age(self) -> None:
            self._age_calls += 1

        def record_show(self) -> None:
            self._show_calls += 1

        def display(self) -> None:
            print(
                f"Stats: {self._grow_calls} grow, "
                f"{self._age_calls} age, {self._show_calls} show",
            )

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

        self._stats = self._Stats()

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
        self._stats.record_show()

    def grow(self) -> None:
        self._height += self._growth_rate
        self._stats.record_grow()

    def age(self, days: int = 1) -> None:
        self._age_days += days
        self._stats.record_age()

    @staticmethod
    def is_older_than_a_year(age_days: int) -> bool:
        return age_days > DAYS_PER_YEAR

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0, 0.0)

    def show_stats(self) -> None:
        self._stats.display()


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        growth_rate: float,
        color: str,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate)
        self._color = color
        self._is_blooming = False

    def bloom(self) -> None:
        self._is_blooming = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if self._is_blooming:
            print(f"{self._name} is blooming beautifully!")
        else:
            print(f"{self._name} has not bloomed yet")


class Tree(Plant):
    class _Stats(Plant._Stats):  # noqa: SLF001  # subclass extends it
        def __init__(self) -> None:
            super().__init__()
            self._shade_calls = 0

        def record_shade(self) -> None:
            self._shade_calls += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade_calls} shade")

    _stats: "Tree._Stats"

    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        growth_rate: float,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate)
        self._trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of {self._height:.1f}cm "
            f"long and {self._trunk_diameter:.1f}cm wide.",
        )
        self._stats.record_shade()


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age_days: int,
        growth_rate: float,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate)
        self._harvest_season = harvest_season
        self._nutritional_value = 0.0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {round(self._nutritional_value)}")

    def grow(self) -> None:
        super().grow()
        self._nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self._nutritional_value += 0.5 * days


class Seed(Flower):
    def __init__(  # noqa: PLR0913 - Flower args plus the seed count
        self,
        name: str,
        height: float,
        age_days: int,
        growth_rate: float,
        color: str,
        seed_count: int,
    ) -> None:
        super().__init__(name, height, age_days, growth_rate, color)
        self._seed_count = seed_count
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = self._seed_count

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seeds}")


def display_stats(plant: Plant) -> None:
    plant.show_stats()


def main() -> None:
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_a_year(30)}")
    print(
        f"Is 400 days more than a year? -> {Plant.is_older_than_a_year(400)}",
    )

    print()

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, 8.0, "red")
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)

    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 0.2, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_stats(oak)

    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, 30.0, "yellow", 42)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_stats(sunflower)

    print()

    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_stats(anonymous)


if __name__ == "__main__":
    main()
