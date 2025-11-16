# by Kami Bigdely
#
# REFACTORED:
# 1. Split the 'sandwich_weight' temporary variable into two distinct
#    variables: 'ny_burger_weight' and 'seoul_kimchi_burger_weight'.
# 2. Used 'Introduce Explaining Variable' to break down the complex
#    calculations into 'base_weight' and 'toppings_weight' for clarity.

# --- Ingredients ---
patty = 70 # [gr]
pickle = 20 # [gr]
tomatoes = 25 # [gr]
lettuce = 15 # [gr]
buns = 95 # [gr]
kimchi = 30 # [gr]
mayo = 5 # [gr]
golden_fried_onion = 20 # [gr]

# --- Shared Base Ingredients ---
# Both burgers share 2 patties and 2 buns
base_weight = (2 * patty) + (2 * buns)

# --- First Burger (NY Burger) ---
ny_burger_toppings_weight = (4 * pickle) + (3 * tomatoes) + (2 * lettuce)
# 1. First "split" variable
ny_burger_weight = base_weight + ny_burger_toppings_weight
print("NY Burger Weight", ny_burger_weight)

# --- Second Burger (Seoul Kimchi Burger) ---
# (Based on the original formula, this burger also includes pickles and tomatoes)
seoul_kimchi_toppings_weight = (4 * pickle) + (3 * tomatoes) + \
                               kimchi + mayo + golden_fried_onion
# 2. Second "split" variable
seoul_kimchi_burger_weight = base_weight + seoul_kimchi_toppings_weight
print("Seoul Kimchi Burger Weight", seoul_kimchi_burger_weight)