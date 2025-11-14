import heapq

def prims_mst(n, edges, node_names):
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((w, v))
        graph[v].append((w, u))

    visited = [False] * n
    min_heap = [(0, 0)]
    total_cost = 0

    mst_edges = []

    while min_heap:
        cost, u = heapq.heappop(min_heap)
        if visited[u]:
            continue
        visited[u] = True
        total_cost += cost

        for weight, v in graph[u]:
            if not visited[v]:
                heapq.heappush(min_heap, (weight, v))
                mst_edges.append((node_names[u], node_names[v], weight))

    if all(visited):
        print("\nMinimum Spanning Tree Cost using Prim's:", total_cost)
        print("Edges included in MST:")
        for u, v, w in mst_edges:
            print(f"  {u} - {v}  ({w})")
    else:
        print("\nGraph is not connected. No MST exists.")


def main():
    print("Prim's Algorithm for Minimum Spanning Tree\n")

    n = int(input("Enter number of nodes: "))
    node_names = input(f"Enter {n} node names separated by space (e.g., A B C D): ").split()

    name_to_index = {name: i for i, name in enumerate(node_names)}

    m = int(input("Enter number of edges: "))
    edges = []
    print("Enter edges as: node1 node2 weight (e.g., A B 3)")
    for _ in range(m):
        u_name, v_name, w = input().split()
        w = int(w)
        u, v = name_to_index[u_name], name_to_index[v_name]
        edges.append((u, v, w))

    prims_mst(n, edges, node_names)


if __name__ == "__main__":
    main()