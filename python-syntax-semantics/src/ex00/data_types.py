#!/usr/bin/env python3

def data_types():
    samples = [0, "", 0.0, True, [], {}, (), set()]
    names = [type(x).__name__ for x in samples]
    print(f"[{', '.join(names)}]")

if __name__ == "__main__":
    data_types()
