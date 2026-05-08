def grocery_calculator(grocery_price, discount, tip):
    if grocery_price <= 0:
        return "Grocery price must be more than 0"
    if discount < 0 or discount > 100:
        return "Discount must be between 0 and 100"
    discount_price = grocery_price * (1 - (discount / 100))
    if tip < 0 or tip > 100:
        return "Tip must be between 0 and 100"
    total_price = discount_price * (1 + (tip / 100))
    return f"Your total bill is {round(total_price, 2)} dollars including discount and tip!"