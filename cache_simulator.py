#!/usr/bin/env python3
"""
CPU Cache Simulator

This script simulates CPU cache behavior by calculating cache set indices and tags
for given memory addresses based on cache parameters.
"""

import sys
import math


def get_cache_parameters():
    """Get cache configuration parameters from user input."""
    try:
        # Cache line size in bytes (determines offset bits)
        line_size = int(input("Enter cache line size (bytes): "))
        if line_size <= 0 or (line_size & (line_size - 1)) != 0:
            print("Error: Cache line size must be a positive power of 2")
            sys.exit(1)

        # Number of cache sets
        num_sets = int(input("Enter number of cache sets: "))
        if num_sets <= 0:
            print("Error: Number of sets must be positive")
            sys.exit(1)

        return line_size, num_sets

    except ValueError:
        print("Error: Please enter valid integers")
        sys.exit(1)


def calculate_cache_bits(line_size, num_sets):
    """Calculate the number of bits for offset, set index, and tag."""
    # Calculate number of offset bits (log2 of line size)
    offset_bits = int(math.log2(line_size))

    # Calculate number of set index bits (log2 of number of sets)
    if num_sets == 1:
        set_index_bits = 0
    else:
        set_index_bits = int(math.log2(num_sets))

    return offset_bits, set_index_bits


def parse_address(address_str):
    """Parse a memory address from string (hex or decimal)."""
    try:
        # Remove any whitespace and '0x' prefix if present
        address_str = address_str.strip()
        if address_str.lower().startswith('0x'):
            return int(address_str, 16)
        else:
            return int(address_str)
    except ValueError:
        return None


def calculate_tag_and_set_index(address, offset_bits, set_index_bits):
    """Calculate the tag and set index for a given memory address."""
    # Create masks
    offset_mask = (1 << offset_bits) - 1
    set_index_mask = ((1 << set_index_bits) - 1) << offset_bits

    # Extract set index
    set_index = (address & set_index_mask) >> offset_bits

    # Extract tag (everything above set index and offset bits)
    tag_shift = offset_bits + set_index_bits
    tag = address >> tag_shift

    return tag, set_index


def main():
    """Main function to run the cache simulator."""
    print("CPU Cache Simulator")
    print("===================")

    # Get cache parameters
    line_size, num_sets = get_cache_parameters()

    # Calculate bit allocations
    offset_bits, set_index_bits = calculate_cache_bits(line_size, num_sets)

    print("\nCache Configuration:")
    print(f"  Line size: {line_size} bytes ({offset_bits} offset bits)")
    print(f"  Number of sets: {num_sets}")
    print(f"  Set index bits: {set_index_bits}")
    print(f"  Tag bits: {32 - set_index_bits - offset_bits} (assuming 32-bit addresses)")

    print("\nEnter memory addresses (hex: 0x1234 or decimal: 1234)")
    print("Press Ctrl+C or Ctrl+D to exit")
    print()

    try:
        while True:
            # Read input from stdin
            line = sys.stdin.readline()
            if not line:  # EOF
                break

            address = parse_address(line)
            if address is None:
                print(f"Error: Invalid address format: {line.strip()}")
                continue

            # Calculate tag and set index
            tag, set_index = calculate_tag_and_set_index(address, offset_bits, set_index_bits)

            # Print results
            print(f"Address: 0x{address:08X} -> Tag: 0x{tag:08X}, Set Index: {set_index}")

    except KeyboardInterrupt:
        print("\nExiting...")
        sys.exit(0)


if __name__ == "__main__":
    main()
