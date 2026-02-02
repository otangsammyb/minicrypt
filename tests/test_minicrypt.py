import pytest
import sys
import os

# This adds the folder containing core.py to the search path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Now import from the filename 'core'
from core import MiniCrypt

def test_key_consistency():
    mc = MiniCrypt([23458685094889984744])
    assert mc.derive_private_key() is not None