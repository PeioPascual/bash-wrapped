#!/usr/bin/python3

import os
import sys
from operator import itemgetter

FILENAME = f"{os.getenv("HOME")}/.bash_history"

def main (**kwargs):
    path = kwargs.get("p", None) if kwargs.get("p", None) else FILENAME
    mode = kwargs.get("m", None).lower() if kwargs.get("m", None) else "s"
    reverse = bool(kwargs.get("r", False)) if kwargs.get("r", None) else False

    file = open(path, "r", errors="replace")
    lines = file.read().split("\n")
    dict = {}
    for line in lines:
        if not line.isascii():
            continue

        if mode == "s":
            line = line.split(" ")[0]
        elif mode != "a":
            print("Unrecognised mode, exiting.")
            file.close()
            exit(1)

        if line in dict.keys():
            dict[line] += 1
        else:
            dict[line] = 1

    list = sorted(dict.items(), key=itemgetter(1), reverse=reverse)
    for item in list:
        print(item)

    file.close()


if __name__ == "__main__":
    main(**dict(arg.split("=", 1) for arg in sys.argv[1:]))
