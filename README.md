# Package Sorting Solution

## Overview

This solution implements a package sorting function for a robotic automation factory. The function dispatches packages to the correct stack based on their volume, dimensions, and mass.

## Problem Statement

Packages need to be sorted into three stacks:
- **STANDARD**: Standard packages (not bulky and not heavy)
- **SPECIAL**: Packages that are either heavy or bulky (but not both)
- **REJECTED**: Packages that are both heavy and bulky

### Classification Rules

- **Bulky**: A package is bulky if:
  - Volume (Width × Height × Length) ≥ 1,000,000 cm³, OR
  - Any dimension (Width, Height, or Length) ≥ 150 cm

- **Heavy**: A package is heavy if:
  - Mass ≥ 20 kg

## Files

- `package_sorter.py`: Main implementation of the `sort()` function
- `test_package_sorter.py`: Comprehensive test suite
- `demo.py`: Simple demonstration script

## Usage

### Running the Function

```python
from package_sorter import sort

# Example 1: Standard package
result = sort(10, 10, 10, 5)  # Returns "STANDARD"

# Example 2: Bulky package (large dimension)
result = sort(150, 10, 10, 5)  # Returns "SPECIAL"

# Example 3: Heavy package
result = sort(10, 10, 10, 20)  # Returns "SPECIAL"

# Example 4: Rejected package (both bulky and heavy)
result = sort(150, 10, 10, 20)  # Returns "REJECTED"

# Example 5: Bulky by volume
result = sort(100, 100, 100, 5)  # Returns "SPECIAL"
```

### Running Tests

```bash
python test_package_sorter.py
```

Or with verbose output:
```bash
python -m unittest test_package_sorter -v
```

### Running Demo

```bash
python demo.py
```

## Test Coverage

The test suite covers:
- ✅ Standard packages (not bulky, not heavy)
- ✅ Bulky packages (by dimension ≥ 150 cm)
- ✅ Bulky packages (by volume ≥ 1,000,000 cm³)
- ✅ Heavy packages (mass ≥ 20 kg)
- ✅ Rejected packages (both bulky and heavy)
- ✅ Edge cases (exact threshold values)
- ✅ Decimal values

## Examples

| Width | Height | Length | Mass | Volume | Result | Reason |
|-------|--------|--------|------|--------|--------|--------|
| 10 | 10 | 10 | 5 | 1,000 | STANDARD | Normal package |
| 150 | 10 | 10 | 5 | 15,000 | SPECIAL | Bulky (dimension) |
| 10 | 10 | 10 | 20 | 1,000 | SPECIAL | Heavy |
| 150 | 10 | 10 | 20 | 15,000 | REJECTED | Bulky + Heavy |
| 100 | 100 | 100 | 5 | 1,000,000 | SPECIAL | Bulky (volume) |
| 100 | 100 | 100 | 20 | 1,000,000 | REJECTED | Bulky (volume) + Heavy |

## Implementation Details

The function:
1. Calculates the volume (width × height × length)
2. Checks if the package is bulky (volume ≥ 1,000,000 OR any dimension ≥ 150)
3. Checks if the package is heavy (mass ≥ 20 kg)
4. Returns the appropriate stack name based on the combination of these conditions

## Requirements

- Python 3.6+ (for f-strings and type hints support)
- No external dependencies required

## Online IDE

This solution can be easily copied to:
- [Repl.it](https://repl.it) - Create a new Python repl and paste the code
- [CodePen](https://codepen.io) - For JavaScript version
- Any Python online interpreter

## License

This is a technical assessment solution.


