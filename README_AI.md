# Emergency Ambulance Route Planning Agent

## Project Overview

The **Emergency Ambulance Route Planning Agent** is an AI-based route-planning project that finds routes for an ambulance travelling through a simulated road network of Multan.

The system first finds a route from the **Ambulance Base** to the selected emergency location. After reaching the emergency location, it searches for the nearest available hospital and finds a route to that hospital.

The project implements and compares three uninformed and informed search algorithms:

- **Uniform Cost Search (UCS)**
- **Greedy Best-First Search**
- **A* Search**

The aim is to explore how different search algorithms perform when planning emergency routes in a road network with traffic costs, closed roads, and hospital availability.

## Main Features

- Represents Multan locations and roads as a graph.
- Stores road distance, traffic level, route cost, and road status.
- Calculates road cost using the following formula:

  `Cost = Distance + (Traffic Level × 2)`

- Finds a route from the ambulance base to an emergency location.
- Searches for the nearest available hospital from the emergency location.
- Avoids roads marked as closed.
- Allows traffic levels to be changed, updating the corresponding road cost.
- Allows hospital availability to be updated.
- Displays the road network using Matplotlib.
- Compares UCS, Greedy, and A* using route cost, nodes explored, and execution time.
- Includes test cases for normal routes, road closures, unavailable hospitals, invalid locations, unreachable destinations, and alternative routes.

## Algorithms Used

### 1. Uniform Cost Search (UCS)

UCS expands the route with the lowest accumulated path cost. It uses the total cost travelled so far to decide which route to explore next.

### 2. Greedy Best-First Search

Greedy Best-First Search selects the next location using a heuristic that estimates the straight-line distance between the current location and the destination.

### 3. A* Search

A* combines the accumulated path cost and the heuristic estimate:

`f(n) = g(n) + h(n)`

Where:

- `g(n)` is the cost from the starting location to the current location.
- `h(n)` is the estimated straight-line distance from the current location to the goal.
- `f(n)` is the estimated total cost of the route through the current location.

## Road Network

The simulated network contains locations such as:

- Ambulance Base
- Cantt
- Gulgasht
- Chowk Kumharanwala
- Nishtar Hospital
- Bosan Road
- City Hospital
- Multan Medical Complex
- Shah Rukn-e-Alam
- Mumtazabad
- Vehari Chowk
- BZU
- Chungi No. 9
- Abdali Road
- New Multan
- Suraj Miani
- Chowk Fawara
- Qasim Bela
- Daulat Gate
- LMQ Road

The hospitals represented in the project are:

1. Nishtar Hospital
2. City Hospital
3. Multan Medical Complex

Roads are represented as connections between locations. Each road has a distance, traffic level, calculated cost, and open/closed status.

## Requirements

- Python 3
- Jupyter Notebook or JupyterLab
- Matplotlib

Install Matplotlib if it is not already installed:

```bash
pip install matplotlib
```

The other modules used by the notebook (`time` and `math`) are included in Python's standard library.

## How to Run

1. Download or clone this project.
2. Make sure Python and Jupyter Notebook are installed.
3. Install Matplotlib using the command above.
4. Open `EnergencyAmbulanceRoutePlanningAgent_Project.ipynb` in Jupyter Notebook or JupyterLab.
5. Run the notebook cells in order, starting from the first cell.
6. When prompted, enter an emergency location exactly as it appears in the available locations list.
7. Observe the ambulance route, selected hospital, route cost, nodes explored, and execution time.

**Important:** The notebook contains separate execution cells for UCS, Greedy, and A*. Running those cells prompts for an emergency location. The comparison and test-case sections also run their own route searches.

## Algorithm Comparison

The project compares the three algorithms using:

- **Selected Hospital:** The available hospital selected by the search.
- **Route:** The sequence of locations from the emergency location to the hospital.
- **Total Cost:** The accumulated cost of the selected hospital route.
- **Nodes Explored:** The number of locations explored by the algorithm.
- **Execution Time:** The time taken by the search.

The comparison section identifies the best result by first comparing route cost and then comparing the number of nodes explored when route costs are equal.

## Test Cases

The notebook includes the following test scenarios:

| Test Case | Description |
|---|---|
| Normal Route | Finds routes under normal road and hospital conditions. |
| Closed Roads | Closes selected roads and checks route planning. |
| Two Hospitals Unavailable | Marks City Hospital and Multan Medical Complex unavailable. |
| Unknown Emergency Location | Checks how the system handles an invalid location. |
| All Hospitals Unavailable | Marks all hospitals unavailable. |
| Emergency Location Unreachable | Closes selected roads connected to the Ambulance Base. |
| Alternative Route | Closes a road from the original route and searches for another route. |

## Project Structure

The project is provided as a Jupyter Notebook:

```text
Emergency-Ambulance-Route-Planning-Agent/
│
├── EnergencyAmbulanceRoutePlanningAgent_Project.ipynb
└── README.md
```

The notebook contains the road network, hospital selection function, search algorithms, visualization, algorithm comparison, and test cases in separate cells.

## Technologies Used

- **Python:** Main programming language.
- **Jupyter Notebook:** Development and execution environment.
- **Matplotlib:** Visualization of the road network.
- **Graph Representation:** Stores locations and road connections.
- **AI Search Algorithms:** UCS, Greedy Best-First Search, and A*.

## Limitations

- The road network is predefined and simulated.
- Road distances, traffic levels, and coordinates are stored in the notebook rather than retrieved from live services.
- The project does not use live GPS tracking or real-time traffic information.
- Hospital availability is changed manually in the project.
- The displayed network is a project visualization, not a live navigation map.

## Conclusion

The Emergency Ambulance Route Planning Agent demonstrates how AI search algorithms can be used for emergency route planning. It finds a route from the ambulance base to an emergency location, selects an available hospital based on route cost, handles closed roads, and compares the performance of UCS, Greedy Best-First Search, and A*.

The project provides a practical demonstration of graph representation, heuristic search, route-cost calculation, visualization, and algorithm performance comparison.
