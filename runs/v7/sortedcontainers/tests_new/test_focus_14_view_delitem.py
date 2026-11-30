import pytest
from sortedcontainers import SortedDict

class TestViewDelitem:
    """Tests for _view_delitem through public view methods."""

    def test_del_single_index_first(self):
        """Test deleting first item by positive index."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
        view = sd.keys()
        del view[0]
        assert dict(sd) == {'b': 2, 'c': 3}

    def test_del_single_index_last(self):
        """Test deleting last item by negative index."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
        view = sd.keys()
        del view[-1]
        assert dict(sd) == {'a': 1, 'b': 2}

    def test_del_slice_all_items(self):
        """Test deleting all items with slice [:]."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
        view = sd.keys()
        del view[:]
        assert dict(sd) == {}

    def test_del_slice_middle_range(self):
        """Test deleting a middle range with slice [1:4]."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
        view = sd.keys()
        del view[1:4]
        assert dict(sd) == {'a': 1, 'e': 5}

    def test_del_slice_step(self):
        """Test deleting with slice step [::2]."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5})
        view = sd.keys()
        del view[::2]
        assert dict(sd) == {'b': 2, 'd': 4}

    def test_del_slice_empty_result(self):
        """Test deleting with slice that removes nothing."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
        view = sd.keys()
        del view[10:12]
        assert dict(sd) == {'a': 1, 'b': 2, 'c': 3}

    def test_del_index_error_positive_out_of_range(self):
        """Test IndexError for positive index beyond list length."""
        sd = SortedDict({'a': 1, 'b': 2})
        view = sd.keys()
        with pytest.raises(IndexError):
            del view[5]

    def test_del_index_error_negative_out_of_range(self):
        """Test IndexError for negative index beyond list length."""
        sd = SortedDict({'a': 1, 'b': 2})
        view = sd.keys()
        with pytest.raises(IndexError):
            del view[-5]

    def test_del_single_index_second(self):
        """Test deleting second item by index 1."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
        view = sd.keys()
        del view[1]
        assert dict(sd) == {'a': 1, 'c': 3}

    def test_del_slice_single_item(self):
        """Test deleting single item with slice [1:2]."""
        sd = SortedDict({'a': 1, 'b': 2, 'c': 3})
        view = sd.keys()
        del view[1:2]
        assert dict(sd) == {'a': 1, 'c': 3}
