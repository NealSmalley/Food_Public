
from To_do_list.db.Tables.Recipes_Table import get_all_recipes_and_ingredients


def shopping_list(recipes):
    all_recipes_and_ingredients = get_all_recipes_and_ingredients()
    unique_ingredients = set()
    for recipe in recipes:
        ingredients = all_recipes_and_ingredients[recipe]
        clean_ingredients = ingredients.split("+")
        unique_ingredients.update(clean_ingredients)
    return unique_ingredients

def temp_manual_food_exclude(foods):
    final_foods = []
    excluded = [
                "onion",
                "chili powder",
                "chicken breast", #should just be chicken in the recipe
                "bell pepper",
                "oregano",
                "mexican cheese" #somehow combined with shredded cheese
                ]
    for food in foods:
        if food not in excluded:
            final_foods.append(food)
    return final_foods
    

def temp_exclude_food_in_house(foods):
    food_in_house = [
        "flour",
        "olive oil",
        "pepper",
        "garlic powder",
        "cumin",
        "oil",
        "sesame oil",
        "soy sauce",
        "pasta",
        "garlic",
        "vegetable oil",
        "taco seasoning",
        "lettuce",
        "butter",
        "salt"
    ]
    final_food = []
    for food in foods:
        if food not in food_in_house:
            final_food.append(food)
    return final_food




def excluded_food(foods):
    food_list = temp_manual_food_exclude(foods)
    food_list = temp_exclude_food_in_house(food_list)
    return food_list


if __name__ == "__main__":
    recipes = ["fried rice","chicken pot pasta","tacos","chicken quesadillas"]
    unique_ingredients = shopping_list(recipes)
    final_list = excluded_food(unique_ingredients)
    for food in final_list:
        print(food)