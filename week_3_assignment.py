def calculate_discount(price, discount_percent):
    # Check if discount is 20% or higher
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price  # No discount applied

# Prompt user for inputs
original_price = float(input("Enter the original price: "))
discount_percentage = float(input("Enter the discount percentage: "))

# Calculate final price
final_price = calculate_discount(original_price, discount_percentage)

# Output result
print(f"Final price: #{final_price:.2f}")
# This code calculates the final price after applying a discount if applicable.
# It checks if the discount percentage is 20% or higher and applies the discount accordingly.
# If the discount is less than 20%, it returns the original price.
        
