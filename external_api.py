@app.route("/product/<barcode>")
def get_product(barcode):
    url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"

    response = requests.get(url)

    data = response.json()

    return jsonify(data)