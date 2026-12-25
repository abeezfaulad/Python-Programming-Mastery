"""Scale ingredient quantities to a new serving count.

Run this module directly to see a small example.
"""


def scale_recipe(ingredients, original_servings, target_servings):
    if original_servings <= 0 or target_servings <= 0:
        raise ValueError("serving counts must be positive")
    factor = target_servings / original_servings
    return {name: quantity * factor for name, quantity in ingredients.items()}


if __name__ == "__main__":
    print(scale_recipe({"rice_g": 200, "water_ml": 400}, 2, 5))
