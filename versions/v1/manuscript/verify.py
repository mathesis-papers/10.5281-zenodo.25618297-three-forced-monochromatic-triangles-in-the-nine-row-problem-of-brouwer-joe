"""Exact finite checks for monochromatic equilateral triangles. Python 3."""
from collections import Counter
from itertools import combinations, permutations


def triangles(n):
    points = [(i, j) for i in range(n) for j in range(n - i)]

    def length(p, q):
        x, y = p[0] - q[0], p[1] - q[1]
        return (2*x + y)**2 + 3*y*y

    d = [[length(p, q) for q in points] for p in points]
    edges = [(a, b, c) for a, b, c in combinations(range(len(points)), 3)
             if d[a][b] == d[a][c] == d[b][c]]
    return points, edges


def check(n, strings, alphabet, holes, expected):
    rows = strings.split()
    points, edges = triangles(n)
    assert [len(r) for r in rows] == list(range(n, 0, -1))
    s = ''.join(rows)
    assert set(s) == set(alphabet)
    assert [points[i] for i, c in enumerate(s) if c == 'x'] == holes
    mono = [(a, b, c) for a, b, c in edges if s[a] == s[b] == s[c] != 'x']
    assert mono == expected
    print('T%d: %d triples, holes %s, monochromatic %s' % (n, len(edges), holes, mono))


def census(budget, deletions):
    solutions = []
    points, edges = triangles(9)
    assert len(points) == 45 and len(edges) == 330
    pairs = [[] for p in points]
    for a, b, c in edges:
        pairs[a].append((b, c))
        pairs[b].append((a, c))
        pairs[c].append((a, b))

    # For each free v and ordinary color c, cost[v][c] counts incident
    # triangles whose two other vertices already have color c.
    paint = [-1] * 45
    cost = [[0, 0, 0] for p in points]
    calls = 0

    def visit(free, used, remaining, holes):
        nonlocal calls
        calls += 1
        if not free:
            assert remaining == holes == 0 and used == 3
            solutions.append(tuple(paint))
            return

        def score(v):
            a, b, c = cost[v]
            return (a > 0) + (b > 0) + (c > 0)

        v = max(free, key=score)
        rest = [w for w in free if w != v]
        for c in range(min(3, used + 1)):
            delta = cost[v][c]
            if delta > remaining:
                continue
            paint[v] = c
            changed = []
            for a, b in pairs[v]:
                if paint[a] == c and paint[b] == -1:
                    changed.append(b)
                if paint[b] == c and paint[a] == -1:
                    changed.append(a)
            for w in changed:
                cost[w][c] += 1
            visit(rest, max(used, c+1), remaining-delta, holes)
            for w in changed:
                cost[w][c] -= 1
            paint[v] = -1
        if holes:
            paint[v] = 3
            visit(rest, used, remaining, holes-1)
            paint[v] = -1

    order = sorted(range(45), key=lambda v: -len(pairs[v]))
    visit(order, 0, budget, deletions)
    print('Budget', budget, 'deletions', deletions, 'nodes', calls,
          'solutions up to color names', len(solutions))
    return solutions


def analyze():
    p, edges = triangles(9)
    group = []
    for a, b, _ in permutations(range(3)):
        image = []
        for i, j in p:
            t = (i, j, 8-i-j)
            image.append(p.index((t[a], t[b])))
        group.append(image)

    def normalize(s):
        names = {}
        return tuple(3 if c == 3 else names.setdefault(c, len(names)) for c in s)

    def orbit(s):
        return min(normalize(s[i] for i in g) for g in group)

    marked = {tuple(sorted(g[i] for i in (3, 13, 19))) for g in group}
    assert len(marked) == 6 and marked <= set(edges)
    assert [p[i] for i in (3, 13, 19)] == [(0, 3), (1, 4), (2, 2)]
    print('Marked triangles', sorted(marked))
    full = census(3, 0)
    partial = census(0, 2)
    assert not census(1, 1)
    for solutions, count in [(full, 15), (partial, 66)]:
        assert len(set(map(normalize, solutions))) == len(solutions) == 6*count
        assert Counter(Counter(map(orbit, solutions)).values()) == {6: count}
        print('Classes up to geometry and colors', count)
    for s in full:
        mono = {(a,b,c) for a,b,c in edges if s[a] == s[b] == s[c]}
        assert len(mono) == 3 and len(mono & marked) == 1
        assert len(set().union(*mono)) == 9
    pairs = set()
    for s in partial:
        assert not any(s[a] == s[b] == s[c] != 3 for a,b,c in edges)
        pairs.add(tuple(i for i in range(45) if s[i] == 3))
    reps = {min(tuple(sorted((p[g[i]], p[g[j]]))) for g in group) for i,j in pairs}
    assert len(pairs) == 51 and len(reps) == 9
    print('Successful pairs', len(pairs))
    for pair in sorted(reps):
        print(pair)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run Python without -O')
    check(9, '211101120 12210002 2010110 200120 22212 0021 101 11 0',
          '012', [], [(3, 6, 27), (4, 14, 20), (5, 12, 21)])
    check(9, '221101001 022x0120 0010120 2001x2 22221 1102 012 01 1',
          '012x', [(1, 3), (3, 4)], [])
    check(11, '01310313200 0130212202 020112030 32000203 3211033 322221 33113 0131 102 12 1',
          '0123', [], [])
    analyze()
