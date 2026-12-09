
def greet_customer():
    print("hello thanks for coming to the Art Supplies Store!")
    print("Get your good quality matiriels and supplies here.")
 

greet_customer()
 
price_per_item = float(input("write the price per art item in dollars: "))
items_bought = int(input("type the number of art items bought: "))
 
def calculate_total(price, items):
    total = price * items
    return total
 
total_cost = calculate_total(price_per_item, items_bought)
 
rounded_total = round(total_cost, 2)
print("Total Cost:", rounded_total)
 
amount_paid = float(input("type the amount paid by the customer: "))
 
def calculate_change(paid, total):
    change = paid - total
    return change
 

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due,)

def thank_you_message(items):
    if items >= 5:
        return "Great choice! You picked many art supplies for your project."
    else:
        return "Thank you very much for shopping at our art supplies store!"
 
closing_message = thank_you_message(items_bought)
 
print("")
print("===== ART SUPPLIES BILL =====")
print("Price Per Item:", price_per_item)
print("Items Bought:", items_bought)
print("Total Cost:", rounded_total)
print("Amount Paid:", amount_paid)
print("Change Due:", rounded_change)
print(closing_message)
print("=============================")

