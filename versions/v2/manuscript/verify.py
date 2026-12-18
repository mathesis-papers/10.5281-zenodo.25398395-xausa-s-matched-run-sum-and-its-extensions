from itertools import groupby
from collections import defaultdict
from math import comb
from pathlib import Path


def closed_sum(index):
    quotient, remainder = divmod(7 * 8**index - (7 + 3 * index) * 2**index, 18)
    if remainder:
        raise ArithmeticError(f"Noninteger formula at n={index}")
    return quotient


def matched(integer):
    lengths = [sum(1 for _ in run) for _, run in groupby(format(integer, "b"))]
    return len(lengths) % 2 == 0 and lengths[::2] == lengths[1::2]


def digit_runs(integer, base):
    digits = []
    while integer:
        integer, digit = divmod(integer, base)
        digits.append(digit)
    return [(digit, sum(1 for _ in run))
            for digit, run in groupby(reversed(digits))]


def multiply(left, right, limit):
    product = defaultdict(int)
    for (length, pairs), value in left.items():
        for (tail_length, tail_pairs), tail_value in right.items():
            if length + tail_length <= limit:
                product[length + tail_length, pairs + tail_pairs] += value * tail_value
    return product


def coefficients(base, p, q, limit):
    block = {}
    value = {}
    for k in range(1, limit + 1):
        length = 2 * k + p + q
        if length <= limit:
            block[length, 1] = 1
            value[length, 1] = base**length - base**(k + q)
    count = defaultdict(int, {(0, 0): 1})
    power = {(0, 0): 1}
    for _ in range(limit // 2):
        power = multiply(power, block, limit)
        for key, entry in power.items():
            count[key] += entry
    shifted_count = {key: entry * base**key[0] for key, entry in count.items()}
    sums = multiply(multiply(value, count, limit), shifted_count, limit)
    return count, sums


def check_general():
    for base, limit in [(2, 14), (3, 9), (4, 7)]:
        for p, q in [(0, 0), (0, 1), (1, 0), (0, 2), (2, 1)]:
            actual_count = defaultdict(int, {(0, 0): 1})
            actual_sum = defaultdict(int)
            for integer in range(1, base**limit):
                runs = digit_runs(integer, base)
                if len(runs) % 2:
                    continue
                if all(digit == base - 1 and zero == 0 and
                       ones - p == zeros - q and ones > p
                       for (digit, ones), (zero, zeros) in zip(runs[::2], runs[1::2])):
                    key = sum(length for _, length in runs), len(runs) // 2
                    actual_count[key] += 1
                    actual_sum[key] += integer
            count, sums = coefficients(base, p, q, limit)
            for length in range(limit + 1):
                for pairs in range(limit // 2 + 1):
                    key = length, pairs
                    assert actual_count[key] == count[key]
                    assert actual_sum[key] == sums[key]
                    weight, remainder = divmod(length - (p + q) * pairs, 2)
                    expected = (comb(weight - 1, pairs - 1)
                                if pairs and not remainder and weight >= pairs
                                else int(key == (0, 0)))
                    assert count[key] == expected
    print('General count and sum series match digit enumeration in bases 2, 3, 4 through lengths 14, 9, 7, respectively, for five offset pairs.')
    for n in range(1, 23):
        assert closed_sum(n) == 8 * closed_sum(n - 1) + (n + 1) * 2**(n - 1)
    for p, q, numerator in [(0, 1, {3: 4, 5: -4}), (1, 0, {3: 6, 5: -14, 7: 8})]:
        limit = 32
        _, sums = coefficients(2, p, q, limit)
        rows = [sum(sums[length, pairs] for pairs in range(limit // 2 + 1))
                for length in range(limit + 1)]
        denominator = {(0, 0): 1}
        for factor in [{(0, 0): 1, (2, 0): -2},
                       {(0, 0): 1, (2, 0): -1, (3, 0): -1},
                       {(0, 0): 1, (2, 0): -4, (3, 0): -8}]:
            denominator = multiply(denominator, factor, limit)
        result = multiply({(length, 0): value for length, value in enumerate(rows)}, denominator, limit)
        assert all(result[length, 0] == numerator.get(length, 0) for length in range(limit + 1))
    print('Unequal-run rational row-sum series agree through length 32; the first-order recurrence agrees through n=22.')


def verify():
    for index in range(1, 11):
        lower = 1 << (2 * index - 1)
        count, total = 0, 0
        for integer in range(lower, 2 * lower, 2):
            if matched(integer):
                count += 1
                total += integer
        if (count, total) != (2 ** (index - 1), closed_sum(index)):
            raise ArithmeticError(f"Mismatch in binary enumeration at n={index}")
    print("Direct enumeration of positive even 2n-bit integers: counts and sums match for 1 <= n <= 10.")

    data = Path(__file__).with_name("oeis-terms.txt").read_text(encoding="utf-8")
    rows = [tuple(map(int, line.split())) for line in data.splitlines() if line and not line.startswith("#")]
    if [index for index, _ in rows] != list(range(1, 23)):
        raise ValueError("Expected consecutive OEIS indices 1 through 22")
    terms = dict(rows)
    for index, term in rows:
        if term != closed_sum(index):
            raise ArithmeticError(f"Closed-form mismatch against OEIS at n={index}")
        if index >= 4 and term != 12 * terms[index - 1] - 36 * terms[index - 2] + 32 * terms[index - 3]:
            raise ArithmeticError(f"Recurrence mismatch against OEIS at n={index}")
    print("OEIS A386705: closed form matches n=1..22; recurrence matches n=4..22.")


if __name__ == "__main__":
    verify()
    check_general()
