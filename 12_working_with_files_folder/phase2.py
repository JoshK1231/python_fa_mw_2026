"""
-----------------------------------------------------------------------
Name:Joshua Kline
DATE: [11/17/2026]
FILE: phase_2.py
-----------------------------------------------------------------------
"""

def read_menu():
    menus = {}
    try:
        with open("menu.txt", "r") as file:
            for line in file:
                parts_of_line = line.strip().split(':')
                category = parts_of_line[0].strip()
                detail = parts_of_line[1].strip()
                menus[category] = detail
        return menus
    except FileNotFoundError:
        print("Please make sure menu.txt exists.")
    except IndexError:
        return menus
    except Exception as e:
        print (e)
def split_into_variables(menu_items):
    coffee = menu_items.get("COFFEE")
    prices = menu_items.get("PRICES")
    milks = menu_items.get("MILK")
    flavors = menu_items.get("FLAVORS")
    shots = menu_items.get("SHOTS")
    return coffee, prices, milks, flavors, shots

def print_menu(coffee, prices, milks, flavors, shots):
    print("Coffee\n")
    coffee_items = coffee.split(',')
    for item in coffee_items:
        print(f"\t{item.strip()}")
    print("\nPrices\n")
    price_items = prices.split(',')
    for item in price_items:
        print(f"\t{item.strip()}")
    print ("\nMilk\n")
    milk_items = milks.split(',')
    for item in milk_items:
        print(f"\t{item.strip()}")
    print ("\nFlavors\n")
    flavor_items = flavors.split(',')
    for item in flavor_items:
        print(f"\t{item.strip()}")
    print("\nShots\n")
    shot_items =shots.split(',')
    for item in shot_items:
        print(f"\t{item.strip()}")

def main():
    menu_items = read_menu()
    coffee, prices, milks, flavors, shots = split_into_variables(menu_items)
    print_menu(coffee, prices, milks, flavors, shots)

main()
        