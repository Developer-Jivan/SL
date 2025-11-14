def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]


def union(parent, rank, x, y):
    xroot = find(parent, x)
    yroot = find(parent, y)
    if rank[xroot] < rank[yroot]:
        parent[xroot] = yroot
    elif rank[xroot] > rank[yroot]:
        parent[yroot] = xroot
    else:
        parent[yroot] = xroot
        rank[xroot] += 1


def kruskal_mst(n, edges, node_names):
    edges.sort(key=lambda x: x[2])
    parent = list(range(n))
    rank = [0] * n
    total_cost = 0
    count = 0

    mst_edges = []

    for u, v, w in edges:
        x = find(parent, u)
        y = find(parent, v)
        if x != y:
            total_cost += w
            mst_edges.append((node_names[u], node_names[v], w))
            union(parent, rank, x, y)
            count += 1
            if count == n - 1:
                break

    if count == n - 1:
        print("\nMinimum Spanning Tree Cost using Kruskal's:", total_cost)
        print("Edges included in MST:")
        for u, v, w in mst_edges:
            print(f"  {u} - {v}  ({w})")
    else:
        print("\nGraph is not connected. No MST exists.")


def main():
    print("Kruskal's Algorithm for Minimum Spanning Tree\n")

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

    kruskal_mst(n, edges, node_names)


if __name__ == "__main__":
    main()