# Rubik's Cube RL Solver

A high-performance Reinforcement Learning environment for solving a 3x3 Rubik's Cube. This project uses a native C backend for speed and a Python-based interface for training Deep Q-Learning (DQN) or similar RL agents.



## File Descriptions

### 1. `engine.c`
The core simulation engine. It handles the mathematical representation of the cube and the physical rotations of the faces.
* **Color Mapping:** Uses ANSI escape codes for terminal-based color visualization.
* **State Logic:** Manages a `6x9` array representing the 54 stickers.
* **Performance:** Written in C to ensure that thousands of scrambles and moves can be executed per second during training.

### 2. `cube_sim.dll`
The compiled Dynamic Link Library (DLL) of the engine. This allows the Python script to call high-speed C functions directly.
* **Exported Functions:**
    * `resetCube()`: Sets the cube to its solved state.
    * `applyMove(int action)`: Executes one of 12 rotations (U, U', R, R', etc.).
    * `isSolved()`: Returns a boolean check of the current state.
    * `getCube(int face, int index)`: Returns the color value of a specific piece.

### 3. `cube_interface.py`
The Reinforcement Learning wrapper and training script.
* **Environment:** Implements a `CubeEnv` class that interacts with the DLL using `ctypes`.
* **Reward System:** * **+10.0** for a solved cube.
    * **-0.01** per move (penalty to encourage the shortest path).
* **Curriculum Learning:** The script trains the agent using "Levels." It starts with 1-move scrambles and only increases the difficulty (up to 30 moves) once the agent reaches a 95% success rate.



---

## Getting Started

### Prerequisites
* **Python 3.x**
* **Windows OS** (to load the `.dll` file)
* Required Python libraries: `ctypes`, `numpy` (if using a neural network), and `random`.

### Installation & Usage
1.  Place `engine.c`, `cube_sim.dll`, and `cube_interface.py` in the same directory.
2.  Ensure you have an RL model/brain defined in your `cube_interface.py` (the `brain` object).
3.  Run the training interface:
    ```bash
    python cube_interface.py
    ```

## 🛠 Compilation
If you modify the `engine.c` file, you must recompile the DLL:
```bash
gcc -shared -o cube_sim.dll engine.c
