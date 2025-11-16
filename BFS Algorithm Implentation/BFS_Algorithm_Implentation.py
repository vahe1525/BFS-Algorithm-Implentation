from collections import deque

def BFS_Alg(graph, start):
    visited = set()
    queue = deque([start])
    visited.add(start)

    while queue:
        # Removing the element in which we are
        node = queue.popleft()          
        print(f"GOING TO → {node}")

        #loop for all the neighbors of the node
        for neighbor in graph[node]:    
            if neighbor not in visited:
                print(f"  {node} → {neighbor}")  
                visited.add(neighbor)
                queue.append(neighbor)

# GRAPH DEFINITION
# graph = {
#     'A': ['B', 'C'],
#     'B': ['D', 'E'],
#     'C': [],
#     'D': [],
#     'E': []
# }

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A'],
    'D': ['B'],
    'E': ['B']
}


BFS_Alg(graph, 'A')
print("\n")
BFS_Alg(graph, 'B')
