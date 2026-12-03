from livecoding.bakery.domain.ingredient import Ingredient, UnitOfMeasurement
from livecoding.bakery.domain.ingredient_amount import IngredientAmount
from livecoding.bakery.domain.recipe import Recipe

"""
    Ingredients
"""
flour = Ingredient(101, "Plain flour", UnitOfMeasurement.GRAM)
water = Ingredient(102, "Water", UnitOfMeasurement.MILLILITRE)
salt = Ingredient(103, "Salt", UnitOfMeasurement.GRAM)
yeast = Ingredient(104, "Instant yeast", UnitOfMeasurement.GRAM)
milk = Ingredient(105, "Milk", UnitOfMeasurement.MILLILITRE)
butter = Ingredient(106, "Butter", UnitOfMeasurement.GRAM)
sugar = Ingredient(107, "Sugar", UnitOfMeasurement.GRAM)
egg = Ingredient(108, "Egg", UnitOfMeasurement.UNIT)
cocoa = Ingredient(109, "Cocoa powder", UnitOfMeasurement.GRAM)
apple = Ingredient(110, "Apple", UnitOfMeasurement.UNIT)
cinnamon = Ingredient(111, "Ground cinnamon", UnitOfMeasurement.GRAM)

ingredients = [
    flour, water, salt, yeast, milk, butter,
    sugar, egg, cocoa, apple, cinnamon,
]

print(20 * "-" + "[ Ingredients ] " + 20 * "-")

for ingr in ingredients:
    print(ingr)

"""
    Recipes
"""

recipes = [
    Recipe(
        201, "White bread",
        [
            IngredientAmount(flour, 500),
            IngredientAmount(water, 325),
            IngredientAmount(yeast, 7),
            IngredientAmount(salt, 9),
        ],
        "Mix and knead the dough. Let it double in size, shape it into a loaf, "
        "let it rise again, then bake at 220°C for 30 minutes.",
    ),
    Recipe(
        202, "Flatbread",
        [
            IngredientAmount(flour, 250),
            IngredientAmount(water, 150),
            IngredientAmount(salt, 4),
        ],
        "Mix and knead the dough. Rest for 20 minutes, divide into six balls, "
        "roll them thinly and cook on both sides in a hot, dry pan.",
    ),
    Recipe(
        203, "Milk rolls",
        [
            IngredientAmount(flour, 400),
            IngredientAmount(milk, 250),
            IngredientAmount(butter, 40),
            IngredientAmount(yeast, 5),
            IngredientAmount(sugar, 20),
            IngredientAmount(salt, 6),
        ],
        "Knead the ingredients into a soft dough and let it double in size. "
        "Shape into eight rolls, let them rise again and bake at 190°C for 18 minutes.",
    ),
    Recipe(
        204, "Shortbread",
        [
            IngredientAmount(flour, 240),
            IngredientAmount(butter, 160),
            IngredientAmount(sugar, 80),
        ],
        "Beat the softened butter and sugar together, then mix in the flour. "
        "Roll out, cut into fingers, chill and bake at 160°C for 20 minutes.",
    ),
    Recipe(
        205, "Chocolate shortbread",
        [
            IngredientAmount(flour, 210),
            IngredientAmount(cocoa, 30),
            IngredientAmount(butter, 160),
            IngredientAmount(sugar, 80),
        ],
        "Beat the softened butter and sugar together. Fold in the flour and cocoa, "
        "roll out, cut into rounds, chill and bake at 160°C for 18 minutes.",
    ),
    Recipe(
        206, "Thin pancakes",
        [
            IngredientAmount(flour, 125),
            IngredientAmount(milk, 300),
            IngredientAmount(egg, 2),
            IngredientAmount(butter, 20),
        ],
        "Whisk the flour, milk and eggs into a smooth batter. Melt the butter "
        "and use a little to coat the pan before cooking each pancake on both sides.",
    ),
    Recipe(
        207, "Apple crumble",
        [
            IngredientAmount(apple, 4),
            IngredientAmount(cinnamon, 2),
            IngredientAmount(flour, 150),
            IngredientAmount(butter, 90),
            IngredientAmount(sugar, 80),
        ],
        "Slice the apples, toss with cinnamon and place in a baking dish. Rub the "
        "butter into the flour, stir in the sugar, scatter over the apples and "
        "bake at 180°C for 35 minutes.",
    ),
    Recipe(
        208, "Cocoa brownies",
        [
            IngredientAmount(butter, 120),
            IngredientAmount(sugar, 180),
            IngredientAmount(cocoa, 50),
            IngredientAmount(egg, 2),
            IngredientAmount(flour, 65),
        ],
        "Melt the butter, stir in the sugar and cocoa, then let the mixture cool "
        "slightly. Beat in the eggs, fold in the flour and bake in a lined "
        "20 cm square tin at 175°C for 22 minutes.",
    ),
    Recipe(
        209, "Sponge cake",
        [
            IngredientAmount(egg, 4),
            IngredientAmount(sugar, 120),
            IngredientAmount(flour, 120),
        ],
        "Whisk the eggs and sugar until thick enough to leave a ribbon when the "
        "whisk is lifted. Gently fold in the sifted flour, pour into a lined "
        "20 cm cake tin and bake at 175°C for 25 minutes.",
    ),
    Recipe(
        210, "Baked apple custard",
        [
            IngredientAmount(apple, 2),
            IngredientAmount(milk, 250),
            IngredientAmount(egg, 3),
            IngredientAmount(sugar, 60),
            IngredientAmount(flour, 50),
            IngredientAmount(cinnamon, 1),
        ],
        "Thinly slice the apples and arrange them in a shallow baking dish. "
        "Whisk the remaining ingredients together, pour over the apples and "
        "bake at 180°C for 35 minutes, until the centre is just set.",
    ),
]

print("\n" * 3)
print(20 * "-" + "[ Recipes ] " + 20 * "-")
for recipe in recipes:
    print(recipe)
