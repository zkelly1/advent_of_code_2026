# Advent of Code 2026

**Author:** Zachary Kelly

![A Christmas tree beneath a starry winter sky](media/christmas.svg)

## Overview

This repository contains my solutions to Advent of Code 2026. Although I have worked through problems from previous years here and there, 2026 is my first year participating as the problems are released.

My goal is to complete the solutions using only the **Python 3 standard library**, without third-party packages. This way, the solutions are runnable from any machine. Also, it allows one to get more familiar with the standard library. 

## Repository Structure

Solutions live in `solutions/` and are organized by day, with a separate Python file for each completed part. Each day's solution reads from an `input.txt` file in the same directory.

```text
advent_of_code_2026/
├── media/                  # Media files: images, pictures, and visualizations
│   └── christmas.svg
├── solutions/              # Solutions organized by day
│   └── day1/
│       ├── input.txt        # Local puzzle input; excluded from version control
│       ├── solution_p1.py   # Part 1 solution
│       └── solution_p2.py   # Part 2 solution
└── README.md
```

Additional day folders and solution files will be added as I progress through the problems.

## Running a Solution

Use **Python 3.10 or later** to support the type annotations used in the solutions. No additional packages are required.

1. Save your puzzle input as `input.txt` in the corresponding day's folder.
2. Run the solution from the repository root:

   ```bash
   python3 solutions/day1/solution_p1.py
   ```

The solution prints its result to the terminal. Input files are kept locally and are not included in the repository, abiding by the guidelines of Advent of Code. 
