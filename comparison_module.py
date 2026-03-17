def compare_products(n1, n2):

    result = {}

    nutrients = ["sugar","fat","protein","sodium"]

    for nutrient in nutrients:

        v1 = n1.get(nutrient,0)
        v2 = n2.get(nutrient,0)

        if v1 < v2:
            result[nutrient] = "Product 1 has lower " + nutrient
        elif v2 < v1:
            result[nutrient] = "Product 2 has lower " + nutrient
        else:
            result[nutrient] = "Both products have equal " + nutrient

    return result