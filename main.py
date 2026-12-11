import os
from heapq import heappop, heappush
from collections import deque


def solve(data):
    it = iter(map(int, data.split()))
    n = next(it); m = next(it); q = next(it)
    adj = [[] for _ in range(n)]
    maxw = 0
    for _ in range(m):
        u = next(it); v = next(it); w = next(it)
        adj[u].append((v, w))
        if w > maxw:
            maxw = w
    queries = [(next(it), next(it)) for _ in range(q)]

    # group query indices by source, dedupe identical pairs
    by_src = {}
    ans = [None] * q
    for i, (s, t) in enumerate(queries):
        if s == t:
            ans[i] = 0
        else:
            by_src.setdefault(s, {}).setdefault(t, []).append(i)

    dist = [-1] * n
    small = maxw <= 2 and m > 0

    for s, targets in by_src.items():
        need = len(targets)
        touched = [s]
        dist[s] = 0
        if small:
            # Dial's algorithm, circular buckets modulo 2*maxw+1
            width = 2 * maxw + 1
            buckets = [deque() for _ in range(width)]
            buckets[0].append(s)
            cur = 0
            pending = 1
            while pending and need:
                b = buckets[cur % width]
                if not b:
                    cur += 1
                    continue
                u = b.popleft()
                pending -= 1
                du = dist[u]
                if du != cur:
                    continue
                if u in targets:
                    need -= 1
                    if not need:
                        break
                for v, w in adj[u]:
                    nd = du + w
                    dv = dist[v]
                    if dv < 0:
                        dist[v] = nd
                        touched.append(v)
                        buckets[nd % width].append(v)
                        pending += 1
                    elif nd < dv:
                        dist[v] = nd
                        buckets[nd % width].append(v)
                        pending += 1
        else:
            heap = [(0, s)]
            while heap and need:
                du, u = heappop(heap)
                if du != dist[u]:
                    continue
                if u in targets:
                    need -= 1
                    if not need:
                        break
                for v, w in adj[u]:
                    nd = du + w
                    dv = dist[v]
                    if dv < 0:
                        dist[v] = nd
                        touched.append(v)
                        heappush(heap, (nd, v))
                    elif nd < dv:
                        dist[v] = nd
                        heappush(heap, (nd, v))
        for t, idxs in targets.items():
            d = dist[t]
            for i in idxs:
                ans[i] = d
        for v in touched:
            dist[v] = -1

    return '\n'.join(map(str, ans)) + '\n'


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    out = solve(data)
    os.makedirs('/output', exist_ok=True)
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(out)


if __name__ == '__main__':
    main()
