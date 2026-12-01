import os
from collections import Counter
import heapq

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
        # First, let's get the ids by frequency then turn it into a 
        # dict
        freq_counter: dict = dict(Counter(self.ids))

        # We want the frequency sorted in reverse order. Therefore, 
        # we use the heapq library. The default behavior is a min-heap, 
        # which is what we want to sort lowest first. We have to provide 
        # the sorting key first, which in this case is the frequency
        # 
        # Alternatively, I could have just taken the full list of most common from 
        # the counter then taken the last 3 elements, but that's no fun. 
        h: list[tuple[int, int]] = [(freq, id_) for id_, freq in freq_counter.items()]
        heapq.heapify(h)

        # Get the top 3 LEAST frequent items
        top_three: list[int] = [  heapq.heappop(h)[1] for _ in range(3) ]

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
