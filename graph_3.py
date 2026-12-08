# Social Media Network

from collections import deque

class SocialNetwork: 

    def __init__(self): 
        self.friends = {}

    def add_person(self, person): 
        self.friends[person] = []

    def add_friendship(self, person1, person2): 
        self.friends[person1].append(person2)
        self.friends[person2].append(person1)

    def find_connections(self, start): 
        visited = set()
        queue = deque()
        queue.append((start, 0))
        visited.add(start)

        while queue: 
            person, level = queue.popleft()
            print(person, "-> Level", level)

            for friend in self.friends[person]: 

                if friend not in visited: 
                    visited.add(friend)
                    queue.append((friend, level + 1))

network = SocialNetwork()
people = ["Aisha", "Riya", "Kabir", "Arjun", "Meera", "Zoya"]

for person in people:
    network.add_person(person)

network.add_friendship("Aisha", "Riya")
network.add_friendship("Aisha", "Kabir")
network.add_friendship("Riya", "Arjun")
network.add_friendship("Kabir", "Meera")
network.add_friendship("Arjun", "Zoya")

network.find_connections("Aisha")