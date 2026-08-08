# Tower of Hanoi Algorithm Solver

A highly optimized mathematical puzzle solver built in Python that utilizes a recursive backtracking algorithm to resolve the classic Tower of Hanoi problem. The script tracks disk transfers across three peg structures and generates a complete operational timeline of the game's state transitions.

This project was developed to satisfy a core milestone within the **freeCodeCamp Scientific Computing with Python** certification curriculum track.

## 🚀 Features

* **Recursive Puzzle Resolution:** Implements clean mathematical recursion ($2^n - 1$ steps) to solve disk stacks of any arbitrary height.
* **Volatile Memory Peg Tracking:** Manages state changes natively using mutable sub-list arrays representing individual destination rods.
* **State Snapshot History:** Captures positional array arrangements instantly after each valid physical move to populate an execution log.
* **Tuple-Based Text Serialization:** Leverages positional string substitution parameters to cleanly format matrix data structures without template processing overhead.
* **Newline Delimited Outputs:** Joins independent list records dynamically into a single clean string block using newline boundaries for clear terminal reviews.

## 💻 Logic Execution Flow

The utility maps out execution tasks across nested functional components to ensure clean resource boundaries:
1. `hanoi_solver(total_disks)`: Initializes the stack array configurations and acts as the master tracking vehicle.
2. `log_position()`: A localized inner routine that reads active peg lists to record spatial arrangements.
3. `shift_stack(count, src, dest, aux)`: The recursive engine that manages the mathematical sub-problem divisions, popping variables off source nodes and pushing them into target allocations.

## ⚙️ Running the Code Locally

Ensure you have Python 3 configured in your current machine environment. Save the codebase into an entry file named `main.py`, declare a execution call (e.g., `print(hanoi_solver(3))`), and execute it via your command line console:

```bash
python main.py
```
