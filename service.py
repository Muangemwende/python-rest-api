from inventory import (
    inventory,
    get_all_items,
    get_item,
    add_item,
    update_item,
    delete_item
)

from external_api import fetch_product_from_api


def get_inventory():
    return get_all_items()