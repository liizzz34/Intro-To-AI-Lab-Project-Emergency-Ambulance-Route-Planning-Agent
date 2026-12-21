#!/usr/bin/env python
# coding: utf-8

# In[5]:


#=========================== Road Network ===========================

class RoadNetwork:
    def __init__(self):

        self.graph = {}
        self.coordinates = {}
        self.hospitals = []

        # All Locations

        locations = [
            "Ambulance Base",
            "Cantt",
            "Gulgasht",
            "Chowk Kumharanwala",
            "Nishtar Hospital",
            "Bosan Road",
            "City Hospital",
            "Multan Medical Complex",
            "Shah Rukn-e-Alam",
            "Mumtazabad",
            "Vehari Chowk",
            "BZU",
            "Chungi No. 9",
            "Abdali Road",
            "New Multan",
            "Suraj Miani",
            "Chowk Fawara",
            "Qasim Bela",
            "Daulat Gate",
            "LMQ Road"
        ]

        for location in locations:
            self.graph[location] = []

        # Coordinates

        self.coordinates = {
            "Ambulance Base": (1, 1),
            "Cantt": (3, 2),
            "Gulgasht": (5, 5),
            "Chowk Kumharanwala": (6, 2),
            "Nishtar Hospital": (8, 4),
            "Bosan Road": (7, 7),
            "City Hospital": (9, 7),
            "Multan Medical Complex": (10, 3),
            "Shah Rukn-e-Alam": (4, 4),
            "Mumtazabad": (8, 1),
            "Vehari Chowk": (5, 0),
            "BZU": (3, 8),
            "Chungi No. 9": (6, 5),
            "Abdali Road": (5, 3),
            "New Multan": (10, 0),
            "Suraj Miani": (1, 6),
            "Chowk Fawara": (3, 4),
            "Qasim Bela": (1, 9),
            "Daulat Gate": (2, 3),
            "LMQ Road": (7, 0)
        }

        # Hospitals

        self.hospitals = [
            {
                "name": "Nishtar Hospital",
                "location": "Nishtar Hospital",
                "available": True
            },
            {
                "name": "City Hospital",
                "location": "City Hospital",
                "available": True
            },
            {
                "name": "Multan Medical Complex",
                "location": "Multan Medical Complex",
                "available": True
            }
        ]

        # Roads

        self.add_road("Ambulance Base", "Cantt", 6, 0)
        self.add_road("Ambulance Base", "Gulgasht", 9, 2)
        self.add_road("Ambulance Base", "Daulat Gate", 4, 1)
        self.add_road("Ambulance Base", "Vehari Chowk", 8, 1)

        self.add_road("Cantt", "Chowk Kumharanwala", 8, 1)
        self.add_road("Cantt", "Nishtar Hospital", 8, 1)
        self.add_road("Cantt", "Shah Rukn-e-Alam", 5, 0)

        self.add_road("Gulgasht", "Bosan Road", 7, 0)
        self.add_road("Gulgasht", "Nishtar Hospital", 9, 2)
        self.add_road("Gulgasht", "BZU", 7, 1)
        self.add_road("Gulgasht", "Chungi No. 9", 5, 0)
        self.add_road("Gulgasht", "Qasim Bela", 9, 1)
        self.add_road("Gulgasht", "Abdali Road", 6, 0)

        self.add_road("Bosan Road", "Chowk Kumharanwala", 10, 1)
        self.add_road("Bosan Road", "City Hospital", 6, 0)
        self.add_road("Bosan Road", "BZU", 6, 1)
        self.add_road("Bosan Road", "Chungi No. 9", 5, 0)

        self.add_road("Chowk Kumharanwala", "Multan Medical Complex", 9, 2)
        self.add_road("Chowk Kumharanwala", "Mumtazabad", 5, 0)
        self.add_road("Chowk Kumharanwala", "Chungi No. 9", 5, 1)
        self.add_road("Chowk Kumharanwala", "LMQ Road", 5, 1)

        self.add_road("Nishtar Hospital", "Multan Medical Complex", 6, 1)
        self.add_road("Nishtar Hospital", "Chungi No. 9", 5, 0)

        self.add_road("City Hospital", "Multan Medical Complex", 5, 0)
        self.add_road("City Hospital", "New Multan", 6, 1)
        self.add_road("Chungi No. 9", "City Hospital", 6, 1)

        self.add_road("Shah Rukn-e-Alam", "Chowk Fawara", 4, 0)
        self.add_road("Shah Rukn-e-Alam", "Abdali Road", 5, 1)

        self.add_road("Chowk Fawara", "Daulat Gate", 3, 0)
        self.add_road("Daulat Gate", "Abdali Road", 4, 0)
        self.add_road("Abdali Road", "Vehari Chowk", 5, 0)

        self.add_road("Vehari Chowk", "Mumtazabad", 5, 1)
        self.add_road("Mumtazabad", "LMQ Road", 4, 0)
        self.add_road("LMQ Road", "New Multan", 5, 0)
        self.add_road("New Multan", "Multan Medical Complex", 7, 1)

        self.add_road("Suraj Miani", "Qasim Bela", 5, 0)
        self.add_road("Suraj Miani", "BZU", 7, 1)
        self.add_road("Qasim Bela", "BZU", 6, 0)

    # Add Road

    def add_road(self, a, b, distance, traffic):

        cost = distance + traffic * 2

        self.graph[a].append({
            "node": b,
            "distance": distance,
            "traffic": traffic,
            "cost": cost,
            "closed": False
        })

        self.graph[b].append({
            "node": a,
            "distance": distance,
            "traffic": traffic,
            "cost": cost,
            "closed": False
        })

    # Get Locations

    def get_locations(self):
        return list(self.graph.keys())

    # Close Road

    def close_road(self, a, b):

        if a not in self.graph or b not in self.graph:
            return False

        for road in self.graph[a]:

            if road["node"] == b:

                road["closed"] = True

                for other in self.graph[b]:
                    if other["node"] == a:
                        other["closed"] = True

                return True

        return False

    # Open Road

    def open_road(self, a, b):

        if a not in self.graph or b not in self.graph:
            return False

        for road in self.graph[a]:

            if road["node"] == b:

                road["closed"] = False

                for other in self.graph[b]:
                    if other["node"] == a:
                        other["closed"] = False

                return True

        return False

    # Change Traffic

    def change_traffic(self, a, b, level):

        if a not in self.graph or b not in self.graph:
            return False

        for road in self.graph[a]:

            if road["node"] == b:

                road["traffic"] = level
                road["cost"] = road["distance"] + level * 2

                for other in self.graph[b]:

                    if other["node"] == a:
                        other["traffic"] = level
                        other["cost"] = other["distance"] + level * 2

                return True

        return False

    # Change Hospital Availability

    def set_hospital_availability(self, name, available):

        for hospital in self.hospitals:

            if hospital["name"] == name:
                hospital["available"] = available
                return True

        return False


# In[2]:


def select_hospital(network, emergency_location, search_algorithm):

    best_hospital = None
    best_route = None
    lowest_cost = float("inf")

    for hospital in network.hospitals:

        if not hospital["available"]:
            continue

        location = hospital["location"]

        route = search_algorithm(
            network,
            emergency_location,
            location,
            show_steps=False
        )

        if route is not None and route["cost"] < lowest_cost:

            lowest_cost = route["cost"]
            best_hospital = hospital["name"]
            best_route = route

    return best_hospital, best_route


# In[6]:


# File: ucs.py

import time

# Uniform Cost Search
def ucs(network, start, goal, show_steps=True):

    start_time = time.time()

    frontier = [(start, [start], 0)]
    best_cost = {start: 0}
    explored = []
    nodes = 0

    if show_steps:
        print("\n========== UCS SEARCH ==========")

    while frontier:

        frontier.sort(key=lambda x: x[2])
        current, path, cost = frontier.pop(0)

        if cost > best_cost[current]:
            continue

        if current in explored:
            continue

        explored.append(current)
        nodes += 1

        if show_steps:
            print("\nExploring:", current)
            print("Current Path:", " -> ".join(path))
            print("Current Cost:", cost)

        if current == goal:

            execution_time = time.time() - start_time

            if show_steps:
                print("\n========== UCS FINAL RESULT ==========")
                print("Final Path:", " -> ".join(path))
                print("Total Cost:", cost)
                print("Nodes Explored:", nodes)
                print("Execution Time:", execution_time)

            return {
                "path": path,
                "cost": cost,
                "nodes": nodes,
                "time": execution_time
            }

        for road in network.graph[current]:

            neighbor = road["node"]

            if road["closed"]:
                if show_steps:
                    print("Closed Road:", current, "->", neighbor)
                continue

            new_cost = cost + road["cost"]
            new_path = path + [neighbor]

            if show_steps:
                print("Checking Path:", " -> ".join(new_path))
                print("Path Cost:", new_cost)

            if neighbor not in best_cost or new_cost < best_cost[neighbor]:

                best_cost[neighbor] = new_cost
                frontier.append((neighbor, new_path, new_cost))

                if show_steps:
                    print("Added to Frontier")

    if show_steps:
        print("No Route Found")

    return None

# Run UCS
network = RoadNetwork()

print("\nAvailable Emergency Locations:")

for location in network.graph:
    print("-",location)

emergency_location = input("\nEnter Emergency Location: ").strip()

if emergency_location not in network.graph:

    print("Invalid Emergency Location!")

else:

    # Phase 1: Ambulance Base to Emergency Location

    print("\n========== AMBULANCE ROUTE ==========")

    ambulance_route = ucs(
        network,
        "Ambulance Base",
        emergency_location
    )

    if ambulance_route is not None:

        print("\nAmbulance successfully reached the emergency location.")

        # Phase 2: Emergency Location to Nearest Hospital

        hospital, hospital_route = select_hospital(
            network,
            emergency_location,
            ucs
        )

        if hospital is not None:

            # Get selected hospital location
            for h in network.hospitals:
                if h["name"] == hospital:
                    hospital_location = h["location"]
                    break

            print("\n========== HOSPITAL ROUTE SEARCH ==========")

            # Detailed UCS search only for selected hospital
            hospital_route = ucs(
                network,
                emergency_location,
                hospital_location
            )

            print("\n========== FINAL HOSPITAL RESULT ==========")
            print("Emergency Location:", emergency_location)
            print("Nearest Hospital:", hospital)
            print("Hospital Route:", " -> ".join(hospital_route["path"]))
            print("Total Cost:", hospital_route["cost"])
            print("Nodes Explored:", hospital_route["nodes"])
            print("Execution Time:", hospital_route["time"])

        else:
            print("No available hospital found.")

    else:
        print("Emergency location is unreachable from Ambulance Base.")



# In[7]:


#========================Greedy=======================
import time
import math

#==================== Heuristic Function ======================

def heuristic(network, current, goal):

    x1, y1 = network.coordinates[current]
    x2, y2 = network.coordinates[goal]

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


#==================== Greedy Best First Search ======================

def greedy(network, start, goal, show_steps=True):

    start_time = time.time()

    frontier = [(start, [start], 0, heuristic(network, start, goal))]
    visited = []
    nodes = 0

    if show_steps:
        print("\n========== GREEDY SEARCH ==========")

    while frontier:

        frontier.sort(key=lambda x: x[3])

        current, path, cost, h = frontier.pop(0)

        if current in visited:
            continue

        visited.append(current)
        nodes += 1

        if show_steps:
            print("\nExploring:", current)
            print("Current Path:", " -> ".join(path))
            print("Heuristic:", h)
            print("Path Cost So Far:", cost)

        if current == goal:

            execution_time = time.time() - start_time

            if show_steps:
                print("\n========== GREEDY FINAL RESULT ==========")
                print("Final Path:", " -> ".join(path))
                print("Total Cost:", cost)
                print("Nodes Explored:", nodes)
                print("Execution Time:", execution_time)

            return {
                "path": path,
                "cost": cost,
                "nodes": nodes,
                "time": execution_time
            }

        for road in network.graph[current]:

            neighbor = road["node"]

            if road["closed"]:
                if show_steps:
                    print("Closed Road:", current, "->", neighbor)
                continue

            if neighbor in visited:
                continue

            new_cost = cost + road["cost"]
            new_path = path + [neighbor]
            new_h = heuristic(network, neighbor, goal)

            if show_steps:
                print("Checking Path:", " -> ".join(new_path))
                print("Path Cost:", new_cost)
                print("Heuristic:", new_h)

            frontier.append((neighbor, new_path, new_cost, new_h))

            if show_steps:
                print("Added to Frontier")

    if show_steps:
        print("No Route Found")

    return None

#==================== Run Greedy ======================

network = RoadNetwork()

print("\nAvailable Emergency Locations:")

for location in network.graph:
    print(location)

emergency_location = input("\nEnter Emergency Location: ").strip()

if emergency_location not in network.graph:

    print("Invalid Emergency Location!")

else:

    # Phase 1: Ambulance Base to Emergency Location

    print("\n========== AMBULANCE ROUTE ==========")

    ambulance_route = greedy(
        network,
        "Ambulance Base",
        emergency_location
    )

    if ambulance_route is not None:

        print("\nAmbulance successfully reached the emergency location.")

        # Phase 2: Emergency Location to Nearest Hospital

        hospital, hospital_route = select_hospital(
            network,
            emergency_location,
            greedy
        )

        if hospital is not None:

            for h in network.hospitals:
                if h["name"] == hospital:
                    hospital_location = h["location"]
                    break

            print("\n========== HOSPITAL ROUTE SEARCH ==========")

            hospital_route = greedy(
                network,
                emergency_location,
                hospital_location
            )

            print("\n========== FINAL HOSPITAL RESULT ==========")
            print("Emergency Location:", emergency_location)
            print("Nearest Hospital:", hospital)
            print("Hospital Route:", " -> ".join(hospital_route["path"]))
            print("Total Cost:", hospital_route["cost"])
            print("Nodes Explored:", hospital_route["nodes"])
            print("Execution Time:", hospital_route["time"])

        else:
            print("No available hospital found.")

    else:
        print("Emergency location is unreachable from Ambulance Base.")


# In[8]:


#======================================ASTAR=========================

import time
import math

#==================== Heuristic Function ======================

def heuristic(network, current, goal):

    x1, y1 = network.coordinates[current]
    x2, y2 = network.coordinates[goal]

    return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)


#==================== A* Search ======================

def astar(network, start, goal, show_steps=True):
    start_time = time.time()

    start_h = heuristic(network, start, goal)

    frontier = [(start, [start], 0, start_h, start_h)]
    best_cost = {start: 0}
    visited = []
    nodes = 0

    if show_steps:
        print("\n========== A* SEARCH ==========")

    while frontier:

        frontier.sort(key=lambda x: x[4])

        current, path, g, h, f = frontier.pop(0)

        if g > best_cost[current]:
            continue

        if current in visited:
            continue

        visited.append(current)
        nodes += 1

        if show_steps:
            print("\nExploring:", current)
            print("Current Path:", " -> ".join(path))
            print("g Cost:", g)
            print("h Heuristic:", h)
            print("f Value:", f)

        if current == goal:

            execution_time = time.time() - start_time

            if show_steps:
                print("\n========== A* FINAL RESULT ==========")
                print("Final Path:", " -> ".join(path))
                print("Total Cost:", g)
                print("Nodes Explored:", nodes)
                print("Execution Time:", execution_time)

            return {
                "path": path,
                "cost": g,
                "nodes": nodes,
                "time": execution_time
            }

        for road in network.graph[current]:

            neighbor = road["node"]

            if road["closed"]:
                if show_steps:
                    print("Closed Road:", current, "->", neighbor)
                continue

            new_g = g + road["cost"]
            new_h = heuristic(network, neighbor, goal)
            new_f = new_g + new_h
            new_path = path + [neighbor]

            if show_steps:
                print("Checking Path:", " -> ".join(new_path))
                print("g Cost:", new_g)
                print("h Heuristic:", new_h)
                print("f Value:", new_f)

            if neighbor not in best_cost or new_g < best_cost[neighbor]:

                best_cost[neighbor] = new_g
                frontier.append((neighbor, new_path, new_g, new_h, new_f))

                if show_steps:
                    print("Added to Frontier")

    if show_steps:
        print("No Route Found")

    return None

#==================== Run A* ======================

network = RoadNetwork()

print("\nAvailable Emergency Locations:")

for location in network.graph:
    print(location)

emergency_location = input("\nEnter Emergency Location: ").strip()

if emergency_location not in network.graph:

    print("Invalid Emergency Location!")

else:

    # Phase 1: Ambulance Base to Emergency Location

    print("\n========== AMBULANCE ROUTE ==========")

    ambulance_route = astar(
        network,
        "Ambulance Base",
        emergency_location
    )

    if ambulance_route is not None:

        print("\nAmbulance successfully reached the emergency location.")

        # Phase 2: Emergency Location to Nearest Hospital

        hospital, hospital_route = select_hospital(
            network,
            emergency_location,
            astar
        )

        if hospital is not None:

            for h in network.hospitals:
                if h["name"] == hospital:
                    hospital_location = h["location"]
                    break

            print("\n========== HOSPITAL ROUTE SEARCH ==========")

            hospital_route = astar(
                network,
                emergency_location,
                hospital_location
            )

            print("\n========== FINAL HOSPITAL RESULT ==========")
            print("Emergency Location:", emergency_location)
            print("Nearest Hospital:", hospital)
            print("Hospital Route:", " -> ".join(hospital_route["path"]))
            print("Total Cost:", hospital_route["cost"])
            print("Nodes Explored:", hospital_route["nodes"])
            print("Execution Time:", hospital_route["time"])

        else:
            print("No available hospital found.")

    else:
        print("Emergency location is unreachable from Ambulance Base.")


# In[9]:


#======================== Visualization =========================

import matplotlib.pyplot as plt


def draw_network(network, route=None):

    plt.figure(figsize=(14, 10))

    # Draw All Roads

    for location in network.graph:

        x, y = network.coordinates[location]

        for road in network.graph[location]:

            next_node = road["node"]

            x2, y2 = network.coordinates[next_node]

            # Avoid Drawing Duplicate Roads

            if location < next_node:

                if road["closed"]:

                    plt.plot(
                        [x, x2],
                        [y, y2],
                        color="black",
                        linestyle="--",
                        linewidth=1.5
                    )

                else:

                    plt.plot(
                        [x, x2],
                        [y, y2],
                        color="gray",
                        linewidth=1.5
                    )

                # Display Road Cost

                middle_x = (x + x2) / 2
                middle_y = (y + y2) / 2

                plt.text(
                    middle_x,
                    middle_y,
                    str(road["cost"]),
                    fontsize=9,
                    color="black",
                    backgroundcolor="white"
                )

    # Draw All Locations

    for location in network.graph:

        x, y = network.coordinates[location]

        if location == "Ambulance Base":

            color = "blue"

        elif location in [
            hospital["location"]
            for hospital in network.hospitals
        ]:

            color = "green"

        else:

            color = "orange"

        plt.scatter(
            x,
            y,
            color=color,
            s=150,
            zorder=3
        )

        plt.text(
            x,
            y + 0.2,
            location,
            fontsize=9,
            ha="center"
        )

    # Highlight Selected Route

    if route:

        for i in range(len(route) - 1):

            a = route[i]
            b = route[i + 1]

            x1, y1 = network.coordinates[a]
            x2, y2 = network.coordinates[b]

            plt.plot(
                [x1, x2],
                [y1, y2],
                color="red",
                linewidth=3,
                zorder=2
            )

    # Final Network Display

    plt.title("Emergency Ambulance Road Network", fontsize=16)

    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")

    plt.grid(True)

    plt.tight_layout()

    plt.show()


# In[10]:


network = RoadNetwork()

draw_network(network)


# In[11]:


#================== Compare =========================

network = RoadNetwork()

# Display Available Locations

print("\n========== AVAILABLE LOCATIONS ==========")

for location in network.graph:
    print("-", location)

# Get Emergency Location

emergency = input("\nEnter Emergency Location: ").strip()


#================== Comparison Function ==================

def compare_algorithm(network, emergency, algorithm):

    # First Journey: Ambulance Base to Emergency Location

    ambulance_route = algorithm(
        network,
        "Ambulance Base",
        emergency,
        show_steps=False
    )

    if ambulance_route is None:
        return None

    # Second Journey: Emergency Location to Available Hospitals

    best_hospital = None
    best_route = None
    lowest_cost = float("inf")

    for hospital in network.hospitals:

        if not hospital["available"]:
            continue

        location = hospital["location"]

        route = algorithm(
            network,
            emergency,
            location,
            show_steps=False
        )

        if route is not None and route["cost"] < lowest_cost:

            lowest_cost = route["cost"]
            best_hospital = hospital
            best_route = route

    if best_hospital is None:
        return None

    return {
        "hospital": best_hospital["name"],
        "path": best_route["path"],
        "cost": best_route["cost"],
        "nodes": best_route["nodes"],
        "time": best_route["time"]
    }


#================== Validate Emergency Location ==================

if emergency not in network.graph:

    print("\nEmergency Location is Invalid.")

else:

    #================== Run All Algorithms ==================

    ucs_result = compare_algorithm(network, emergency, ucs)

    greedy_result = compare_algorithm(network, emergency, greedy)

    astar_result = compare_algorithm(network, emergency, astar)


    #================== Final Comparison ==================

    print("\n========== HOSPITAL ROUTE COMPARISON ==========")

    print("Emergency Location:", emergency)

    results = [
        ("UCS", ucs_result),
        ("Greedy", greedy_result),
        ("A*", astar_result)
    ]

    for name, result in results:

        print("\n----------", name, "----------")

        if result is None:
            print("No Route Found")
            continue

        print("Selected Hospital:", result["hospital"])
        print("Final Route:", " -> ".join(result["path"]))
        print("Total Cost:", result["cost"])
        print("Nodes Explored:", result["nodes"])
        print("Execution Time:", result["time"])


    #================== Identify Best Algorithm ==================

    valid_results = [
        (name, result)
        for name, result in results
        if result is not None
    ]

    if valid_results:

        # First compare Path Cost

        lowest_cost = min(
            result["cost"] for name, result in valid_results
        )

        cost_winners = [
            (name, result)
            for name, result in valid_results
            if result["cost"] == lowest_cost
        ]

        # If Path Costs are equal, compare Nodes Explored

        lowest_nodes = min(
            result["nodes"] for name, result in cost_winners
        )

        best_algorithms = [
            (name, result)
            for name, result in cost_winners
            if result["nodes"] == lowest_nodes
        ]

        print("\n========== BEST RESULT ==========")

        if len(best_algorithms) == 1:

            name, result = best_algorithms[0]

            print("Best Algorithm:", name)

        else:

            names = [name for name, result in best_algorithms]

            print("Algorithms with Equal Performance:", ", ".join(names))
            print("Both Path Cost and Nodes Explored are equal.")

        print("Selected Hospital:", best_algorithms[0][1]["hospital"])
        print("Lowest Route Cost:", lowest_cost)
        print("Nodes Explored:", lowest_nodes)
        print("Best Route:", " -> ".join(best_algorithms[0][1]["path"]))

    else:

        print("\nNo Algorithm Found a Valid Hospital Route.")


# In[12]:


#========================== File: test_cases.py ==========================

#========================== Emergency Location ==========================

emergency = "New Multan"


#========================== Helper: Run Complete Journey ==========================

def run_journey(network, emergency, algorithm):
    if emergency not in network.graph:
        print("Invalid Emergency Location!!")
        return None

    # Ambulance Base to Emergency Location

    ambulance_route = algorithm(
        network,
        "Ambulance Base",
        emergency,
        show_steps=False
    )

    if ambulance_route is None:
        return None

    # Find Nearest Available Hospital

    best_hospital = None
    best_route = None
    lowest_cost = float("inf")

    for hospital in network.hospitals:

        if not hospital["available"]:
            continue

        route = algorithm(
            network,
            emergency,
            hospital["location"],
            show_steps=False
        )

        if route is not None and route["cost"] < lowest_cost:

            lowest_cost = route["cost"]
            best_hospital = hospital
            best_route = route

    if best_hospital is None:

        return {
            "ambulance_route": ambulance_route,
            "hospital": None,
            "hospital_route": None
        }

    return {
        "ambulance_route": ambulance_route,
        "hospital": best_hospital["name"],
        "hospital_route": best_route
    }


#========================== Helper: Display Results ==========================

def display_results(network, emergency):

    algorithms = [
        ("UCS", ucs),
        ("Greedy", greedy),
        ("A*", astar)
    ]

    for name, algorithm in algorithms:

        print("\nAlgorithm:", name)

        result = run_journey(network, emergency, algorithm)

        if result is None:

            print("Emergency Location is Invalid or Unreachable.")

        elif result["hospital"] is None:

            print("Ambulance reached emergency location.")
            print("No Available Hospital Found.")

        else:

            print("Ambulance Route:",
                  " -> ".join(result["ambulance_route"]["path"]))

            print("Selected Hospital:", result["hospital"])

            print("Hospital Route:",
                  " -> ".join(result["hospital_route"]["path"]))

            print("Hospital Route Cost:",
                  result["hospital_route"]["cost"])

            print("Nodes Explored:",
                  result["hospital_route"]["nodes"])

            print("Execution Time:",
                  result["hospital_route"]["time"])


#========================== Test 1: Normal Route ==========================

def test_normal_route():

    network = RoadNetwork()

    print("\n========== Test 1: Normal Route ==========")

    display_results(network, emergency)


#========================== Test 2: Closed Roads ==========================

def test_closed_roads():

    network = RoadNetwork()

    # Close Four Roads Connected to New Multan

    network.close_road("New Multan", "Multan Medical Complex")
    network.close_road("New Multan", "LMQ Road")
    network.close_road("Chowk Kumharanwala", "Chungi No. 9")
    network.close_road("Suraj Miani", "Qasim Bela")

    print("\n========== Test 2: Closed Roads ==========")

    display_results(network, emergency)


#========================== Test 3: Two Hospitals Unavailable ==========================

def test_two_hospitals_unavailable():

    network = RoadNetwork()

    network.set_hospital_availability("City Hospital", False)

    network.set_hospital_availability("Multan Medical Complex", False)

    print("\n========== Test 3: Two Hospitals Unavailable ==========")

    display_results(network, emergency)


#========================== Test 4: Unknown Emergency Location ==========================

def test_unknown_location():

    network = RoadNetwork()

    invalid_location = "Unknown Location"

    print("\n========== Test 4: Unknown Emergency Location ==========")

    display_results(network, invalid_location)


#========================== Test 5: All Hospitals Unavailable ==========================

def test_all_hospitals_unavailable():

    network = RoadNetwork()

    for hospital in network.hospitals:

        network.set_hospital_availability(
            hospital["name"], False
        )

    print("\n========== Test 5: All Hospitals Unavailable ==========")

    display_results(network, emergency)


#========================== Test 6: Emergency Location Unreachable ==========================

def test_emergency_unreachable():

    network = RoadNetwork()

    # Close Main Roads from Ambulance Base

    network.close_road("Ambulance Base", "Cantt")
    network.close_road("Ambulance Base", "Vehari Chowk")

    print("\n========== Test 6: Emergency Location Unreachable ==========")

    display_results(network, emergency)

#========================== Test 7: Alternative Route ==========================

def test_alternative_route():

    algorithms = [
        ("UCS", ucs),
        ("Greedy", greedy),
        ("A*", astar)
    ]

    print("\n========== Test 7: Alternative Route ==========")

    for name, algorithm in algorithms:

        network = RoadNetwork()

        print("\nAlgorithm:", name)

        # Find Original Route

        original_route = algorithm(
            network,
            "Ambulance Base",
            emergency,
            show_steps=False
        )

        if original_route is None:

            print("Original Route Not Found.")
            continue

        print("Original Route:",
              " -> ".join(original_route["path"]))

        # Close First Road of Original Route

        first_location = original_route["path"][0]
        second_location = original_route["path"][1]

        network.close_road(first_location, second_location)

        # Find Alternative Route

        alternative_route = algorithm(
            network,
            "Ambulance Base",
            emergency,
            show_steps=False
        )

        if alternative_route is not None:

            if alternative_route["path"] != original_route["path"]:

                print("Alternative Route Found:")

                print("Route:",
                      " -> ".join(alternative_route["path"]))

                print("Cost:",
                      alternative_route["cost"])

            else:

                print("Same Route Returned.")

        else:

            print("No Alternative Route Found.")

        # Reopen Closed Road

        network.open_road(first_location, second_location)


#========================== Run All Test Cases ==========================

test_normal_route()

test_closed_roads()

test_two_hospitals_unavailable()

test_unknown_location()

test_all_hospitals_unavailable()

test_emergency_unreachable()

test_alternative_route()


# In[ ]:




