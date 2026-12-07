import os
from collections import defaultdict
from graphlib import TopologicalSorter

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.dependencies: defaultdict[set[str]] = defaultdict(set)
        self.coordinates: dict[str, tuple[int]] = {}
        self.offsets: dict = {}

        with open(path_to_input, "r") as f:
            for line in f:
                line_stripped: str = line.strip() 

                # Skip empty lines
                if(not line_stripped):
                    continue

                # Let's read in the dependencies 
                # for this line depenending on its structure
                
                # Between structure matches A is between B and C
                if("between") in line_stripped:
                    tokenized: list[str] = line_stripped.split(" ")
                    
                    entry: str = line_stripped[0]
                    local_dependencies: list[str] = line_stripped[len(line_stripped) - 3::2]

                    self.dependencies[entry].add(local_dependencies)

                # At structure matches A is at X,Y
                elif("at" in line_stripped):
                    tokenized: list[str] = line_stripped.split(" ")
                    a: str = tokenized[0]
                    location: tuple[int] = tuple([int(coord) for coord in tokenized[-1].split(",")])

                    self.dependencies[a] = set()

                    # Save this entries coordinates 
                    self.coordinates[a] = location

                # Otherwise matches the A is DX,DY from B structure
                else:
                    tokenized: list[str] = line_stripped.split(" ")
                    a: str = tokenized[0]
                    b: str = tokenized[-1]
                    offset: tuple[int] = tuple([int(coord) for coord in tokenized[-3].split(",")])

                    self.dependencies[a].add(b)

                    self.offsets[(a, b)] = offset

                    pass 

        assert self.dependencies is not None, f"Input variable not set"
        assert len(self.dependencies) != 0, "Input has length 0"
        
        return 



    # Solve the problem 
    def solve(self) -> int:
        # First, let's topologically sort the dependencies, 
        # which will give us an order to resolve the missing dependencies in
        topological_sorter: object = TopologicalSorter(self.dependencies)
        sorted_order: list[str] = list(topological_sorter.static_order())

        # Okay, now we resolve the dependencies
        for entry in sorted_order:
            # If this node had no dependencies, it's already filled
            if(entry in self.coordinates):
                continue 

            # Otherwise, let's get the local dependencies
            local_dependencies: list[str] = self.dependencies[entry]
        

        return 0

        # return self.coordinates["SHOVEL"]

    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
