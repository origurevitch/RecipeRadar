# **RecipeRadar**

#### Video Demo: <https://youtu.be/l8wQgK77UA4>

#### Description:

RecipeRadar is a Python application designed to simplify the process of finding recipes based on the available ingredients of users. With RecipeRadar, users can effortlessly discover new and exciting dishes to try at home by entering a list of ingredients they have on hand. Leveraging the Spoonacular API, RecipeRadar retrieves a large selection of recipes that suits to the user's input, providing detailed information such as recipe names, required ingredients, cooking instructions, and the number of likes each recipe has received.

The application's intuitive interface makes it easy for users to input their ingredients and navigate through the search results. Users can quickly scan through recipe details and choose the ones that best match their preferences and dietary restrictions. RecipeRadar provides users the ability to explore a wide range of culinary possibilities and experiment with ingredients they may not have considered before.


## Files:

### `project.py`:
The `project.py` file contains the main function for the RecipeRadar application.
other than the main function the file contains the core classes and functions used in the RecipeRadar application. This includes the `Recipe` class, which represents a single recipe and converting raw data into a readable recipe attributes, and the `Ingredient` class, which represents an ingredient. Additionally, it includes functions for retrieving recipe instructions, getting user input, fetching recipe data from the Spoonacular API, and formatting the recipe data for display.

### `test_project.py`:
The `test_project.py` file contains unit tests for the functions and classes defined in the `project.py` file. These tests ensure that the code behaves as expected and help maintain the reliability of the application.

### `requirements.txt`:
This file lists all the Python dependencies required to run the RecipeRadar application. It can be used to install these dependencies using the `pip install -r requirements.txt` command.

## Design Choices:

### Use of Spoonacular API:
I chose to use the Spoonacular API because it provides a comprehensive and large database of recipes and allows me to search for recipes based on ingredients. This makes it easy for users to find recipes using the ingredients they have available.

### Object-Oriented Design:
I designed the application using object-oriented principles to improve code organization and maintainability. The `Recipe` and `Ingredient` classes contains the recipe and ingredient data, making it easier to work with and manipulate this data throughout the application.

### Output Display:
I chose to display recipes in a tabulated format using the `tabulate` library. This choice was made to enhance readability and user-friendliness. By presenting the recipe information in a structured table format, I made the recipe information more digestible and accessible, making it easier for users to navigate and understand the information presented, especially for users who may be unfamiliar with complex API responses or raw text output.

Additionally, the use of tabulate allows for customization of the table appearance, such as choosing different table styles or adding headers, further improving the overall user experience.

Overall, the decision to display recipes in tabulated format aligns with the goal of RecipeRadar to provide a user-friendly interface for discovering and exploring recipes based on available ingredients.


## Conclusion:

RecipeRadar is a versatile and user-friendly application for finding recipes based on available ingredients. With its intuitive interface and comprehensive database of recipes, it helps users discover new and exciting dishes to try at home.
