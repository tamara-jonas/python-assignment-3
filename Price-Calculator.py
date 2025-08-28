def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price - (price * discount_percent / 100)
    else:
        return price

price = float(input("Enter the original price: \n"))
discount = float(input("Enter the discount percentage: \n"))
final_price = calculate_discount(price, discount)

print("The final price is: \n", final_price)