"""Exact examples and finite checks for theorem.tex. Python 3.9+, standard library."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from random import Random


def partitions(lengths):
    """Enumerate every legal display by taking a nonempty subset of next residues.

    Canonicalize the column order so that different displays of the same
    alignment are counted once. No use of the greedy legality criterion here.
    """
    @lru_cache(None)
    def visit(pos):
        available = [i for i, j in enumerate(pos) if j < lengths[i]]
        if not available:
            return {()}
        ans = set()
        for n in range(1, len(available) + 1):
            for subset in combinations(available, n):
                col = tuple((i, pos[i]) for i in subset)
                rest = visit(tuple(j + (i in subset) for i, j in enumerate(pos)))
                ans.update(tuple(sorted((col,) + tail)) for tail in rest)
        return ans
    return sorted(visit((0,) * len(lengths)))


def pairs(alignment):
    return frozenset(e for col in alignment for e in combinations(col, 2))


def problem(lengths):
    all_m = partitions(lengths)
    legal = set(all_m)
    edges = {m: pairs(m) for m in all_m}
    start = next(m for m in all_m if not edges[m])
    universe = set().union(*edges.values())
    moves = {}
    for m in all_m:
        moves[m] = []
        for a, b in combinations(m, 2):
            union = tuple(sorted(a + b))
            merged = tuple(sorted((set(m) - {a,b}) | {union}))
            if merged in legal:
                moves[m].append((merged, union, edges[merged] - edges[m]))
    return all_m, start, edges, universe, moves


def marginals(law, universe):
    p = {e: sum((w for r,w in law if e in r), F()) for e in universe}
    # Gap probability of residue u against the sequence of v.
    def gap(u,v):
        return 1 - sum(w for (x,y),w in p.items()
                       if (x == u and y[0] == v[0]) or (y == u and x[0] == v[0]))
    q = {(a,b): gap(a,b) + gap(b,a) for a,b in universe}
    assert min(q.values()) > 0
    return p,q


def solve(start, moves, p, q, g):
    m, labels, path = start, [], [start]
    while moves[m]:
        candidates = []
        for nxt, union, new in moves[m]:
            a, b = sum(p[e] for e in new), sum(q[e] for e in new)
            candidates.append((a/b, union, nxt, b))
        r, union, nxt, b = max(candidates)  # lexicographic tie rule, independent of g
        if r <= g:
            break
        labels.append((r,union,b))
        m = nxt
        path.append(m)
    return labels, path


def forests():
    rng = Random(2007)
    n_laws = n_cuts = n_extra = n_checks = n_certificate = 0
    for lengths in [(1,1,1,1), (2,2), (2,1,1), (2,2,1), (2,2,1,1)]:
        all_m, start, edges, universe, moves = problem(lengths)
        # All legal references mixed with a small mass on singletons,
        # and 12 full-support laws for each shape. Include symmetric ties.
        laws = [[(edges[m],F(9,10)), (edges[start],F(1,10))] for m in all_m]
        for k in range(12):
            weights = [1 if k == 0 else rng.randrange(1,100) for _ in all_m]
            laws.append([(edges[m], F(w,sum(weights))) for m,w in zip(all_m,weights)])
        for law in laws:
            n_laws += 1
            p,q = marginals(law,universe)
            labels, path = solve(start,moves,p,q,0)
            rs = [r for r,u,b in labels]
            assert rs == sorted(rs,reverse=True)
            nodes = set(start) | {u for r,u,b in labels}
            cuts = [m for m in all_m if set(m) <= nodes]
            n_cuts += len(cuts)
            n_extra += len(set(cuts)-set(path))
            # Every cut is feasible, including cuts found without the legality filter.
            covers = {frozenset()}
            for root in path[-1]:
                def prune(u):
                    ans = {frozenset([u])}
                    if len(u) > 1:
                        kids = [v for v in nodes if set(v) < set(u)
                                and not any(set(v) < set(w) < set(u) for w in nodes)]
                        assert len(kids) == 2
                        ans |= {x|y for x,y in product(*(prune(v) for v in kids))}
                    return ans
                covers = {a|b for a,b in product(covers,prune(root))}
            assert covers == {frozenset(m) for m in cuts}
            values = {m:(sum(p[e] for e in edges[m]), sum(q[e] for e in edges[m]))
                      for m in all_m}
            levels = sorted(set(rs + [F(),F(1,2),max(rs,default=F()) + 1]))
            for g in levels + [(x+y)/2 for x,y in zip(levels,levels[1:])]:
                n_checks += 1
                sub, stopped = solve(start,moves,p,q,g)
                i = sum(r>g for r in rs)
                assert sub == labels[:i] and stopped == path[:i+1]
                m = stopped[-1]
                score = {a:x-g*y for a,(x,y) in values.items()}
                assert score[m] == max(score[a] for a in cuts)
                assert score[m] == sum(max(0,(r-g)*b) for r,u,b in labels)
                assert all(score[a] <= score[m] for a in all_m if edges[m] <= edges[a])
                positive = frozenset(e for e in universe if p[e]>g*q[e])
                if positive in edges.values():
                    n_certificate += 1
                    assert edges[m] == positive and score[m] == max(score.values())
    assert n_extra > 0 and n_certificate > 0
    print(f'{n_laws} posterior laws, {n_cuts} cuts including {n_extra} outside the greedy paths')
    print(f'{n_checks} threshold checks, {n_certificate} with a feasible positive pair set')


def examples():
    # Legal alignments of two strings correspond to increasing match sets.
    for n in (2,3,4,5):
        all_m, start, edges, universe, moves = problem((n,n))
        diag = frozenset(((0,i),(1,i)) for i in range(n))
        cross = frozenset([((0,0),(1,n-1))])
        p,q = marginals([(diag,F(2,5)),(cross,F(1,2)),(frozenset(),F(1,10))],universe)
        _, path = solve(start,moves,p,q,0)
        assert edges[path[-1]] == cross
        def opt(g):
            scores = {s:sum(p[e]-g*q[e] for e in s) for s in edges.values()}
            val = max(scores.values())
            return [s for s in scores if scores[s] == val], val
        assert opt(0) == ([diag], F(2*n,5))
        assert F(1,2)/opt(0)[1] == F(5,4*n)
        if n == 2:
            assert opt(F(1,2)) == ([cross], F(2,5))
    print('Greedy ratio and non-nesting examples verified')


def sensitivity():
    a,b,c,d = (1,1),(2,2),(1,2),(3,3)
    refs = [{a,b,d},{a,d},{b,d},{c,d},{d}]
    def weights(probs):
        return tuple({e:sum(F(w,100*len(s)**k) for s,w in zip(refs,probs) if e in s)
                      for e in (a,b,c,d)} for k in (0,1))
    p1,w1 = weights([30,0,0,42,28])
    p2,w2 = weights([2,28,28,42,0])
    assert p1 == p2
    assert w1[a]+w1[b] < w1[c] == w2[c] < w2[a]+w2[b]
    for a in range(1,9):
        for b in range(a,13):
            left = {(a+i,i) for i in range(1,b+1)}
            right = {(i,b+i) for i in range(1,a+1)}
            assert all(x>u and y<v for (x,y),(u,v) in product(left,right))
            prob = F(a,a+b)
            assert prob*len(left) == (1-prob)*len(right)
            assert (1-prob)-prob == F(b-a,a+b)
    print('Equal marginals with opposite sensitivity optima and sharp loss examples verified')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O to enable assertions.')
    forests()
    examples()
    sensitivity()
