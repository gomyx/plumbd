#!/usr/bin/env python3
"""plumbd: depth of a shaft from the fall time of a pebble."""
import sys


def calc(fall_s, gravity):
    """plumbd takes fall_s, gravity."""
    return round(0.5*gravity*fall_s**2, 1)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: plumbd.py fall_s gravity")
    plumbd_in = [float(x) for x in sys.argv[1:]]
    print(calc(*plumbd_in), "metres deep")
