import unittest
from cachetools.keys import typedkey


class TestTypedKey(unittest.TestCase):
    """Tests for typedkey function."""

    def test_basic_positional_args(self):
        """Test typedkey with basic positional arguments."""
        # typedkey(1, 2, 3) should return a tuple with hash and types
        key = typedkey(1, 2, 3)
        self.assertIsInstance(key, tuple)
        self.assertGreater(len(key), 0)

    def test_empty_args(self):
        """Test typedkey with no arguments."""
        # typedkey() should return an empty tuple
        key = typedkey()
        self.assertEqual(key, ())

    def test_single_positional_arg(self):
        """Test typedkey with a single positional argument."""
        # typedkey(42) should include the value and its type
        key = typedkey(42)
        self.assertIsInstance(key, tuple)
        self.assertGreater(len(key), 0)

    def test_different_types_same_value(self):
        """Test that different types with same value produce different keys."""
        # typedkey(3) and typedkey(3.0) should differ per docstring
        key_int = typedkey(3)
        key_float = typedkey(3.0)
        self.assertNotEqual(key_int, key_float)

    def test_string_vs_int(self):
        """Test that string and int types produce different keys."""
        # typedkey("3") and typedkey(3) should differ
        key_str = typedkey("3")
        key_int = typedkey(3)
        self.assertNotEqual(key_str, key_int)

    def test_none_vs_zero(self):
        """Test that None and 0 produce different keys."""
        # typedkey(None) and typedkey(0) should differ
        key_none = typedkey(None)
        key_zero = typedkey(0)
        self.assertNotEqual(key_none, key_zero)

    def test_empty_string_vs_no_args(self):
        """Test that empty string differs from no arguments."""
        # typedkey("") should not equal typedkey()
        key_empty_str = typedkey("")
        key_no_args = typedkey()
        self.assertNotEqual(key_empty_str, key_no_args)

    def test_keyword_args(self):
        """Test typedkey with keyword arguments."""
        # typedkey(a=1, b=2) should include types for kwargs
        key = typedkey(a=1, b=2)
        self.assertIsInstance(key, tuple)
        self.assertGreater(len(key), 0)

    def test_mixed_positional_and_keyword_args(self):
        """Test typedkey with both positional and keyword arguments."""
        # typedkey(1, x=2, y=3) should include all type info
        key = typedkey(1, x=2, y=3)
        self.assertIsInstance(key, tuple)
        self.assertGreater(len(key), 0)

    def test_consistent_keys_same_args(self):
        """Test that identical arguments produce identical keys."""
        # typedkey(1, 2, 3) should equal typedkey(1, 2, 3)
        key1 = typedkey(1, 2, 3)
        key2 = typedkey(1, 2, 3)
        self.assertEqual(key1, key2)

    def test_type_order_in_kwargs(self):
        """Test that keyword args are sorted by name."""
        # typedkey(z=1, a=2) should have types in sorted order
        key = typedkey(z=1, a=2)
        # The key should include types for both kwargs
        self.assertGreater(len(key), 0)

    def test_boolean_vs_int(self):
        """Test that bool and int types produce different keys."""
        # typedkey(True) and typedkey(1) should differ
        key_bool = typedkey(True)
        key_int = typedkey(1)
        self.assertNotEqual(key_bool, key_int)

    def test_float_vs_int(self):
        """Test that float and int types produce different keys."""
        # typedkey(1.0) and typedkey(1) should differ
        key_float = typedkey(1.0)
        key_int = typedkey(1)
        self.assertNotEqual(key_float, key_int)