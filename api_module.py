import requests

def get_product_ingredients(barcode):

    url = f"https://world.openfoodfacts.org/api/v2/product/{barcode}.json"

    response = requests.get(url)

    if response.status_code == 200:

        data = response.json()

        product = data.get("product",{})

        return product.get("ingredients_text","No ingredients found")

    return "API unavailable"