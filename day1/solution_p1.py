import os

class Solution():
    # Define container for inputs 
    # that we will populate on init
    input_: list[str] | None = None

    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        with open(path_to_input, "r") as f:
            self.input_ = [line.strip() for line in f]

        assert self.input_ is not None, f"Input variable not set"
        assert len(self.input_) != 0, "Input has length 0"
        
        return 

    # Solve the problem 
    def solve(self) -> int:
        pass

def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
