"""
Simple demonstration of the package sorting function.
"""

from package_sorter import sort


def print_example(name, width, height, length, mass):
    """Print a formatted example."""
    volume = width * height * length
    result = sort(width, height, length, mass)
    print(f"\n{name}:")
    print(f"  Dimensions: {width} × {height} × {length} cm")
    print(f"  Volume: {volume:,} cm³")
    print(f"  Mass: {mass} kg")
    print(f"  Result: {result}")


def main():
    """Run demonstration examples."""
    print("=" * 60)
    print("Package Sorting Demonstration")
    print("=" * 60)
    
    # Standard package
    print_example("Example 1: Standard Package", 10, 10, 10, 5)
    
    # Bulky by dimension
    print_example("Example 2: Bulky (Large Dimension)", 150, 10, 10, 5)
    
    # Heavy
    print_example("Example 3: Heavy Package", 10, 10, 10, 20)
    
    # Bulky by volume
    print_example("Example 4: Bulky (Large Volume)", 100, 100, 100, 5)
    
    # Rejected (bulky + heavy)
    print_example("Example 5: Rejected (Bulky + Heavy)", 150, 10, 10, 20)
    
    # Rejected (volume + heavy)
    print_example("Example 6: Rejected (Volume + Heavy)", 100, 100, 100, 20)
    
    # Edge case: exactly at volume threshold
    print_example("Example 7: Edge Case (Volume Threshold)", 100, 100, 100, 19)
    
    # Edge case: just under thresholds
    print_example("Example 8: Edge Case (Just Under)", 149, 99, 99, 19.9)
    
    print("\n" + "=" * 60)
    print("Demonstration complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()


