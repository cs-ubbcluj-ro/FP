from enum import Enum

from livecoding.bakery.domain.bakery_entity import BakeryEntity


class UnitOfMeasurement(Enum):
    GRAM = 1,
    MILLILITRE = 2,
    SPOONFUL = 3,
    UNIT = 4


# An object of type Ingredient is also a BakeryEntity!
class Ingredient(BakeryEntity):
    def __init__(self, object_id: int, object_name: str, unit: UnitOfMeasurement):
        # Call the constructor of the super class
        super().__init__(object_id, object_name)
        self._unit = unit

    @property
    def unit(self):
        return self._unit

    def __str__(self):
        # super() is like the self of the base class :)
        return super().__str__() + f" unit=({self.unit})"


flour = Ingredient(100, "Flour 750", UnitOfMeasurement.GRAM)

print(flour.id, flour.name, flour.unit)
print(flour)
