#!/usr/bin/env python3
"""Verify the composite carry-graph criterion against the full graph for M <= limit."""

import argparse
from math import gcd, prod


def has_cantor_fraction(denominator):
    """Test reduced fractions strictly between 0 and 1 by ternary long division."""
    seen = bytearray(denominator)
    for numerator in range(1, denominator):
        if seen[numerator] or gcd(numerator, denominator) != 1:
            continue
        remainder = numerator
        avoids_one = True
        while not seen[remainder]:
            seen[remainder] = 1
            digit, remainder = divmod(3 * remainder, denominator)
            if digit == 1:
                avoids_one = False
        # Multiplication by 3 permutes these remainders because 3 does not
        # divide the denominator. The walk therefore examined a whole cycle.
        if avoids_one:
            return True
    return False


def largest_cantor_divisors(bound):
    largest = [1] * (bound + 1)
    for denominator in range(2, bound + 1):
        if denominator % 3 and has_cantor_fraction(denominator):
            for multiple in range(denominator, bound + 1, denominator):
                largest[multiple] = denominator
    return largest


def prime_divisors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            factors.append(divisor)
            while n % divisor == 0:
                n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def excludes_both_signs(modulus):
    """Return whether no power of 3 mod modulus equals 2 or -2."""
    residue = 1
    while True:
        if residue == 2 or residue == modulus - 2:
            return False
        residue = 3 * residue % modulus
        if residue == 1:
            return True


def has_reachable_branching_component(multiplier):
    # Construct every reachable edge of the original graph directly from
    # 3*c' = c + M*a - b, without using the divisors or any modular filter.
    graph = {}
    reverse = {0: []}
    pending = [0]
    while pending:
        carry = pending.pop()
        targets = []
        for input_digit in (0, 1):
            for output_digit in (0, 1):
                target, residue = divmod(carry + multiplier * input_digit - output_digit, 3)
                if residue:
                    continue
                targets.append(target)
                if target not in reverse:
                    reverse[target] = []
                    pending.append(target)
                reverse[target].append(carry)
        graph[carry] = targets

    # Kosaraju's algorithm, with an explicit stack for either traversal.
    seen = set()
    order = []
    stack = [(0, False)]
    while stack:
        state, finished = stack.pop()
        if finished:
            order.append(state)
        elif state not in seen:
            seen.add(state)
            stack.append((state, True))
            stack.extend((target, False) for target in graph[state])

    assigned = set()
    for root in reversed(order):
        if root in assigned:
            continue
        component = {root}
        assigned.add(root)
        stack = [root]
        while stack:
            state = stack.pop()
            for source in reverse[state]:
                if source not in assigned:
                    assigned.add(source)
                    component.add(source)
                    stack.append(source)
        if any(sum(target in component for target in graph[state]) >= 2 for state in component):
            return True
    return False


def verify(limit):
    largest = largest_cantor_divisors(limit + 1)
    tested = certified = composite_only = 0
    first_example = None
    for multiplier in range(4, limit + 1, 3):
        tested += 1
        q = multiplier + 1
        d = largest[q]
        primes = [p for p in prime_divisors(q) if p > max(3, d)]
        modulus = prod(primes)
        if modulus == 1 or not excludes_both_signs(modulus):
            continue
        certified += 1
        if not has_reachable_branching_component(multiplier):
            raise AssertionError(f"No reachable branching component for M={multiplier}, g={modulus}")
        if not any(excludes_both_signs(p) for p in primes):
            composite_only += 1
            if first_example is None:
                first_example = (multiplier, q, d, modulus, primes)
    print(f"Tested {tested} integers with 1 < M <= {limit} and M = 1 mod 3.")
    print(f"Certified by the modulus g: {certified}.")
    print(f"Certified by g but by none of its individual primes: {composite_only}.")
    if first_example is not None:
        multiplier, q, d, modulus, primes = first_example
        print(f"First such example: M={multiplier}, q={q}, d={d}, g={modulus}, primes={primes}.")
    print(f"Full carry graph: a reachable branching component in all {certified} certified cases.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=2000, help="largest multiplier to test (default: 2000)")
    args = parser.parse_args()
    if args.limit < 1:
        parser.error("--limit must be a positive integer")
    verify(args.limit)
