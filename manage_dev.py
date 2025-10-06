#!/usr/bin/env python
import sys
import os

# Ensure DeskLite package is discoverable
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from desklite.cli import main

if __name__ == "__main__":
    main()
