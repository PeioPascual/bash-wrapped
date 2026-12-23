#!/usr/bin/python3

import os
import sys
from operator import itemgetter

def main (**kwargs):
    file = None
    try:
        path = kwargs.get("p", None) if kwargs.get("p", None) else os.getenv("HISTFILE")
        mode = kwargs.get("m", None).lower() if kwargs.get("m", None) else "s"
        reverse = True if kwargs.get("r", "").lower() == "true" else False
        N = int(kwargs.get("n", -1)) if int(kwargs.get("n", -1)) > 0 else 20
        find = kwargs.get("f", "") if kwargs.get("f", "") else ""

        if mode != "s" and mode != "a":
            raise ValueError(f"Unrecognised mode '{mode}', exiting.")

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

        item_list = sorted([list(tuple) for tuple in dict.items()], key=itemgetter(1), reverse=reverse)
        count = 0
        N_init = N
        N = 0
        for element in item_list[::-1]:
            if count == N_init:
                break
            if find in element[0]:
                count += 1
            N += 1

        max_len = max([len(comm) for comm in [element[0] for element in item_list[-N:]]])
        start = len(item_list[-N:]) if not reverse else len(item_list) - len(item_list[-N:]) + 1
        sum_comm = sum(dict.values())
        print(f"# ranking\tcommand{' ' * (max_len - 7)}\t\t# times run\tpercent")
        for i, element in enumerate(item_list[-N:]):
            if find not in element[0]:
                continue
            element[0] += " " * (max_len - len(element[0]))
            print(f"{start - i if not reverse else start + i}\t\t{element[0]}\t\t{element[1]}\t\t{round(100 * element[1] / sum_comm, 2)}%")

        print(f"\nTotal commands: {sum_comm}")
    except Exception as e:
        print(type(e).__name__, e.args[1:], file=sys.stderr)
        exit(e.args[0])
    finally:
        if file:
            file.close()


if __name__ == "__main__":
    main(**dict(arg.split("=", 1) for arg in sys.argv[1:]))
