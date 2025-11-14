import heapq

def dijkstra(n, adj, src, nodes):
    dist = [float('inf')] * n
    dist[src] = 0
    pq = [(0, src)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for w, v in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    print("\nShortest distances from source node", nodes[src])
    for i in range(n):
        print(f"  {nodes[i]} : {dist[i]}")

def main():
    print("Dijkstra's Algorithm for Shortest Path\n")

    n = int(input("Enter number of nodes: "))
    nodes = input(f"Enter {n} node names separated by space (e.g., A B C D): ").split()
    name_to_index = {nodes[i]: i for i in range(n)}

    m = int(input("Enter number of edges: "))
    print("Enter edges as: node1 node2 weight (e.g., A B 3)")
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u, v, w = input().split()
        u, v, w = name_to_index[u], name_to_index[v], int(w)
        adj[u].append((w, v))
        adj[v].append((w, u))

    src = input("Enter source node: ")
    src = name_to_index[src]

    dijkstra(n, adj, src, nodes)

if __name__ == "__main__":
    main()