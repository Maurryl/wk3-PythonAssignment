def calculate_discount(price, discount_percent):
    """Calculate final price after discount >= 20%."""
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


# Prompt users for inputs
try:
    original_price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Call the function   
    final_price = calculate_discount(original_price, discount_percent)

    # Output result   
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: ${final_price:.2f}")
    else:
        print(f"No discount applied. Original price: ${final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values.")
