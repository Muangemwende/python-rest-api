import requests


def fetch_product_from_api(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    response = requests.get(url)

    if response.status_code == 200:
        return response.json()

    return {
        "error": "Product not found"
    }