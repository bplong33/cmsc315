# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?

Graphs and the various traversal methods associated with them are new to me. In this assignment in particular, Breadth-First Search was definitely a new concept. It was very interesting learning how this data type works. I have encountered coding challenges in the past that have stumped me because I didn't understand graphs as a data type. Getting some hands-on experience with them has been very helpful!

2. What challenges did you encounter, and how did you overcome them?

When I was initially writing the BFS method, I was attempting to add the current node in the loop to discover when it is visited, and then later in the loop would add the adjacent nodes to the queue. In both locations, I had to check if the node was in the discovered list. This means each of those checks would need to iterate through potentially all indices in the discovered list to check for the node before adding. While my first implementation worked, it was less efficient, especially when traversing large graphs. I checked back to the example provided in the textbook, and noticed that they clarify that the node is added to the discovered list when it is first *encountered*, not when it is *visited*. Instead, I changed the code so that, for each adjacent node, if the node has not been discovered, it is added to discovered *and* the queue to be visited later.

3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

Breadth-First Search visits the starting node, then all nodes nodes that are 1 step away, than all nodes that are 2 steps away, and so on. The nodes that are the furthest from the start are visited last. In Depth-First Search, a path from the start node is picked and it is followed to the ends of the paths available through that node. If the DFS traversal happens to start down the path that ends the furthest from the start node, then that node with the greatest distance may be visited earlier on in the search.
