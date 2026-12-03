"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque
from social_network import SocialNetwork


def bfs(graph: dict[str, list], start: str) -> list[str] | None:
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    # handle bad/missing start vertex
    if start not in graph:
        print(f"Start vertex {start} was not found in the graph")
        return None

    discovered = []  # holds discovered vectors
    to_visit = deque() # queue of vectors to visit
    # nodes closer to the starting node will be at the front of the queue, and
    # nodes with a larger distance are added to the back throughout the traversal.
    # The Queue is how we ensure Breadth-First traversal.

    # In Depth-First traversal, adjacent nodes would be added to a *stack*, meaning
    # the first items added (start node's adjacents) would be visited after tracing
    # down the full paths of one of the ajacent nodes.

    discovered.append(start)
    to_visit.append(start)  # start searching at the start index

    while len(to_visit) > 0:
        current_vector: str = to_visit.popleft()  # get next vertex
        # Any other desired action could be performed on the visited node here

        # get the vectors 1 step away from the current vector and add them to
        # the queue to visit
        for adjacent in graph[current_vector]:
            if adjacent not in discovered:
                # Add adjacent vectors to list of visited and to_visit
                discovered.append(adjacent)
                to_visit.append(adjacent)

    return discovered


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")

    # this first graph adjacency list is a simple graph example
    adj_list = {
        "A": ["C", "D"],
        "B": ["D"],
        "C": ["A", "E"],
        "D": ["A", "B", "E"],
        "E": ["C", "D", "F"],
        "F": ["E"],
    }

    print("""
Graph 1 Representation:

          A  B
          |\\ |
          | \\|
          C  D
           \\ |
            \\|
             E -- F
    """)

    # this second adjacency list represents a social network. Each node is
    # a person, and the edges represent social network connections between nodes
    social_network = {
        "Alice": ["Bob", "Charlie", "Diana"],
        "Bob": ["Alice", "Diana", "Evan"],
        "Charlie": ["Alice", "Frank", "Grace"],
        "Diana": ["Alice", "Bob", "Evan", "Hannah"],
        "Evan": ["Bob", "Diana"],
        "Frank": ["Charlie", "Grace"],
        "Grace": ["Charlie", "Frank", "Hannah"],
        "Hannah": ["Diana", "Grace"],
    }

    print("""
Social Network Graph (8 Vertices, 11 Edges)

         [Evan]
         /    \\
    [Bob] ---- [Diana] ---- [Hannah]
       \\        /               |
        \\      /                |
        [Alice]                 |
           |                    |
           |                    |
        [Charlie] ---------- [Grace]
            \\                   /
             \\---- [Frank] ----/
    """)


    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")

    print("\nWhen traversing the first graph starting with 'D', below is the traversal order:")
    traversal = bfs(adj_list, "D")
    if traversal:
        print(" -> ".join(traversal))

    print("\nWhen traversing the social network starting with 'Alice', below is the traversal order:")
    social_traversal = bfs(social_network, "Alice")
    if social_traversal:
        print(" -> ".join(social_traversal))

    social_network['Zeke'] = ['Frank']
    social_network['Frank'].append('Zeke')
    print('\nAfter adding a new Person to the graph, connected only to Frank, we can run BFS again '
        + 'and see the new traversal below:')
    social_traversal = bfs(social_network, "Alice")
    if social_traversal:
        print(" -> ".join(social_traversal))

    # When BFS traverses a graph, it starts by visiting the starting
    # node, finding that node's adjacent nodes, and adds the adjacents
    # to a queue. Next, it will pull from the *front* of the queue, visit
    # that node, and add its adjacents to the *back* of the queue. What
    # this does is ensure that the nodes that are 1 distance away from
    # the start are all visited before the nodes that are 2 away, which
    # would all be in the queue behind the nodes with a distance of 1.

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    print('\n--- Disconnected Node')
    # disconnected graph. Add Jeffrey but with no adjacent nodes
    social_network["Jeffrey"] = []
    social_traversal = bfs(social_network, "Alice")
    print("Jeffrey was added to social network as a disconnected node. Traversing "
        + "starting at Alice *should not* have Jeffrey in the list:")
    if social_traversal:
        print(" -> ".join(social_traversal))

    print('\n--- Start Node Does Not Exist')
    # attempt traversal starting at a node that doesn't exist
    print(f"Calling bfs() starting at a node that doesn't exist returns the following: {bfs(social_network, 'TEST')}")


    # ===============================
    # TODO (Student): Real World Scenario
    # ===============================

    print("\n=== REAL WORLD SCENARIO ===")

    network = SocialNetwork()

    # add people
    network.add_entity("Alice", "Person")
    network.add_entity("Bob", "Person")
    network.add_entity("Charlie", "Person")
    network.add_entity("Diana", "Person")
    network.add_entity("Evan", "Person")
    network.add_entity("Frank", "Person")
    network.add_entity("Grace", "Person")
    network.add_entity("Hannah", "Person")
    network.add_entity("Jeffrey", "Person")

    # add businesses/groups
    network.add_entity("Spokane Volleyball", "Group")
    network.add_entity("Target", "Business")

    # Add connections
    network.new_connection("Alice", ["Bob", "Charlie", "Diana"])
    network.new_connection("Bob", ["Alice", "Diana", "Evan"])
    network.new_connection("Charlie", ["Alice", "Frank", "Grace"])
    network.new_connection("Diana", ["Alice", "Bob", "Evan", "Hannah"])
    network.new_connection("Evan", ["Bob", "Diana"])
    network.new_connection("Frank", ["Charlie", "Grace"])
    network.new_connection("Grace", ["Charlie", "Frank", "Hannah"])
    network.new_connection("Hannah", ["Diana", "Grace"])
    network.new_connection("Spokane Volleyball", "Evan")
    network.new_connection("Target", ["Alice", "Grace", "Charlie"])

    print("\nCreate Social Network:\n")
    print(network)

    print("\nTraverse the Network via BFS")
    print(f"\n  Start with Grace:\n  {network.bfs("Grace")}")
    print(f"\n  Start with Spokane Volleyball:\n  {network.bfs("Spokane Volleyball")}")

if __name__ == "__main__":
    main()
