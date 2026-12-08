import os
from collections import defaultdict
from graphlib import TopologicalSorter,  CycleError

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.seed: str | None = None
        self.start: int | None = None 
        self.length: int | None = None

        with open(path_to_input, 'r') as f:
            self.seed = f.readline().strip().split(":")[-1].strip()
            self.start = int(f.readline().strip().split(":")[-1].strip())
            self.length = int(f.readline().strip().split(":")[-1].strip())

        assert not any(x is None for x in (self.seed, self.start, self.length)), f"Input variables are not set"

        return

    # Solve the problem 
    def solve(self) -> int:
        n: int = 1

        curr: str = self.seed
        target_length: int = self.start + self.length
        while(True):
            # If we've reached the target length, stop
            if(len(curr) >= target_length):
                break

            next_: str = curr + (curr[n - 1: n - 1 + n])[::-1]
            curr = next_

            # Increment the iteration count
            n += 1

        # Return the splice of the string we want
        return curr[self.start - 1: self.start - 1 + self.length] 
    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
