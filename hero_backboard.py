"""
-----------------------------------------------------------------------
ASSIGNMENT 11A: THE OFFICE HERO DASHBOARD
-----------------------------------------------------------------------
[ ] 1. Header Docstring included.
[ ] 2. Global constants OFFICE_NAME and TAX_RATE defined in ALL_CAPS.
[ ] 3. Function 'process_expenses' returns TWO values (float, string).
[ ] 4. main() function uses try/except for numeric price/qty inputs.
[ ] 5. main() calls function using KEYWORD ARGUMENTS.
[ ] 6. main() correctly unpacks and prints both return values.
-----------------------------------------------------------------------
"""
"""
-----------------------------------------------------------------------
Name:Joshua Kline
DATE: [11/2/2026]
FILE: hero_backboard.py
-----------------------------------------------------------------------
"""
#GLOBAL CONSTANTS
OFFICE_NAME = "Josh's Office"
TAX_RATE = 0.05

def process_expenses(item_name, price, quantity):
    #Subtotal
    subtotal = price * quantity
    #Tax
    tax = subtotal * TAX_RATE
    #Final
    total = subtotal + tax

    summary= (
        f"{OFFICE_NAME} Expense Summary\n"
        f"Item: {item_name}\n"
        f"Price: ${price:.2f}\n"
        f"Quantity: {quantity}\n"
        f"Subtotal: ${subtotal:.2f}\n"
        f"Tax: ${tax:.2f}\n"
        f"Total: ${total:.2f}"
    )
    return total, summary
    
def main():
    item_name = input("Enter office item name:")
    try:
        price = float(input("Enter order price: "))
        quantity = int(input("Enter the quantity: "))
    except ValueError:
        print ("Invalid input defaulting to 1.00 and 1 quantity")
        price = 1.00
        quantity = 1
    #UNPACK
    final, summary = process_expenses(item_name = item_name, price = price, quantity = quantity)
    print (f"\nFinal Receipt: ${final:.2f}")
    print(summary)

main()