#!/usr/bin/python3

import os
import sys
from operator import itemgetter

FILENAME = f"{os.getenv("HOME")}/.bash_history"

def main (**kwargs):
    file = None
    path = kwargs.get("p", None) if kwargs.get("p", None) else FILENAME
    mode = kwargs.get("m", None).lower() if kwargs.get("m", None) else "s"
    reverse = bool(kwargs.get("r", False)) if kwargs.get("r", False) else False
    N = int(kwargs.get("n", -1)) if int(kwargs.get("n", -1)) > 0 else 20

    try:
        if mode != "s" and mode != "a":
            raise ValueError("Unrecognised mode, exiting.")

        file = open(path, "r", errors="replace")
        lines = file.read().split("\n")
        dict = {}
        for line in lines:
            if not line.isascii():
                continue

            if mode == "s":
                line = line.split(" ")[0]

            if line in dict.keys():
                dict[line] += 1
            else:
                dict[line] = 1

        list = sorted(dict.items(), key=itemgetter(1), reverse=reverse)
        length = len(list[-N:]) if not reverse else len(list) - len(list[-N:])
        sum_comm = sum([element[1] for element in list])
        for i, element in enumerate(list[-N:]):
            print(length - i if not reverse else length + i + 1, element, round(100 * element[1] / sum_comm, 2), "%")

        print(f"\nTotal commands: {sum_comm}")
    except Exception as e:
        print(type(e).__name__, e.args[1:], file=sys.stderr)
        exit(e.args[0])
    finally:
        if file:
            file.close()


if __name__ == "__main__":
    main(**dict(arg.split("=", 1) for arg in sys.argv[1:]))
