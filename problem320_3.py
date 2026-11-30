K = 1234567890
MOD = 10**18


def _repunits(p, limit):
    """(p^k - 1)/(p - 1) と p^k の組を、大きい順に返す。"""
    out = []
    r, pk = 1, p
    while r <= limit:
        out.append((r, pk))
        r = r * p + 1
        pk *= p
    out.reverse()
    return out


def _min_n(t, reps):
    """v_p(n!) >= t となる最小の n。

    v_p(n!) = Σ d_k (p^k - 1)/(p - 1)(d_k は n の p 進の桁)を使い、
    t をレピュニットで上の桁から貪欲に分解して n を組み立てる。
    """
    n = 0
    for r, pk in reps:
        if t >= r:
            d = t // r
            t -= d * r
            n += d * pk
            if t == 0:
                break
    return n


def solve(u=1000000):
    # 最小素因数のふるい
    spf = list(range(u + 1))
    i = 2
    while i * i <= u:
        if spf[i] == i:
            for j in range(i * i, u + 1, i):
                if spf[j] == j:
                    spf[j] = i
        i += 1

    limit = K * u
    exp = [0] * (u + 1)  # i! での各素数の指数
    reps_cache = {}
    cur = 0  # N(i) は単調非減少。i を割る素数の分だけ更新すればよい
    total = 0
    for i in range(2, u + 1):
        x = i
        while x > 1:
            p = spf[x]
            c = 0
            while x % p == 0:
                x //= p
                c += 1
            exp[p] += c
            reps = reps_cache.get(p)
            if reps is None:
                reps = reps_cache[p] = _repunits(p, limit)
            n = _min_n(exp[p] * K, reps)
            if n > cur:
                cur = n
        if i >= 10:
            total += cur
    return total % MOD


def test_example():
    b = solve(1000)
    expected = 614538266565663
    assert b == expected


def test_tema():
    b = solve(1000000)
    expected = 278157919195482643
    assert b == expected


if __name__ == "__main__":
    import time

    start = time.perf_counter()
    answer = solve(1000000)
    elapsed_ms = (time.perf_counter() - start) * 1000
    print(f"答え: {answer}")
    print(f"実行時間: {elapsed_ms:.3f} ミリ秒")
