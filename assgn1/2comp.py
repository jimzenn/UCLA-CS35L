import argparse
from bitstring import Bits, CreationError

def main():
    """
    Calculates the proportion of multiplication overflows for a given number of bits.
    """
    parser = argparse.ArgumentParser(description="Calculate multiplication overflow proportion.")
    parser.add_argument("nbits", type=int, help="The number of bits.")
    args = parser.parse_args()

    nbits = args.nbits
    total = 0
    count = 0

    for a in range(-2**(nbits - 1), 2**(nbits - 1)):
        for b in range(-2**(nbits - 1), 2**(nbits - 1)):
            total += 1
            try:
                Bits(int=a * b, length=nbits)
            except CreationError:
                count += 1

    print(f"Total operations: {total}")
    print(f"Overflows: {count}")
    print(f"Overflow proportion: {count / total}")

if __name__ == "__main__":
    main()
