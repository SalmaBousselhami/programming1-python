item_name = "Capushino"
item_price = 7.25
quantity = 5

subtotal = quantity * item_price
tax = subtotal * 0.07
total = subtotal + tax

divider = "-" * 25

print(divider)
print("Receipt")
print(divider)
print(f"Item's name: ,item_name\nQuantity: {quantity}\nTax: {tax:.2f} €\nSubtotal: {subtotal} €\nTotal: {total:.2f} €")
print(divider)
print("Have a nice day! :)")