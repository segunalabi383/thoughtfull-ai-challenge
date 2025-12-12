"""
Comprehensive test suite for the package sorting function.
"""

import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Test cases for package sorting logic."""
    
    def test_standard_package(self):
        """Test standard packages (not bulky, not heavy)."""
        # Small package, light weight
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        self.assertEqual(sort(50, 50, 50, 10), "STANDARD")
        self.assertEqual(sort(100, 100, 99, 19), "STANDARD")  # Just under thresholds
    
    def test_bulky_by_dimension(self):
        """Test packages that are bulky due to dimension >= 150 cm."""
        # Width >= 150
        self.assertEqual(sort(150, 10, 10, 5), "SPECIAL")
        self.assertEqual(sort(151, 10, 10, 5), "SPECIAL")
        
        # Height >= 150
        self.assertEqual(sort(10, 150, 10, 5), "SPECIAL")
        self.assertEqual(sort(10, 151, 10, 5), "SPECIAL")
        
        # Length >= 150
        self.assertEqual(sort(10, 10, 150, 5), "SPECIAL")
        self.assertEqual(sort(10, 10, 151, 5), "SPECIAL")
    
    def test_bulky_by_volume(self):
        """Test packages that are bulky due to volume >= 1,000,000 cm³."""
        # Exactly 1,000,000 cm³
        self.assertEqual(sort(100, 100, 100, 5), "SPECIAL")
        
        # Greater than 1,000,000 cm³
        self.assertEqual(sort(100, 100, 101, 5), "SPECIAL")
        self.assertEqual(sort(200, 200, 200, 5), "SPECIAL")
        
        # Just under 1,000,000 cm³ (should not be bulky by volume)
        self.assertEqual(sort(100, 100, 99, 5), "STANDARD")
    
    def test_heavy_package(self):
        """Test packages that are heavy (mass >= 20 kg)."""
        # Exactly 20 kg
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # Greater than 20 kg
        self.assertEqual(sort(10, 10, 10, 21), "SPECIAL")
        self.assertEqual(sort(10, 10, 10, 100), "SPECIAL")
        
        # Just under 20 kg
        self.assertEqual(sort(10, 10, 10, 19.9), "STANDARD")
    
    def test_rejected_package(self):
        """Test packages that are both bulky and heavy (REJECTED)."""
        # Bulky by dimension and heavy
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")
        self.assertEqual(sort(10, 150, 10, 20), "REJECTED")
        self.assertEqual(sort(10, 10, 150, 20), "REJECTED")
        
        # Bulky by volume and heavy
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        self.assertEqual(sort(200, 200, 200, 25), "REJECTED")
        
        # Bulky by both dimension and volume, and heavy
        self.assertEqual(sort(150, 150, 150, 20), "REJECTED")
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions."""
        # Exactly at volume threshold
        self.assertEqual(sort(100, 100, 100, 5), "SPECIAL")
        
        # Exactly at dimension threshold
        self.assertEqual(sort(150, 10, 10, 5), "SPECIAL")
        
        # Exactly at mass threshold
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # All thresholds exactly
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # Very small package
        self.assertEqual(sort(1, 1, 1, 0.1), "STANDARD")
        
        # Very large but not heavy
        self.assertEqual(sort(200, 200, 200, 19), "SPECIAL")
        
        # Very heavy but not bulky
        self.assertEqual(sort(10, 10, 10, 100), "SPECIAL")
    
    def test_decimal_values(self):
        """Test with decimal values."""
        # Decimal dimensions
        self.assertEqual(sort(149.9, 10, 10, 5), "STANDARD")
        self.assertEqual(sort(150.1, 10, 10, 5), "SPECIAL")
        
        # Decimal mass
        self.assertEqual(sort(10, 10, 10, 19.9), "STANDARD")
        self.assertEqual(sort(10, 10, 10, 20.1), "SPECIAL")
        
        # Decimal volume
        self.assertEqual(sort(100, 100, 99.99, 5), "STANDARD")
        self.assertEqual(sort(100, 100, 100.01, 5), "SPECIAL")


if __name__ == "__main__":
    unittest.main(verbosity=2)


