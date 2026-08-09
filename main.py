customer = input("Customer name: ")
service = input("Service: ")
price = float(input("Price per service: $"))
quantity = int(input("Quantity: "))

subtotal = price * quantity

if subtotal >= 1000:
    discount = subtotal * 0.15
elif subtotal >= 500:
    discount = subtotal * 0.10
else:
    discount = 0

after_discount = subtotal - discount
gst= after_discount * 0.10
total = after_discount + gst

print("\n--- QUOTE SUMMARY ---")
print(f"Customer: {customer}")
print(f"Service: {service}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Discount: ${discount:.2f}")
print(f"GST: ${gst:.2f}")
print(f"TOTAL: ${total:.2f}")