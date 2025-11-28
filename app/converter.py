def convert_speed(value: float, unit_from: str, unit_to: str) -> float:
    factors = {
        "m/s": 1,
        'km/h': 1000 / 3600,
        'mph': 0.44704,
        'knots': 0.514444,
        'ft/s': 0.3048
    }

    if unit_from not in factors or unit_to not in factors:
        return "Error: Unsupported unit specified."

    # Convert from the initial unit to the base unit (m/s)
    base_value = value * factors[unit_from]

    # Convert from the base unit (m/s) to the target unit
    converted_value = base_value / factors[unit_to]

    return round(converted_value, 2)
