# Libraries
import requests
import re
from tabulate import tabulate
import textwrap
import sys
from bs4 import BeautifulSoup
from art import *

API_KEY = "0ea817bb23664cc7a046a03fdf73fb4b"

# Main Function
def main():
    tprint("RecipeRadar")
    ingredients = get_ingredients()
    number_of_recipes = get_recipe_amount()
    try:
        json_data = get_data(ingredients, number_of_recipes)
        for n in range(int(number_of_recipes)):
            print(f"Recipe {n+1} out of {number_of_recipes}")
            recipe = Recipe(json_data[n])
            instructions = get_instructions(recipe)
            if instructions[0] == recipe.id:
                print(f"{print_pretty(recipe, instructions[1], ingredients)}\n")
            else:
                print(f"{print_pretty(recipe, ingredients)}\n")
    except NameError:
        sys.exit("Couldn't find a recipe :(")



# Classes
class Recipe:
    used_ingredients = []
    missed_ingredients = []
    def __init__(self, data):
        self.missed_ingredients = []
        self.used_ingredients = []
        self.used_ingredients_count = data["usedIngredientCount"]
        self.missed_ingredients_count = data["missedIngredientCount"]
        self.title = data["title"]
        self.mess_used_ingredients = data["usedIngredients"]
        self.mess_missed_ingredients = data["missedIngredients"]
        # hendeling the missed ingredients
        for ingrediant in self.mess_missed_ingredients:
            self.missed_ingredients.append(ingrediant["original"])

        # hendeling the used ingredients
        for ingrediantt in self.mess_used_ingredients:
            self.used_ingredients.append(ingrediantt["original"])

        self.likes = data["likes"]
        self.id = data["id"]


    def __str__(self):
        missed_ingredients_str = ""
        for ingredient in self.missed_ingredients:
            missed_ingredients_str += f" {ingredient}\n"

        used_ingredients_str = ""
        for ingredient in self.used_ingredients:
            used_ingredients_str += f" {ingredient}\n"

        return f"title: {self.title} \n\nUsed Ingredients: \n{used_ingredients_str} \nMissed Ingredients: \n{missed_ingredients_str} \nlikes: {self.likes}"



class Ingredient:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return f"{self.name}"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if matches := re.match(r"^[ ]*([a-zA-Z]+[ ]{0,1}[a-zA-Z]+)[ ]*$", name):
            self._name = matches.group()
        else:
            raise ValueError("Invalid ingredient")


# Functions
def get_instructions(recipe):
    id = recipe.id
    recipe_info_url = f"https://api.spoonacular.com/recipes/{id}/information?apiKey={API_KEY}"
    recipe_info_response = requests.get(recipe_info_url)
    recipe_info_data = recipe_info_response.json()
    instructions_html = recipe_info_data.get('instructions', 'No instructions available')

    soup = BeautifulSoup(instructions_html, 'html.parser')
    instructions_text = soup.get_text(separator='\n')

    line_width = 60
    wrapped_instruction = textwrap.fill(instructions_text, width=line_width)

    list = [id, wrapped_instruction]
    return(list)


def get_ingredients():
    ingredients = []
    print("Enter your ingredients one by one, press ctrl-d when you are done.")
    while True:
        try:
            try:
                ingredient = Ingredient(input("Enter ingredient: "))
                ingredients.append(ingredient)
            except ValueError:
                print("Invalid Ingredient")

        except EOFError:
            print("")
            if len(ingredients) == 0:
                while True:
                    answer = input(f"There was 0 ingredients entered, do you want to try again?\n(YES/NO)\n")
                    if answer.lower() in {"yes" , "y"}:
                        ingredients.clear()
                        break
                    elif answer.lower() in {"no", "n"}:
                        sys.exit("No ingredients were given")
                    else:
                        print("Invalid input")
                continue
            else:
                return ingredients


def get_data(ingredients_list, number="1"):
    ingredients = ""
    for ingredient in ingredients_list:
        ingredients = f"{ingredients},{ingredient}"
    ingredients = ingredients.lstrip(",")
    url = f"https://api.spoonacular.com/recipes/findByIngredients?ingredients={ingredients}&number={number}&apiKey={API_KEY}"
    response = requests.get(url)
    if response.status_code == 200:
        json_data = response.json()
        if not json_data:
            raise NameError("couldnt find a recipe")
        else:
            return json_data
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        sys.exit("")


def get_recipe_amount():
    print(f"How many recipe do you want to get? \npick a number between 1-5")
    while True:
        inp = input("")
        if matches := re.match(r"^[1-5]$", inp):
            number = matches.group()
            break
        else:
            print("not in range, please pick a number between 1-5")

    return number


def print_pretty(recipe, instructions="There is no correct instructions...", ingredients_list=[]):
    missed_ingredients_str = ""
    for ingredient in recipe.missed_ingredients:
        ingredient_str = f" {ingredient}"
        missed_ingredients_str += f"{ingredient_str}\n"

    used_ingredients_str = ""
    for ingredient in recipe.used_ingredients:
        ingredient_str = f" {ingredient}"
        used_ingredients_str += f"{ingredient_str}\n"

    data = [
        ["Used Ingredients:", f"You used {recipe.used_ingredients_count} out of {len(ingredients_list)} ingredients: \n{used_ingredients_str}"],
        ["Missed Ingredients:", f"You are missing {recipe.missed_ingredients_count} ingredients: \n{missed_ingredients_str}"],
        ["Likes:", recipe.likes],
        ["instructions", instructions]
        ]

    headers = ["Title:", recipe.title]
    return tabulate(data, headers=headers, tablefmt='fancy_grid')


if __name__ == "__main__":
    main()
