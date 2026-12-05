import os

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.instructions: list[str] | None = None
        
        with open(path_to_input, "r") as f:
            self.instructions = [instruction[1:-1] for instruction in f.read().strip().split(" ") ]

        assert self.instructions is not None, f"Input variable not set"
        assert len(self.instructions) != 0, "Input has length 0"
        
        return 


    # Solve the problem 
    def solve(self) -> int:
        print(self.instructions)

        return

    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
