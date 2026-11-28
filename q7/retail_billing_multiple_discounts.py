
print("RETAIL BILLING SYSTEM")

n = int(input("Enter number of products: "))

products = []
subtotal = 0
total_tax = 0

for i in range(n):
    print("\nProduct", i + 1)

    name = input("Enter product name: ")
    category = input("Enter category (electronics/clothing/grocery): ").lower()
    price = float(input("Enter price: Rs. "))
    quantity = int(input("Enter quantity: "))

    if price <= 0 or quantity <= 0:
        print("Invalid price or quantity. Product skipped.")
        continue

    amount = price * quantity

    if category == "electronics":
        tax_rate = 18
    elif category == "clothing":
        tax_rate = 5
    elif category == "grocery":
        tax_rate = 0
    else:
        print("Invalid category. Product skipped.")
        continue

    tax = amount * tax_rate / 100

    products.append([name, category, price, quantity, amount, tax])

    subtotal += amount
    total_tax += tax

# Calculate discount based on subtotal
if subtotal >= 5000:
    discount = subtotal * 0.10
elif subtotal >= 3000:
    discount = subtotal * 0.05
else:
    discount = 0

# Maximum discount limit
if discount > 1000:
    discount = 1000

total_amount = subtotal + total_tax - discount

# Display invoice
print("\n========== ITEMIZED INVOICE ==========")

for item in products:
    name, category, price, quantity, amount, tax = item

    print("\nProduct:", name)
    print("Category:", category)
    print("Price: Rs.", price)
    print("Quantity:", quantity)
    print("Amount: Rs.", round(amount, 2))
    print("Tax: Rs.", round(tax, 2))

print("\nSubtotal: Rs.", round(subtotal, 2))
print("Total Tax: Rs.", round(total_tax, 2))
print("Discount: Rs.", round(discount, 2))
print("--------------------------------------")
print("Final Bill: Rs.", round(total_amount, 2))
print("Thank you for shopping!")
