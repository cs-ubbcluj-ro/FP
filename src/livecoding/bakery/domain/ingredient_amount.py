from livecoding.bakery.domain.ingredient import Ingredient


class IngredientAmount:
    def __init__(self, ingredient: Ingredient, quantity: int):
        self._ingredient = ingredient
        self._quantity = quantity

    @property
    def ingredient(self) -> Ingredient:
        return self._ingredient

    @property
    def quantity(self) -> int:
        return self._quantity

    def __str__(self):
        return f"<({self.ingredient.id},{self.ingredient.name}), use {self.quantity} {self.ingredient.unit.name}>"

    def __repr__(self):
        return str(self)