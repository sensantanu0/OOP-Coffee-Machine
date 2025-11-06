from coffee_maker import CoffeeMaker
from menu import Menu
from money_machine import MoneyMachine
money = MoneyMachine()
menu = Menu()
coffee_make = CoffeeMaker()

money.report()
is_on = True
while is_on:
    option = menu.get_items()
    choice = input(f"What would you like to drink {option}")
    if choice=='off':
        is_on = False
    elif choice =='report':
        coffee_make.report()
    else:
        drink = menu.find_drink(choice)
        if coffee_make.is_resource_sufficient(drink) and money.make_payment(drink.cost):
            coffee_make.make_coffee(drink)









