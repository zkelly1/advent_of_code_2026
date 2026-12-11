import os

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.commands: list[str] = []

        with open(path_to_input, 'r') as f:
            for line in f:
                line_stripped: str = line.strip()

                if(not line_stripped):
                    continue

                # Let's strip the acc = at the start 
                # so we can eval this command in Python
                line_stripped = line_stripped.removeprefix("acc =")

                # We append an else to the end of every 
                # if statement so that these are valid python 
                # one-liner syntax, that way we can just eval them
                if("if" in line_stripped):
                    line_stripped += " else acc"

                self.commands.append(line_stripped)

        assert self.commands is not None, f"Input variable is not set"
        assert len(self.commands) > 0, f"Input has len == 0"

        return

    # Solve the problem 
    def solve(self) -> int:
       acc: int = 2026 # starting value given in the input

       for command in self.commands:
           acc = eval(command)
       
       return acc     
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
