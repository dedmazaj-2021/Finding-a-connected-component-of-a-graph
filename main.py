import sys
sys.setrecursionlimit(2000)

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))

    graph = [[] for _ in range(n + 1)]

    for _ in range(m):
        u = int(next(it))
        v = int(next(it))
        graph[u].append(v)
        if u != v:
            graph[v].append(u)

    visited = [False] * (n + 1)
    component = []

    def dfs(v):
        visited[v] = True
        component.append(v)
        for to in graph[v]:
            if not visited[to]:
                dfs(to)

    dfs(1)
    component.sort()
    print(len(component))
    print(' '.join(map(str, component)))

if __name__ == "__main__":
    main()
