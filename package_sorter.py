"""
Package Sorting Function for Robotic Automation Factory

This module implements a function to sort packages into different stacks
based on their volume, dimensions, and mass.
"""


def sort(width, height, length, mass):
    """
    Sorts a package into the appropriate stack based on its dimensions and mass.
    
    Rules:
    - A package is BULKY if:
      * Volume (width × height × length) >= 1,000,000 cm³, OR
      * Any dimension (width, height, or length) >= 150 cm
    - A package is HEAVY if:
      * Mass >= 20 kg
    
    Stack assignment:
    - STANDARD: Not bulky and not heavy
    - SPECIAL: Either heavy or bulky (but not both)
    - REJECTED: Both heavy and bulky
    
    Args:
        width (float): Width of the package in centimeters
        height (float): Height of the package in centimeters
        length (float): Length of the package in centimeters
        mass (float): Mass of the package in kilograms
    
    Returns:
        str: The stack name ("STANDARD", "SPECIAL", or "REJECTED")
    
    Examples:
        >>> sort(10, 10, 10, 5)
        'STANDARD'
        >>> sort(150, 10, 10, 5)
        'SPECIAL'
        >>> sort(10, 10, 10, 20)
        'SPECIAL'
        >>> sort(150, 10, 10, 20)
        'REJECTED'
    """
    # Calculate volume
    volume = width * height * length
    
    # Check if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150
    
    # Check if package is heavy
    is_heavy = mass >= 20
    
    # Determine stack based on rules
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"


if __name__ == "__main__":
    # Example usage
    print("Package Sorting Examples:")
    print(f"Small, light package: {sort(10, 10, 10, 5)}")
    print(f"Large dimension: {sort(150, 10, 10, 5)}")
    print(f"Heavy package: {sort(10, 10, 10, 20)}")
    print(f"Large volume: {sort(100, 100, 100, 5)}")
    print(f"Both bulky and heavy: {sort(150, 10, 10, 20)}")
    print(f"Large volume and heavy: {sort(100, 100, 100, 20)}")


