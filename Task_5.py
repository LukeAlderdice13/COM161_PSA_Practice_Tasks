products = {
    'apple': 50,
    'banana': 30,
    'orange': 70,
}

def read_whole_number(prompt):
    while True:
        text = input(prompt).strip()
        if text.isdecimal():
            return int(text)
        print("Please enter a whole number")

def display_products():
    for key, value in products.items():
        if value > 0:
            print(f'{key}: {value} in stock')
        else:
            print(f'{key}: out of stock')

def find_product():
    while True:
        name = input("What is the name of the product: ").lower().strip()
        if name in products:
            return name
        print("Product not found. Please try again.")

def sell_product(name):
    if products[name] == 0:
        print("That product is out of stock")
        return
    while True:
        quantity = read_whole_number('How many would you like to sell: ')
        if quantity ==0:
            print('Quantity must be greater than 0')
            continue
        if quantity > products[name]:
            print('Insufficient stock is available')
            continue
        break
    products[name] -= quantity

def add_product(): 
    while True:
        name = input("What is the name of the new product: ").lower().strip()
        if name in products:
            print("That product already exists")
            continue
        if len(name) == 0:
            print("Please enter a valid product name")
            continue
        break
    quantity = read_whole_number('What is the quantity of the product: ')
    products[name] = quantity

def add_quantity(name):
    while True:
        quantity = read_whole_number('How much stock would you like to add: ')
        if quantity > 0:
            break
        print('Quantity must be greater than 0')
    products[name] += quantity
    
def main():   
    while True:
        print("\n1. Display stock\n2. Sell\n3. Add Product\n4. Increase Quantity\n5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == '1':
            display_products()
        elif choice == '2':
            sell_product(find_product())
        elif choice == '3':
            add_product()
        elif choice == '4':
            add_quantity(find_product())
        elif choice == '5':
            break
        else:
            print("Invalid choice")

main()
