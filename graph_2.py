# College Campus Navigation System 

from collections import deque

class Campus: 

    def __init__(self): 
        self.graph = {}

    def add_building(self, building): 
        if building not in self.graph: 
            self.graph[building] = []

    def add_path(self, building1, building2): 
        self.graph[building1].append(building2)
        self.graph[building2].append(building1)

    def bfs(self, start, destination): 
        visited = set()
        queue = deque([[start]])
        visited.add(start)

        while queue: 
            path = queue.popleft()
            current = path[-1]

            if current == destination: 
                return path

            for neighbour in self.graph[current]: 

                if neighbour not in visited: 
                    visited.add(neighbour)
                    new_path = path + [neighbour]
                    queue.append(new_path)

        return None

college = Campus()

college.add_building("Library")
college.add_building("Cafeteria")
college.add_building("Auditorium")
college.add_building("Lab")
college.add_building("Classroom")

college.add_path("Library", "Cafeteria")
college.add_path("Library", "Lab")
college.add_path("Cafeteria", "Auditorium")
college.add_path("Lab", "Classroom")
college.add_path("Classroom", "Auditorium")

result = college.bfs("Library", "Auditorium")
print("Shortest Route:", result)