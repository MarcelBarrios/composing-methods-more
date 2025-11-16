# By Kami Bigdely
#
# REFACTORED:
# 1. Used 'Split Temporary Variable': Instead of re-assigning
#    the 'mass' and 'distance' parameters, we "split" them.
#    The original parameters are untouched, and new temporary
#    variables ('distance_km', 'mass_kg') are created to
#    hold the converted values.
# 2. Used 'Extract Function' to move conversion logic into
#    helper functions.
# 3. Used 'Replace Magic Number with Symbolic Constant' for
#    conversion factors.

# Symbolic constants for conversion factors
LY_TO_KM = 9.461e12
SOLAR_MASS_TO_KG = 1.98892e30

class Distance:
    def __init__(self, value, unit):
        self.unit = unit
        self.value = value

class Mass:
    def __init__(self, value, unit):
        self.value = value
        self.unit = unit

def get_distance_in_km(distance_obj):
    """Helper function to get distance in km."""
    if distance_obj.unit == 'km':
        return distance_obj.value
    elif distance_obj.unit == "ly":
        return distance_obj.value * LY_TO_KM
    else:
        print ("Distance unit is Unknown")
        return None

def get_mass_in_kg(mass_obj):
    """Helper function to get mass in kg."""
    if mass_obj.unit == 'kg':
        return mass_obj.value
    elif mass_obj.unit == "solar-mass":
        return mass_obj.value * SOLAR_MASS_TO_KG
    else:
        print ("Mass unit is Unknown")
        return None

def calculate_kinetic_energy(mass, distance, time):
    # 'distance_km' is the new "split" variable.
    # The 'distance' parameter is left unchanged.
    distance_km = get_distance_in_km(distance)
    if distance_km is None:
        return

    speed = distance_km / time # [km per sec]
    
    # 'mass_kg' is the new "split" variable.
    # The 'mass' parameter is left unchanged.
    mass_kg = get_mass_in_kg(mass)
    if mass_kg is None:
        return

    kinetic_energy = 0.5 * mass_kg * speed ** 2
    return kinetic_energy

mass = Mass(2, "solar-mass")
distance = Distance(2, 'ly')
print(calculate_kinetic_energy(mass, distance, 3600e20))