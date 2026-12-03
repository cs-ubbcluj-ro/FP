from livecoding.bakery.domain.bakery_entity import BakeryEntity
from livecoding.bakery.domain.ingredient_amount import IngredientAmount


class Recipe(BakeryEntity):
    def __init__(self, object_id: int, name: str, ingredients: list[IngredientAmount], instructions: str):
        super().__init__(object_id, name)
        self._ingredients = ingredients
        self._instructions = instructions

    @property
    def ingredients(self) -> list[IngredientAmount]:
        # FIXME The list of ingredients should not be modifiable via this property
        return self._ingredients

    @property
    def instructions(self) -> str:
        return self._instructions

    def __str__(self):
        result = f"Recipe - {super().__str__()} with ingredient amounts:\n"
        for ingr in self.ingredients:
            result += f"\t{ingr.__str__()}\n"
        return result
