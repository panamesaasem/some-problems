"""Check the fans, smooth centres and Demazure roots in six toric blow-ups."""

from itertools import combinations, permutations


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def determinant(a, b, c):
    return (a[0] * (b[1] * c[2] - b[2] * c[1])
            - a[1] * (b[0] * c[2] - b[2] * c[0])
            + a[2] * (b[0] * c[1] - b[1] * c[0]))


def radical_dimension(roots):
    return sum(tuple(-x for x in m) not in roots for m in roots)


def main():
    rays = [(-1, -1, -1), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cones = {frozenset(c) for c in combinations(range(4), 3)}
    roots = set()
    for negative, positive in permutations(range(4), 2):
        values = [0] * 4
        values[negative], values[positive] = -1, 1
        character = tuple(values[1:])
        assert [dot(character, ray) for ray in rays] == values
        roots.add(character)
    dimensions = [radical_dimension(roots)]
    for left, right in [(0, 1), (2, 3), (0, 4), (1, 4), (2, 5), (3, 5)]:
        edge = {left, right}
        star = {cone for cone in cones if edge <= cone}
        assert len(star) == 2
        ray = tuple(a + b for a, b in zip(rays[left], rays[right]))
        new = len(rays)
        assert ray not in rays
        rays.append(ray)
        cones.difference_update(star)
        for cone in star:
            for removed in edge:
                cones.add((cone - {removed}) | {new})
        assert all(abs(determinant(*(rays[i] for i in cone))) == 1 for cone in cones)
        roots = {m for m in roots if dot(m, ray) >= 0}
        dimensions.append(radical_dimension(roots))
    print("Radical dimensions:", *dimensions)
    assert dimensions == [0, 4, 0, 1, 0, 1, 0]


if __name__ == "__main__":
    main()
