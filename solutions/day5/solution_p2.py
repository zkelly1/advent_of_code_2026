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
        distinct_numbers: set[int] = set([0])
        
        # We want to see alll the results we can reach from 3 levels 
        # of searching (3 levels of different inputs)
        while(len(queue) > 0):
            level_size: int = len(queue)

            # Get the items at this current level
            for _ in range(level_size):
                current_value: int = queue.popleft()

                # Build the next level
                for instruction in self.instructions:
                    neighbor: int | None = None

                    # If the instruction is [*A]
                    if(instruction.startswith("*")):
                        a: str = instruction[1:]
                        neighbor = current_value * int(a) 

                    # If the instruction is [/A]
                    elif(instruction.startswith("/")):
                        a: str = instruction[1:]
                        neighbor = current_value // int(a)

                    # If the instruction is A->B
                    elif("->" in instruction):
                        delimeter_idx: int = instruction.find("-")

                        a: str = instruction[:delimeter_idx]
                        b: str = instruction[delimeter_idx + 2:]

                        neighbor = int(str(current_value).replace(a, b))

                    # If the instruction is oct
                    elif(instruction == "oct"):
                        neighbor = int(oct(current_value)[2:]) 
                    
                    # IF the instruction is bksp
                    elif(instruction == "bksp"):
                        neighbor = 0 if len(str(current_value)) == 1 else int(str(current_value)[:-1]) 
                    
                    # If it is just the value [A]
                    else:
                        if(current_value == 0):
                            neighbor = int(instruction)
                        
                        else:
                            neighbor = int(f"{current_value}{instruction}")
            
                    assert neighbor is not None, f"neighbor has not been set"

                    # If the length of the digits of the neighbor is > 4, we do nothing 
                    if(len(str(neighbor)) > 4):
                        continue
                    
                    # Because we are in an infinite exploration, 
                    # we need to prevent cycles. We do that here. 
                    # If we reach a number, we already know that all possible 
                    # future branches of this number will be expanded above 
                    # so if we hit it again, we hit a cycle and should not 
                    # include it
                    if(neighbor not in distinct_numbers):
                        queue.append(neighbor)
                        distinct_numbers.add(neighbor)

        

        return sum(distinct_numbers)

    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
