
customer_name = input("Enter customer name: ")

product1_name = input("Enter Product 1 name: ")
product1_price = float(input("Enter Product 1 price: "))

product2_name = input("Enter Product 2 name: ")
product2_price = float(input("Enter Product 2 price: "))

product3_name = input("Enter Product 3 name: ")
product3_price = float(input("Enter Product 3 price: "))


subtotal = product1_price + product2_price + product3_price


if subtotal >= 5000:
    discount_rate = 0.20
elif subtotal >= 3000:
    discount_rate = 0.10
elif subtotal >= 1000:
    discount_rate = 0.05
else:
    discount_rate = 0.0
discount = subtotal * discount_rate
final_total = subtotal - discount


print(f"\nCustomer Name: {customer_name}")
print(f"Product 1: {product1_name}")
print(f"Price: {product1_price:g}")
print(f"Product 2: {product2_name}")
print(f"Price: {product2_price:g}")
print(f"Product 3: {product3_name}")
print(f"Price: {product3_price:g}")
print(f"Subtotal: {subtotal:g}")
print(f"Discount: {discount:g}")
print(f"Final Total: {final_total:g}")