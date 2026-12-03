import os

class Solution():
    TREE: str = "#"
    GROUND: str = "."

    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.map_: list[str] = []
        self.height: int | None = None 
        self.width: int | None = None

        with open(path_to_input, "r") as f:
            for line in f:
                # Strip to remove spaces and new lines 
                line_stripped: str = line.strip()   

                # If it's an empty line, skip it
                if(len(line_stripped) == 0):
                    continue

                # Otherwise append the row 
                self.map_.append(line_stripped)

        assert self.map_ is not None, f"Input variable not set"
        assert len(self.map_) != 0, "Input has length 0"

        row_zero_width: int = len(self.map_[0])
        assert all(len(row) == row_zero_width for row in self.map_), f"Grid is not square"

        # Then, let's get the dimensions of the grid 
        self.height, self.width = len(self.map_), len(self.map_)
        assert self.height is not None, f"Height is not set"
        assert self.width is not None, f"Width is not set"

        return 

    def scan_map(self, window_size: int) -> int:
        # Initialize a variable for the number of squares we've found
        squares: int = 0
        
        # Let's find the number of vertical and horizontal iterations 
        # our window will make through the map
        vertical_iterations: int = self.height - window_size
        horizontal_iterations: int = self.width - window_size

        # Scan through the map
        for v in range(vertical_iterations + 1):
            for h in range(horizontal_iterations + 1): 
                # Get the coords for this iteration
                top_left: list[int] = [v, h]
                top_right: list[int] = [v, h + window_size - 1]
    
                bottom_left: list[int] = [v + window_size - 1, h]
                bottom_right: list[int] = [v + window_size - 1, h + window_size - 1]

                # If we are in a square, then increment the count 
                if(all(self.map_[y][x] == self.TREE for (y, x) in (top_left, top_right, bottom_left, bottom_right))):
                    squares += 1 

        return squares

    # Solve the problem 
    def solve(self) -> int:
        # Let's define our return variable
        total_squares: int = 0

        # Let's now figure out the list of window sizes we will apply to the grid 
        window_sizes: range = range(2, self.height + 1)

        # Sweep the grid per kernel size
        for window_size in window_sizes:
            # Get the number of squares detected with this window 
            # size and update the global count 
            window_squares: int = self.scan_map(window_size)

            total_squares += window_squares

        return total_squares

def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
