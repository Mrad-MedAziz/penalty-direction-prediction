"""Compatibility entry point. Prefer: python run_pilot.py."""
from run_pilot import add_columns

if __name__ == "__main__":
    import runpy
    runpy.run_module("run_pilot", run_name="__main__")
