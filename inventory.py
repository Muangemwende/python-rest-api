inventory = []

def get_all_items():
    return inventory

def get_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return item
    return None

def add_item(item):
    inventory.append(item)

def update_item(item_id, data):
    item = get_item(item_id)

    if item:
        item.update(data)
        return item

    return None

def delete_item(item_id):
    global inventory

    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)
            return True

    return False