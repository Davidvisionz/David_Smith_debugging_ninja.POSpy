# Define products dictionary
#this stores all available products with their price and current stock quanttity
products = {
    "Pear": {"price": 100, "stock": 10},
    "DragonFruit": {"price": 50, "stock": 20},
    "Pineapple": {"price": 150, "stock": 15},
    "Milk": {"price": 200, "stock": 8},
    "Bread": {"price": 120, "stock": 12},
    "Eggs": {"price": 180, "stock": 18},
    "Pork": {"price": 350, "stock": 5},
    "Rice": {"price": 80, "stock": 25},
    "Noodles": {"price": 120, "stock": 10},
    "Paper_towels": {"price": 100, "stock": 20}
}

# Initialize shopping cart, will store items for the user during the session
cart = {}

def display_menu():
    print("Best Buy Retail Store POS System")
    print("1. Add item to cart")
    print("2. Remove item from cart")
    print("3. View cart")
    print("4. Checkout")
    print("5. Exit")
#function to add items to the cart
def add_item() -> None:
    print("Available products:")
#Loop through products and display price and stock
    for product in products:
        print(f"{product}: JMD {products[product]['price']} (Stock: {products[product]['stock']})")
#get user input for product 
    item = input("Enter product name: ")
    if item in products:
#check if item is in stock
        if products[item]["stock"] > 0:
            quantity = int(input("Enter quantity: "))
            if quantity <= products[item]["stock"]:
                if item in cart:
                    cart[item]["quantity"] += quantity
                else:
                    cart[item] = {"price": products[item]["price"], "quantity": quantity}
                products[item]["stock"] -= quantity
                print(f"Added {quantity} {item}(s) to cart")
#Low stock alert if remaining stock is below 5
                if products[item]["stock"] < 5:
                    print(f"Low stock alert: {item} has only {products[item]['stock']} left")
            else:
                print(f"Insufficient stock. Available stock: {products[item]['stock']}")
        else:
            print("Product out of stock")
    else:
        print("Product not found")
#Function to remove items from and if item exist in cart ensuring user does not remove more than they have
    item = input("Enter product name: ")
    if item in cart:
        quantity = int(input("Enter quantity to remove: "))
        if quantity <= cart[item]["quantity"]:
            products[item]["stock"] += quantity
            cart[item]["quantity"] -= quantity
            if cart[item]["quantity"] == 0:
                del cart[item]
            print(f"Removed {quantity} {item}(s) from cart")
        else:
            print("Quantity exceeds cart contents")
    else:
        print("Product not in cart")
# function to view cart contents and loop through cart displaying items and price

def view_cart():
    print("Shopping Cart:")
    for item in cart:
        print(f"{item}: {cart[item]['quantity']} x JMD {cart[item]['price']} = JMD {cart[item]['quantity'] * cart[item]['price']}")
# function to handel checkout process, calculat subtotal tax and total discount
def checkout():
    subtotal = sum(cart[item]["price"] * cart[item]["quantity"] for item in cart)
    tax = subtotal * 0.1
    total = subtotal + tax
    if total > 5000:
        discount = total * 0.05
        total -= discount
        print(f"5% discount applied: JMD {discount}")
# Display bill breakdown, get payment from user and print items and discount applied
    print(f"Subtotal: JMD {subtotal}")
    print(f"Tax (10%): JMD {tax}")
    print(f"Total: JMD {total}")
    payment = float(input("Enter payment amount: "))
    if payment >= total:
        change = payment - total
        print(f"Change: JMD {change}")
        print("Receipt:")
        print("Best Buy Retail Store")
        print("---------------------")
        for item in cart:
            print(f"{item}: {cart[item]['quantity']} x JMD {cart[item]['price']} = JMD {cart[item]['quantity'] * cart[item]['price']}")
        print(f"Subtotal: JMD {subtotal}")
        print(f"Tax (10%): JMD {tax}")
        if total < subtotal + tax:
            print(f"Discount: JMD {subtotal + tax - total}")
        print(f"Total: JMD {total}")
        print(f"Payment: JMD {payment}")
        print(f"Change: JMD {change}")
        print("Thank You for shopping with us!")
        cart.clear()
    else:
        print("Insufficient payment")
# once cart is cleared main program will loop and execute base on users choice

# function to ensure program runs without crashing from an invalid input 
def main():
    while True:
        display_menu()
        try:
            choice = input("Enter choice: ")
        except UnicodeDecodeError:
            print("Invalid input. Please try again.")
            continue
        if choice == "1":
            add_item()
        elif choice == "2":
            remove_item()
        elif choice == "3":
            view_cart()
        elif choice == "4":
            checkout()
        elif choice == "5":
            break
        else:
            print("Invalid choice")

        def main():
            while True:
                display_menu()
                try:
                    choice = input("Enter choice: ")
                except UnicodeDecodeError:
                    print("Invalid input. Please try again.")
                    continue
                if choice == "1":
                    add_item()
                elif choice == "2":
                    remove_item()
                elif choice == "3":
                    view_cart()
                elif choice == "4":
                    checkout()
                elif choice == "5":
                    break
                else:
                    print("Invalid choice")

        if __name__ == "__main__":
            main()
