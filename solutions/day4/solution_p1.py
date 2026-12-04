import os

class Solution():
    # Load in the lines of the file as the input
    def __init__(self, path_to_input: str) -> None:
        self.barcodes: list[str] = []
        self.valid_chars: set[str] = set("roygbv")

        with open(path_to_input, "r") as f:
            # Iterate over the lines in the file
            for line in f:
                # Skip empty lines 
                line_stripped: str = line.strip() 
                if(not line_stripped):
                    continue

                # Otherwise, assert that this line is composed
                # of only our target characters
                assert not any(char not in self.valid_chars and char != "?" for char in line_stripped), f"Line: {line_stripped} has invalid chars"

                self.barcodes.append(line_stripped)

        assert self.barcodes is not None, f"Input variable not set"
        assert len(self.barcodes) != 0, "Input has length 0"
        
        return 

    def compress_barcode(self, barcode: str) -> int:
        
        # First, let's get all the possible variations of this 
        # barcode (e.g. if it has ? in it)
        all_possible_barcode_variations: set[str] = set()

        # Let's try to find the variable indices first 
        variable_indices: list[int] = [i for i, char in enumerate(barcode) if char == "?"]

        # If no ? in the barcode, the only possible variation is itself 
        if(len(variable_indices) == 0):
            all_possible_barcode_variations.add(barcode)

        # Otherwise, we need to get the variations
        else:
            currently_exploring: list[str] = [barcode]

            for idx in variable_indices:
                next_level: list[str] = []
                for s in currently_exploring:
                    modifiable_s: list[str] = list(s)
                    
                    for char in self.valid_chars:
                        modifiable_s[idx] = char
                        next_level.append("".join(modifiable_s))
                
                currently_exploring = next_level

            all_possible_barcode_variations |= set(currently_exploring)

        # After that, let's go through all of the variations 
        # and attempt to compress them, keeping the lowest score
        lowest_score: int | float = float("inf")
        for variation in all_possible_barcode_variations:
            for length in range(len(barcode) + 1):
                
                compression_candidate: str = (variation[:length] * len(barcode))[:len(barcode)]
                
                # If this compression canidate successfully 
                # constructs the barcode, then let's update the score
                # of the new possible minimum amount of instructions
                if(compression_candidate == variation):
                    lowest_score = min(lowest_score, length)
        
        return lowest_score


    # Solve the problem 
    def solve(self) -> int:
        total_instructions: int = 0

        # Iterate through the barcodes and find 
        # the minimum number for each of them 
        for barcode_idx, barcode in enumerate(self.barcodes):
            print(f"Barcode: {barcode_idx + 1} / {len(self.barcodes)}")

            local_instructions: int = self.compress_barcode(barcode)

            total_instructions += local_instructions
            
        return total_instructions

    
    
def main():
    path_to_input: str = os.path.join(os.path.dirname(__file__), "./input.txt")
    solution: Solution = Solution(path_to_input)
    print(solution.solve()) 

if(__name__ == "__main__"):
    main() 
