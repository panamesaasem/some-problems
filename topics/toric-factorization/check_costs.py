"""Enumerate first-coordinate lists of all planar subdivision chains through depth 7."""


def main():
    states = {(1, 0)}
    previous, current = 1, 2  # F_2 and F_3
    for depth in range(8):
        greatest = max(map(sum, states))
        assert greatest == current - 1
        print(f"depth {depth}: maximum {greatest}")
        states = {
            values[:i] + (values[i - 1] + values[i],) + values[i:]
            for values in states
            for i in range(1, len(values))
        }
        previous, current = current, previous + current


if __name__ == "__main__":
    main()
