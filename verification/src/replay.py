from fractions import Fraction
from itertools import product
from math import gcd

def words(n):
    return [''.join(bits) for bits in product('01', repeat=n)]

def correlation(a,b):
    return sum(2**k for k in range(1,len(a)+1) if a[-k:] == b[:k])

def probability(a,b):
    if a == b:
        raise ValueError('Distinct words required')
    u = correlation(a,a) - correlation(a,b)
    v = correlation(b,b) - correlation(b,a)
    return Fraction(u,u+v)

def automaton(a,b):
    """Solve hitting probabilities using prefix-state transitions."""
    prefixes = sorted({w[:i] for w in (a,b) for i in range(len(a))})
    index = {word:i for i,word in enumerate(prefixes)}
    size = len(prefixes)
    matrix = [[Fraction(0) for _ in range(size+1)] for _ in prefixes]
    for i,state in enumerate(prefixes):
        matrix[i][i] = 2
        for bit in '01':
            extended = state + bit
            if extended == b:
                matrix[i][-1] += 1
            elif extended != a:
                for length in range(len(extended),-1,-1):
                    suffix = extended[len(extended)-length:]
                    if suffix in index:
                        matrix[i][index[suffix]] -= 1
                        break
    for j in range(size):
        pivot = next(i for i in range(j,size) if matrix[i][j])
        matrix[pivot],matrix[j] = matrix[j],matrix[pivot]
        factor = matrix[j][j]
        matrix[j] = [Fraction(value,factor) for value in matrix[j]]
        for i,row in enumerate(matrix):
            if i != j and (factor := row[j]):
                matrix[i] = [v-factor*w for v,w in zip(row,matrix[j])]
    return matrix[index['']][-1]

def verify_automaton():
    n_pairs = 0
    for n in range(3,6):
        for a,b in product(words(n),repeat=2):
            if a != b:
                assert automaton(a,b) == probability(a,b)
                n_pairs += 1
    print(f'{n_pairs} ordered pairs cross-checked with exact absorbing chains')

def period_graph(m,p,q):
    parent = list(range(m+1))
    def find(j):
        while j != parent[j]:
            j = parent[j]
        return j
    for stride in (p,q):
        for i in range(1,m-stride+1):
            a,b = find(i),find(i+stride)
            assert a != b
            parent[a] = b
    return find

def ordinary():
    checks = 0
    for p in range(1,81):
        for q in range(p+1,81):
            g = gcd(p,q)
            m = p+q-g
            find = period_graph(m,p,q)
            assert all(find(i) == find(i-g) for i in range(g+1,m+1))
            assert len({find(i) for i in range(1,m+1)}) == g
            checks += 1
    print(f'{checks} two-period graphs checked at the Fine-Wilf threshold')
    print(' n    mean minimum penalty    scaled coefficient')
    for n in range(3,13):
        N = 2**n
        domain = words(n)
        penalties = 0
        total = Fraction()
        for a in domain:
            candidates = [x+a[:-1] for x in '01' if x+a[:-1] != a]
            best = max(probability(a,b) for b in candidates)
            if n <= 7:
                assert best == max(probability(a,b) for b in domain if a != b)
            total += best
            penalties += min(correlation(a,b)+2*(correlation(b,b)-N) for b in candidates)
        print(f'{n:2}    {penalties/N:20.8f}    {float((total-Fraction(2*N,3))/n):.8f}')
    assert probability('00010','00001') == Fraction(2,3)
    assert probability('00010','10001') == Fraction(5,8)

def flipped():
    for n in range(3,10):
        domain = words(n)
        count = 0
        for a in domain:
            baseline = ('0' if a[0] == '1' else '1')*n
            candidates = {'0'*n,'1'*n,a[1:]+'0',a[1:]+'1',a}
            p = probability(a,baseline)
            for b in domain:
                if b in candidates:
                    continue
                assert probability(a,b) > p
                assert correlation(b,b)-2**n + 2*correlation(a,b) <= 2**n-2
                count += 1
        print(f'n={n}: {count} legal noncandidates, all strictly dominated')
    assert probability('00110','11000') == Fraction(1,2)
    assert probability('00110','11111') == Fraction(17,48)

if __name__ == '__main__':
    verify_automaton()
    ordinary()
