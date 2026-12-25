# test_obsidianflow.py
"""
Tests for ObsidianFlow module.
"""

import unittest
from obsidianflow import ObsidianFlow

class TestObsidianFlow(unittest.TestCase):
    """Test cases for ObsidianFlow class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ObsidianFlow()
        self.assertIsInstance(instance, ObsidianFlow)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ObsidianFlow()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
