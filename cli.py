import requests

BASE = "http://127.0.0.1:5000"

while True:

    print("\nInventory System")
    print("1. View Items")
    print("2. Add Item")
    print("3. Delete Item")
    print("4. Search Product")
    print("5. Exit")

    choice = input("Choice: ")

    if choice == "1":
        print(requests.get(BASE+"/items").json())

    elif choice == "2":
        item = {
            "id": int(input("ID: ")),
            "name": input("Name: "),
            "barcode": input("Barcode: "),
            "quantity": int(input("Quantity: ")),
            "price": float(input("Price: "))
        }

        requests.post(BASE+"/items", json=item)

    elif choice == "3":
        item_id = input("ID: ")
        requests.delete(BASE+"/items/"+item_id)

    elif choice == "4":
        barcode = input("Barcode: ")
        print(requests.get(BASE+"/product/"+barcode).json())

    elif choice == "5":
        break