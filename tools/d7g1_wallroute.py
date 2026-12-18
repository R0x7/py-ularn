"""Plan a route that stays inside wall cells as much as possible (for wtw walking in the volcano).

    python tools/d7g1_wallroute.py GAME X Y [FLOORCOST] [--avoid X,Y ...]

Dijkstra over the get_state map: a wall cell ('#') costs 1, any other cell (floor, item,
unseen) costs FLOORCOST (default 8); cells with a visible monster and --avoid cells are
blocked. Prints the waypoint list for tools/wallwalk.py (every step) and the number of
floor steps. Uses only what get_state shows. Walls never hold sleeping princes or trap doors.
"""
import heapq, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ugame


def plan(grid, start, goal, fc=8, blocked=()):
    H, W = len(grid), len(grid[0])
    dist, prev = {start: 0}, {}
    pq = [(0, start)]
    while pq:
        d, c = heapq.heappop(pq)
        if c == goal:
            break
        if d > dist[c]:
            continue
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                n = (c[0] + dx, c[1] + dy)
                if n == c or not (0 < n[0] < W - 1 and 0 < n[1] < H - 1) or n in blocked:
                    continue
                nd = d + (1 if grid[n[1]][n[0]] == '#' else fc)
                if nd < dist.get(n, 1e9):
                    dist[n], prev[n] = nd, c
                    heapq.heappush(pq, (nd, n))
    if goal not in dist:
        return None
    path, c = [], goal
    while c != start:
        path.append(c); c = prev[c]
    return path[::-1]


if __name__ == '__main__':
    if sys.argv[1] == '--selftest':
        g = ["#####", "#...#", "#####"]
        p = plan(g, (1, 1), (3, 1))
        assert p == [(2, 1), (3, 1)], p
        print('ok'); sys.exit(0)
    G, X, Y = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rest = sys.argv[4:]
    fc = int(rest[0]) if rest and rest[0].isdigit() else 8
    avoid = {tuple(map(int, a.split(','))) for a in rest if ',' in a}
    t = ugame.request(G, 'get_state', {})['text']
    s = json.loads(t[t.find('{'):])
    grid = s['map']
    mons = {(m['x'], m['y']) for m in s['monsters']}
    start = (s['position']['x'], s['position']['y'])
    p = plan(grid, start, (X, Y), fc, (mons | avoid) - {(X, Y)})
    if not p:
        print('no route'); sys.exit(2)
    fl = [c for c in p if grid[c[1]][c[0]] != '#']
    print(' '.join('%d,%d' % c for c in p))
    print('steps', len(p), 'floor', len(fl), fl, file=sys.stderr)
