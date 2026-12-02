import os
from collections import Counter

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        # Repeating pattern given to us in the prompt
        # and current cursor position in the pattern 
        self.pattern: str = "roygbv"
        self.cursor: int = 0
        self.waypoint_freq: Counter | None = None

        with open(path_to_input, "r") as f:
            self.waypoint_freq = Counter(f.read().strip())

        assert self.waypoint_freq is not None, f"Input variable not set"
        assert len(self.waypoint_freq) != 0, "Input has length 0"
        
        return 

    def seek(self, waypoint: str) -> int:
        # Distance from starting cursor position
        # to the resulting position
        local_distance: int = 0

        # Explore the pattern until we find the target
        while(True):
            # If we have reached the target
            if(self.pattern[self.cursor] == waypoint):

                # If the cursor was already on the target, we want to find 
                # the next occurence, so we skip this case 
                if(local_distance > 0):
                    break

            # Otherwise, increment the cursor and distance 
            local_distance += 1 
            self.cursor = (self.cursor + 1) % len(self.pattern)

        return local_distance

    # Solve the problem 
    def solve(self) -> int:
        # Accumulator to accumulate total distance traveled
        total_distance: int = 0

        # Iterate over the pattern starting with "r" 
        # then in backwards order, that way, we always get 
        # the maximum distance between points
        # e.g. r -> r -> v -> v -> b 
        for waypoint in "r" + (self.pattern[1:])[::-1]:
            for _ in range(self.waypoint_freq[waypoint]):
                # Find the local distance in the pattern 
                # from the current cursor position to the next 
                # waypoint.
                local_distance: int = self.seek(waypoint)
                assert local_distance > 0, f"Local distance was 0, an uncaught error occured"

                total_distance += local_distance

        return total_distance



        
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
