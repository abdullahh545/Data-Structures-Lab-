def manage_students():
    students = ["Abdullah", "Malak", "Amna"]
    first_student = students[1]   
    last_student = students[-1]   
    return first_student, last_student

print('Exercise 1:', manage_students())



def combine_foods():
    foods = ("Pizza", "Burger", "Pasta", "Salad", "Sushi")
    meal = ""
    for food in foods:
        meal = meal + food
    return meal

print('Exercise 2:', combine_foods())


def slice_foods():
    foods = ("Pizza", "Burger", "Pasta", "Salad", "Sushi")
    last_two_foods = foods[-2:]   
    return last_two_foods

print('Exercise 3:', slice_foods())


def hometown_info():
    home_town = {
        "city": "Manama",
        "state": "Capital",
        "population": "200000"
    }

    home_town_message = "I was born in " + home_town["city"] + " which is the " + home_town["state"] +" with the population of " + home_town["population"]
    return home_town_message

print('Exercise 4:', hometown_info())


def list_home_town_items():
    home_town = {
        "city": "Manama",
        "state": "Capital",
        "population": "200000"
    }

    home_town_items = []

    for key, value in home_town.items():
        home_town_items.append(key + " = " + value)

    return home_town_items

print('Exercise 5:', list_home_town_items())