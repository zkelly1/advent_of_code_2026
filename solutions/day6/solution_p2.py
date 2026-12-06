import os
from collections import deque, defaultdict

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        # Let's initialize a default dict of lists 
        # to store the connectivity mapping between 
        # nodes
        self.connectivity: defaultdict = defaultdict(list)
        
        with open(path_to_input, "r") as f:
            # Iterate through the lines of the file
            for line in f:
                line_stripped: str = line.strip() 

                # Skip empy lines
                if(not line_stripped):
                    continue
                
                # Get the src and dst from form A->B,C,D
                src, dst = line_stripped.split("-")
                dst: list[str] = dst.split(",")

                # The source is connected to the entire list of dst 
                self.connectivity[src].extend(dst)

                # Each dst is connected to the single src
                for node in dst:
                    self.connectivity[node].append(src)

            
        assert self.connectivity is not None, f"Input variable not set"
        assert len(self.connectivity) != 0, "Input has length 0"
        
        return 

    def find_side_length(self, start: str, side_nodes: set[str]) -> int:
        # We will BFS search from one corner node 
        # to the other corner node to get the side length
        queue: deque = deque([start])
        visited: set[str] = set([start])

        steps: int = 0
        while(len(queue) > 0):
            level_size: int = len(queue)

            # Get the nodes we are currently exploring
            for _ in range(level_size):
                curr: str = queue.popleft()
                
                # For each neighbor of this node
                for neighbor in self.connectivity[curr]:
                    # If this neighbor is not amongst the side nodes
                    # we skip it. We only want side nodes 
                    if(neighbor not in side_nodes or neighbor in visited):
                        continue
                    
                    visited.add(neighbor)
                    queue.append(neighbor)
            
            steps += 1 


        # Add one for the one more step to the corner
        return steps + 1

    def find_dist(self, src: str, dst: str) -> int:
        queue: deque = deque([src])
        visited: set[str] = set([src])

        steps: int = 0
        while(len(queue)):
            level_size: int = len(queue)
            for _ in range(level_size):
                curr: str = queue.popleft() 

                if(curr == dst):
                    return steps

                for neighbor in self.connectivity[curr]:
                    if(neighbor in visited):
                        continue 

                    visited.add(neighbor)
                    queue.append(neighbor)
            
            steps += 1 

        return -1


    def find_target(self, x: int, y: int, corner_nodes: set[str], side_nodes: set[str], interior_nodes: set[str]) -> str:
        # First, let's find the target in the y direction with BFS
        start: str = list(corner_nodes)[0]
        queue: deque = deque([start])
        visited: set[str] = set([start])

        y_distance: int = 0
        while(len(queue) > 0):
            if(y_distance == y):
                break
                
            level_size: int = len(queue)
            for _ in range(level_size):
                curr: str = queue.popleft() 

                for neighbor in self.connectivity[curr]:
                    if(neighbor not in side_nodes or neighbor in visited):
                        continue

                    visited.add(neighbor)
                    queue.append(neighbor)

            y_distance += 1 

        # Let's now find (one of) the middle y node that we stopped at 
        middle_y_node: str = list(queue)[0]

        # Now, let's do the same for the x distance 
        queue.clear() 
        visited.clear()

        queue.append(middle_y_node)
        visited.add(middle_y_node)

        x_distance: int = 0
        while(len(queue) > 0):
            if(x_distance == x):
                break 

            level_size: int = len(queue)
            for _ in range(level_size):
                curr: str = queue.popleft()

                for neighbor in self.connectivity[curr]:
                    if(neighbor not in interior_nodes or neighbor in visited):
                        continue 
                    
                    visited.add(neighbor)    
                    queue.append(neighbor)
            
            x_distance += 1

        # However, at this search, it's not guaranteed that we went straight 
        # to the right in the interior. We now need to filter this 
        # to find the X that is equidistant from all of the corners
        center_candidates: list[str] = list(queue)
        for candidate in center_candidates:
            corner_distances: list[int] = [self.find_dist(candidate, corner) for corner in corner_nodes]

            if(all(corner_distance == corner_distances[0] for corner_distance in corner_distances[1:])):
                return candidate

        return ""

    # Solve the problem 
    def solve(self) -> str:
        # First, let's find the corner nodes. We can find these 
        # because they have 2 edges 
        corner_nodes: set[str] = set([node for node, connections in self.connectivity.items() if len(connections) == 2])
        assert len(corner_nodes) == 4, f"Corner nodes should have 4 corners for a grid but has: {len(corner_nodes)}"

        # Let's find the side nodes and the interior nodes with similar logic
        side_nodes: set[str] = set([node for node, connections in self.connectivity.items() if len(connections) == 3])
        interior_nodes: set[str] = set([node for node, connections in self.connectivity.items() if len(connections) == 4])

        # Now we know the node layout. Let's now find the side length of the grid 
        side_length: int = self.find_side_length(list(corner_nodes)[0], side_nodes)

        # Let's start with the coordinates we are given
        coordinates: dict = {'1': (47, 30),
                    '2': (29, 59), 
                    '3': (56, 35)
                }
        

        # Next, let's find the distance from each of the corners for all of these 
        for coordinate in coordinates:
            distance_from_corners: list[int] = [self.find_dist(coordinate, corner) for corner in corner_nodes]

            print(f"Coordinate: {coordinate} | {distance_from_corners}")



        return coordinates['2026']

    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
