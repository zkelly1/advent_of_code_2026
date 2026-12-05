import os
from collections import deque

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        # Initialize a list to hold the string representations of our 
        # instructions
        self.instructions: list[str] | None = None
        
        with open(path_to_input, "r") as f:
            # Read in the instructions, splitting the [] from them
            self.instructions = [ instruction[1:-1] for instruction in f.read().strip().split(" ") ]

        assert self.instructions is not None, f"Input variable not set"
        assert len(self.instructions) != 0, "Input has length 0"
        
        return 

    # Solve the problem 
    def solve(self) -> int:
        # Initialize a queue for BFS
        queue: deque = deque([0])
        
        # We want to see alll the results we can reach from 3 levels 
        # of searching (3 levels of different inputs)
        for step in range(3):
            level_size: int = len(queue)

            # Get the items at this current level
            for _ in range(level_size):
                current_value: int = deque.popleft()

                # Build the next level
                for instruction in self.instructions:

                    if(instruction.startswith("*")):
                        pass 

                    elif(instruction.startswith("/")):
                        pass 

                    elif("->" in instruction):
                        pass 

                    elif(instruction == "oct"):
                        pass 

                    elif(instruction == "bksp"):
                        pass 

        
        # Everything in the queue at this time is the 
        # result of applying 3 operations, we just want 
        # the sum of the distinct numbers, so use a set
        return sum(set(queue))

    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
