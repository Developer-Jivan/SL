from collections import deque

class Graph:
	def __init__(self):
		self.graph = {}
		self.vertices = set()
	
	def add_edge(self,u,v):
		if u not in self.graph:
			self.graph[u] = []
		if v not in self.graph:
			self.graph[v] = []
		self.graph[v].append(u)
		self.graph[u].append(v)
		self.vertices.add(u)
		self.vertices.add(v)
		
	def display(self):
		print("Adjacency Matrix of Graph : ")
		vertices = sorted(self.vertices)
		print("\t "," ".join(str(v) for v in vertices))
		print("")
		for u in vertices:
			row = []
			for v in vertices:
				if v in self.graph.get(u, []):
					row.append('1')
				else:
					row.append('0')
			print(f"{u:<9}", " ".join(row))
		
	def bfs(self,s):
		print("\nBFS : ",end="")
		queue = deque([])
		visited = set()
		if s not in visited:
			queue.append(s)
			visited.add(s)
		
		while queue:
			vertex = queue.popleft()
			print(vertex , end = " ")
			for neighbor in self.graph.get(vertex,[]):
				if neighbor not in visited:
					visited.add(neighbor)
					queue.append(neighbor)
	
	def dfs(self,s):
		print("\nDFS : ",end="")
		stack = deque([])
		visited = set()
		if s not in visited:
			stack.append(s)
			visited.add(s)
		
		while stack:
			vertex = stack.pop()
			print(vertex , end = " ")
			for neighbor in self.graph.get(vertex,[]):
				if neighbor not in visited:
					visited.add(neighbor)
					stack.append(neighbor)

def main():
	g = Graph()
	edges = [(1,2),(1,6),(2,3),(2,6),(3,4),(6,5),(5,4)]
	
	for u,v in edges:
		g.add_edge(u,v)
		
	g.display()
	
	choice = int(input("\nGraph Traversal : \n1. BFS Traversal\n2. DFS Traversal\nEnter your choice : "))
	if choice == 1 :
		s = int(input("Enter Starting Vertex : "))
		if s in g.vertices:
			g.bfs(s)
		else:
			print("Invalid Starting Vertex!")
	elif choice == 2 :
		s = int(input("Enter Starting Vertex : "))
		if s in g.vertices:
			g.dfs(s)
		else:
			print("Invalid Starting Vertex!")
	else :
		print("Invalid Input!")
	print("")
		
		
if __name__ == '__main__':
	main()