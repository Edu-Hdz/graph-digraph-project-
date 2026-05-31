
# 🕸️ Graph Matrix Generator

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green)
![Status](https://img.shields.io/badge/status-complete-brightgreen)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

## 📌 Project Overview

**Graph Matrix Generator** is an interactive desktop application built with Python and Tkinter that allows users to create, visualize, and analyze graphs and digraphs (directed graphs) in real time.

The application automatically calculates and displays:
- ✅ **Adjacency Matrix** (which vertices are connected)
- ✅ **Incidence Matrix** (which edges connect which vertices)
- ✅ **Vertex Degrees** (in-degree, out-degree, or total degree)

No more manual matrix calculations. Just click, draw, and see the matrices update instantly.

---

## 🎯 Why This Project?

In graph theory courses, students spend hours calculating adjacency and incidence matrices by hand. This tool automates that process, allowing users to:

- Focus on understanding graph **structures** instead of repetitive calculations
- Experiment with **directed vs undirected** graphs
- Visualize **loops** and **multiple edges** (future feature)
- Get instant feedback on vertex degrees

---

## 🖥️ Interface Preview

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  Editor de Grafos                                                           │
├─────────────────────────────────┬───────────────────────────────────────────┤
│                                 │  ┌─────────────────────────────────────┐ │
│                                 │  │ MANUAL                              │ │
│                                 │  │ CLICK IZQUIERDO:                    │ │
│                                 │  │ - Crear vertices                    │ │
│                                 │  │ - Crear aristas                     │ │
│                                 │  │ - Crear loops                       │ │
│                                 │  │                                     │ │
│                                 │  │ DIRIGIDO:                           │ │
│                                 │  │ - Con flechas                       │ │
│                                 │  │                                     │ │
│                                 │  │ NO DIRIGIDO:                        │ │
│          Canvas                 │  │ - Sin flechas                       │ │
│      (Graph drawing area)       │  └─────────────────────────────────────┘ │
│                                 │                                           │
│                                 │  ┌─────────────────────────────────────┐ │
│                                 │  │ Tipo de Grafo                       │ │
│                                 │  │ ○ No Dirigido                       │ │
│                                 │  │ ● Dirigido                          │ │
│                                 │  │ [LIMPIAR TODO] [EJEMPLO]            │ │
│                                 │  └─────────────────────────────────────┘ │
│                                 │                                           │
│                                 │  ┌─────────────────────────────────────┐ │
│                                 │  │ Información                        │ │
│                                 │  │ Tipo: Dirigido                     │ │
│                                 │  │ Vértices: 4                        │ │
│                                 │  │ Aristas: 4                         │ │
│                                 │  │ GRADOS:                            │ │
│                                 │  │ A: out=2, in=1                     │ │
│                                 │  │ B: out=1, in=1                     │ │
│                                 │  │ C: out=1, in=1                     │ │
│                                 │  └─────────────────────────────────────┘ │
│                                 │                                           │
│                                 │  ┌─────────────────────────────────────┐ │
│                                 │  │ Matriz de Adyacencia               │ │
│                                 │  │     A  B  C  D                      │ │
│                                 │  │    --- --- --- ---                  │ │
│                                 │  │ A | 0  1  0  0                      │ │
│                                 │  │ B | 0  0  1  1                      │ │
│                                 │  │ C | 1  0  0  0                      │ │
│                                 │  │ D | 0  0  0  0                      │ │
│                                 │  └─────────────────────────────────────┘ │
│                                 │                                           │
│                                 │  ┌─────────────────────────────────────┐ │
│                                 │  │ Matriz de Incidencia               │ │
│                                 │  │     1  2  3  4                      │ │
│                                 │  │    --- --- --- ---                  │ │
│                                 │  │ A | 1  0  0  0                      │ │
│                                 │  │ B | -1 1  1  0                      │ │
│                                 │  │ C | 0  -1 0  1                      │ │
│                                 │  │ D | 0  0  -1 -1                     │ │
│                                 │  └─────────────────────────────────────┘ │
└─────────────────────────────────┴───────────────────────────────────────────┘
```

---

## ⚙️ Features

### 1. Interactive Graph Construction

| Action | Result |
|--------|--------|
| **Left click** on empty canvas | Create a new vertex (A, B, C, ...) |
| **Click vertex A → click vertex B** | Create an edge from A to B |
| **Click same vertex twice** | Create a loop (edge from vertex to itself) |
| **Right click** on a vertex | Delete vertex (all connected edges are removed automatically) |

### 2. Directed / Undirected Mode

- **No Dirigido (Undirected)** : Edges have no arrows. Matrix is symmetric.
- **Dirigido (Directed)** : Edges have arrows. Incidence matrix uses +1 (out), -1 (in).

### 3. Real-Time Matrix Calculations

#### Adjacency Matrix

Shows connections between vertices. For a graph with 4 vertices:

```
    A  B  C  D
A | 0  1  0  0
B | 0  0  1  1
C | 1  0  0  0
D | 0  0  0  0
```

- `1` in position (i,j) means there is an edge from vertex i to vertex j
- For undirected graphs, the matrix is symmetric

#### Incidence Matrix

Shows relationships between vertices and edges. For a digraph:

```
     1  2  3  4
A |  1  0  0  0    (edge 1 goes OUT of A)
B | -1  1  1  0    (edge 1 goes INTO B, edges 2 and 3 go OUT)
C |  0 -1  0  1    (edge 2 goes INTO C, edge 4 goes OUT)
D |  0  0 -1 -1    (edges 3 and 4 go INTO D)
```

- `+1` = edge **leaves** the vertex (outgoing)
- `-1` = edge **enters** the vertex (incoming)
- `2` = **loop** (edge starts and ends at same vertex)

### 4. Degree Calculation

| Graph Type | Degrees Displayed |
|------------|-------------------|
| Undirected | Total degree (number of incident edges, loops count twice) |
| Directed | out-degree + in-degree (example: `out=2, in=1`) |

### 5. Helper Buttons

| Button | Function |
|--------|----------|
| **LIMPIAR TODO** | Clears all vertices and edges. Start from scratch. |
| **EJEMPLO** | Loads a pre-defined graph to demonstrate functionality. |

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.x** | Core programming language |
| **Tkinter** | GUI framework (native to Python) |
| **Math** | Geometry calculations for arrows, loops, and edge positioning |

---

## 📁 Repository Structure

```
Graph-Matrix-Generator/
├── g1.py                 # Main application (GUI + logic)
├── README.md             # This file
└── requirements.txt      # Dependencies (tkinter is built-in)
```

> **Note:** Tkinter comes pre-installed with Python. No additional packages required!

---

## 🚀 How to Run

### Prerequisites
- Python 3.x installed on your system

### Steps

1. **Clone or download** this repository

2. **Open a terminal** in the project folder

3. **Run the application:**
   ```bash
   python g1.py
   ```

4. **Follow the on-screen manual**:
   - Left click → create vertex
   - Click vertex A → click vertex B → create edge
   - Click same vertex twice → create loop
   - Right click on vertex → delete vertex

---

## 📸 Example Walkthrough

### Step 1: Create vertices
Left click four times on the canvas. You will see vertices labeled A, B, C, D.

### Step 2: Create edges
- Click A → click B (creates edge A→B)
- Click B → click C (creates edge B→C)
- Click C → click A (creates edge C→A)
- Click B → click D (creates edge B→D)

### Step 3: Switch to directed mode
Select **"Dirigido"**. Edges now have arrows.

### Step 4: View matrices
Look at the right panel. Adjacency and incidence matrices update automatically.

### Step 5: Check degrees
The information panel shows:
```
A: out=2, in=1
B: out=1, in=1
C: out=1, in=1
D: out=0, in=1
```

---

## 📊 Sample Outputs

### Adjacency Matrix (Directed)

```
     A  B  C  D
     ---------
A |  0  1  0  0
B |  0  0  1  1
C |  1  0  0  0
D |  0  0  0  0
```

### Incidence Matrix (Directed)

```
     1  2  3  4
A |  1  0  0  0
B | -1  1  1  0
C |  0 -1  0  1
D |  0  0 -1 -1
```

### Degrees (Directed)

| Vertex | Out-degree | In-degree |
|--------|------------|-----------|
| A      | 2          | 1         |
| B      | 1          | 1         |
| C      | 1          | 1         |
| D      | 0          | 1         |

---

## 🧠 Educational Value

This tool is ideal for:

- **Graph Theory students** who want to visualize concepts
- **Mathematics professors** looking for classroom demonstrations
- **Self-learners** exploring discrete mathematics
- **Anyone** who needs to calculate matrices without doing it by hand

---

## 🔮 Future Improvements

| Feature | Status |
|---------|--------|
| Save/Load graphs to file | 📋 Planned |
| Export matrices to CSV/Excel | 📋 Planned |
| Weighted edges | 📋 Planned |
| Multi-edge support | 📋 Planned |
| Graph isomorphism check | 📋 Planned |
| Shortest path visualization | 📋 Planned |


---

## 📄 License

This project is open source under the **MIT License**.

---

## ⭐ Show Your Support

If this tool helped you understand graph matrices better, please give it a ⭐ on GitHub!

---
