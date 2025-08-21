def calculate_discount(price, discount_percentage):
    if discount_percentage >= 20:
        final_price = price - (price * discount_percentage / 100)
    else:
        #Returns original price
        return price

# GEtting user input
price = float(input("Enter the price: "))    
discount_percentage = float(input("Enter the discount percentage: "))    

final_price = calculate_discount(price, discount_percentage)

if final_price != price:
    print(f"The final price after a discount of {discount_percentage}% is: {final_price}")
else:   
    print("No discount applied, the final price is:", final_price)  

