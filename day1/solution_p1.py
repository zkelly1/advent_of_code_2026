import os
from collections import Counter

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.ids: list[int] | None = None

        with open(path_to_input, "r") as f:
            self.ids = [int( stripped ) for line in f if ((stripped := line.strip()))]

        assert self.ids is not None, f"Input variable not set"
        assert len(self.ids) != 0, "Input has length 0"
        
        return 

    # Solve the problem 
    def solve(self) -> int:
        # First, let's get the ids by frequency 
        freq_counter: Counter = Counter(self.ids)

        # Then, we need to get the 3 most common elements 
        # This can equivalently be done by heapsorting / priority queue sorting
        # a dictionary with a maxheap
        top_three: list[int] = [ id_ for (id_, freq) in freq_counter.most_common(3) ]

        # Multiply the top 3 together 
        ans: int = 1
        for x in top_three:
            ans *= x

        return ans

        
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
