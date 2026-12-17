MENU = """
1. Register farmer
2. Register buyer
3. Add listing (farmer)
4. View listings
5. Place order (buyer)
6. View my orders (buyer)
7. View orders on my listings (farmer)
8. Update listing price (farmer)
9. Delete listing (farmer)
0. Exit
"""


def ask_number(text):
    try:
        return float(input(text))
    except ValueError:
        raise ValueError("Please enter a number.")


def format_number(value):
    if value == int(value):
        return str(int(value))
    return str(value)


def view_listings(m):
    available = [li for li in m.listings if li.quantity > 0]
    if not available:
        print("No listings available.")
        return

    print("Available listings:")
    for li in m.listings:
        if li.quantity <= 0:
            continue
        farmer = m.find(m.farmers, li.farmer_id)
        print(
            f"[{li.id}] {li.crop} - {format_number(li.quantity)}kg at "
            f"KES {format_number(li.price)}/kg | "
            f"{farmer.name}, {farmer.location}"
        )


def show_orders(m, orders):
    if not orders:
        print("No orders yet.")
    for o in orders:
        listing = m.find(m.listings, o.listing_id)
        buyer = m.find(m.buyers, o.buyer_id)
        print(
            f"[{o.id}] {buyer.name} ordered {o.quantity}kg of "
            f"{listing.crop} - KES {o.total}"
        )


def run(m):
    while True:
        print(MENU)
        choice = input("Choose: ")
        try:
            if choice == "1":
                m.add_farmer(
                    input("Name: "), input("Email: "), input("Location: ")
                )
                print("Farmer saved.")
            elif choice == "2":
                m.add_buyer(
                    input("Name: "), input("Email: "), input("Business type: ")
                )
                print("Buyer saved.")
            elif choice == "3":
                m.add_listing(
                    int(ask_number("Your farmer ID: ")),
                    input("Crop: "),
                    ask_number("Quantity (kg): "),
                    ask_number("Price per kg: "),
                )
                print("Listing saved.")
            elif choice == "4":
                view_listings(m)
            elif choice == "5":
                order = m.place_order(
                    int(ask_number("Your buyer ID: ")),
                    int(ask_number("Listing ID: ")),
                    ask_number("Quantity (kg): "),
                )
                print(f"Order placed. Total: KES {order.total}")
            elif choice == "6":
                show_orders(
                    m, m.orders_for_buyer(int(ask_number("Your buyer ID: ")))
                )
            elif choice == "7":
                show_orders(
                    m, m.orders_for_farmer(int(ask_number("Your farmer ID: ")))
                )
            elif choice == "8":
                m.update_price(
                    int(ask_number("Your farmer ID: ")),
                    int(ask_number("Listing ID: ")),
                    ask_number("New price: "),
                )
                print("Price updated.")
            elif choice == "9":
                m.delete_listing(
                    int(ask_number("Your farmer ID: ")),
                    int(ask_number("Listing ID: ")),
                )
                print("Listing deleted.")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option.")
        except ValueError as error:
            print("Error:", error)
