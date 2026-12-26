# plumbd

Clock page CLK2612261830A, published 2026-12-26 18:30 UTC.

Stay behind the rail and listen, since the sum is safer than a closer look.

`plumbd` is a tiny tool that reports the depth of a shaft from the fall time of a pebble and then exits.

## Code

The listing for `plumbd.py` in full:

```python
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
```
## Sample calls

Raw command line history for `plumbd`.

```console
$ python3 plumbd.py 0.5 9.76
1.2 metres deep
$ python3 plumbd.py 0.5 9.78
1.2 metres deep
$ python3 plumbd.py 0.5 9.8
1.2 metres deep
$ python3 plumbd.py 0.5 9.81
1.2 metres deep
$ python3 plumbd.py 0.5 9.83
1.2 metres deep
$ python3 plumbd.py 1 9.76
4.9 metres deep
$ python3 plumbd.py 1 9.78
4.9 metres deep
$ python3 plumbd.py 1 9.8
4.9 metres deep
$ python3 plumbd.py 1 9.81
4.9 metres deep
$ python3 plumbd.py 1 9.83
4.9 metres deep
$ python3 plumbd.py 1.5 9.76
11.0 metres deep
$ python3 plumbd.py 1.5 9.78
11.0 metres deep
$ python3 plumbd.py 1.5 9.8
11.0 metres deep
$ python3 plumbd.py 1.5 9.81
11.0 metres deep
$ python3 plumbd.py 1.5 9.83
11.1 metres deep
$ python3 plumbd.py 2 9.76
19.5 metres deep
$ python3 plumbd.py 2 9.78
19.6 metres deep
$ python3 plumbd.py 2 9.8
19.6 metres deep
$ python3 plumbd.py 2 9.81
19.6 metres deep
$ python3 plumbd.py 2 9.83
19.7 metres deep
$ python3 plumbd.py 3 9.76
43.9 metres deep
$ python3 plumbd.py 3 9.78
44.0 metres deep
$ python3 plumbd.py 3 9.8
44.1 metres deep
$ python3 plumbd.py 3 9.81
44.1 metres deep
$ python3 plumbd.py 3 9.83
44.2 metres deep
$ python3 plumbd.py 4 9.76
78.1 metres deep
$ python3 plumbd.py 4 9.78
78.2 metres deep
$ python3 plumbd.py 4 9.8
78.4 metres deep
$ python3 plumbd.py 4 9.81
78.5 metres deep
$ python3 plumbd.py 4 9.83
78.6 metres deep
```

## Table

Common cases, all generated with `plumbd`.

| fall_s | gravity | plumbd says |
|---|---|---|
| 0.5 | 9.76 | 1.2 metres deep |
| 0.5 | 9.78 | 1.2 metres deep |
| 0.5 | 9.8 | 1.2 metres deep |
| 0.5 | 9.81 | 1.2 metres deep |
| 0.5 | 9.83 | 1.2 metres deep |
| 1 | 9.76 | 4.9 metres deep |
| 1 | 9.78 | 4.9 metres deep |
| 1 | 9.8 | 4.9 metres deep |
| 1 | 9.81 | 4.9 metres deep |
| 1 | 9.83 | 4.9 metres deep |
| 1.5 | 9.76 | 11.0 metres deep |
| 1.5 | 9.78 | 11.0 metres deep |
| 1.5 | 9.8 | 11.0 metres deep |
| 1.5 | 9.81 | 11.0 metres deep |
| 1.5 | 9.83 | 11.1 metres deep |
| 2 | 9.76 | 19.5 metres deep |
| 2 | 9.78 | 19.6 metres deep |
| 2 | 9.8 | 19.6 metres deep |
| 2 | 9.81 | 19.6 metres deep |
| 2 | 9.83 | 19.7 metres deep |
| 3 | 9.76 | 43.9 metres deep |
| 3 | 9.78 | 44.0 metres deep |
| 3 | 9.8 | 44.1 metres deep |
| 3 | 9.81 | 44.1 metres deep |
| 3 | 9.83 | 44.2 metres deep |
| 4 | 9.76 | 78.1 metres deep |
| 4 | 9.78 | 78.2 metres deep |
| 4 | 9.8 | 78.4 metres deep |
| 4 | 9.81 | 78.5 metres deep |
| 4 | 9.83 | 78.6 metres deep |

## Notes

Air drag and the time the splash takes to travel back are ignored, so deep wells read a bit too deep.

## Import it

Inside a program, `plumbd.calc` hands back a value without the label:

```python
>>> from plumbd import calc
>>> calc(2.0, 9.76)
19.5
```

## What it does not do

Run offline, run anywhere: `plumbd` keeps no state. Only the count of arguments is checked before conversion, so odd values give odd answers.

## Usage

For example, `plumbd` can be called so:

```sh
python3 plumbd.py 2 9.76
```

You should see this from `plumbd`:

```
19.5 metres deep
```

Supply fall_s, gravity as bare numbers, units left off.

