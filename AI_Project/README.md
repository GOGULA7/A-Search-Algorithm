# A* Search AI Project

## Project Description

This project implements the **A* (A-Star) Search Algorithm** to find the best combination of weights that balances the total weight close to half of the total sum.

The project uses a heuristic function:

h(n) = Σ |a/2 − wi|

Where:

- **a** = total sum of all weights
- **wi** = weight in the current state
- **a/2** = target value

The algorithm searches for a subset of weights whose sum is closest to **a/2**.

---

## Project Structure
