#! /usr/local/cs/bin/python3
#
# Copyright 2019 Jim Zenn <zenn@ucla.edu>
#
# Distributed under terms of the MIT license.

import random
import sys
import argparse

version_msg = """
shuf (Simplified version based on GNU coreutils 8.30)
Copyright (C) 2018 Jim Zenn
Distributed under terms of the MIT Licence.
There is NO WARRANTY, to the extent permitted by law.
Written by Jim Zenn.
"""


class Shuf:
    def __init__(self, lines: list[str], repeat: bool, count: int):
        random.shuffle(lines)
        self.lines = lines
        self.repeat = repeat
        self.count = count
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self) -> str:
        if self.count == 0 or self.index == len(self.lines):
            raise StopIteration
        if self.repeat:
            result = random.choice(self.lines)
        else:
            result = self.lines[self.index]
            self.index += 1
        if self.count > 0:
            self.count -= 1
        return result


def main():
    """
    The main function of the script.
    It parses the command-line arguments, reads the input lines,
    shuffles them, and writes the output to stdout.
    """

    # Parse command-line options
    parser = argparse.ArgumentParser(description="Write a random permutation of the input lines to standard output.",
                                     epilog="With no FILE, or when FILE is -, read standard input.")
    parser.add_argument("-i", "--input-range", type=str,
                        help="treat each number LO through HI as an input line")
    parser.add_argument("-n", "--head-count", type=int, default=-1,
                        help="output at most COUNT lines")
    parser.add_argument("-r", "--repeat", action="store_true",
                        help="output lines can be repeated")
    parser.add_argument("file", nargs="?", default="-",
                        help="input file")
    parser.add_argument('--version', action='version', version=version_msg)
    args = parser.parse_args()

    # make sure the syntax of the options are correct
    if args.input_range is not None:
        # with a input range, we do not need an input file
        if args.file != "-":
            parser.error("extra operand '%s'" % args.file)
            return
        # get the start and end of the range
        try:
            start_str, end_str = (args.input_range).split("-")
        except ValueError:
            parser.error("invalid input range: %s" % args.input_range)
            return
        start, end = int(start_str), int(end_str)
        # the end value should be after start value
        if end < start:
            parser.error("invalid input range: %s" % args.input_range)
            return
        # create the range list
        lines = [str(x) for x in range(start, end + 1)]
    # if neither input range nor an input file is specified, use stdin
    elif args.file == '-':
        lines = sys.stdin.readlines()
    # if one input file is specified
    else:
        filename = args.file
        with open(filename, 'r') as file_s:
            lines = file_s.read().splitlines()

    # write to stdout line by line
    shuf = Shuf(lines, args.repeat, args.head_count)
    for line in shuf:
        sys.stdout.write(line + '\n')


if __name__ == "__main__":
    main()
