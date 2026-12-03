from collections import deque


class SocialEntity:
    def __init__(
        self,
        name,
        classification,
    ) -> None:
        self.name = name
        if self.valid_classification(classification):
            self.classification = classification
        else:
            self.classification = "Unknown"
        self.connections = []  # will hold adjacent nodes

    def add_connection(self, name) -> bool:
        """Return true if the connection was added, false if a connection
        already existed"""
        if name not in self.connections:
            self.connections.append(name)
            return True
        return False

    def valid_classification(self, classification: str) -> bool:
        valid_classifications = ["Person", "Business", "Group"]
        return True if classification in valid_classifications else False


class SocialNetwork:
    def __init__(self) -> None:
        # functions as an adjacency list
        self.entity_map: dict[str, SocialEntity] = {}

    def add_entity(self, name: str, classification: str) -> bool:
        if name in self.entity_map:
            print("Entity exists.")
            return False

        entity = SocialEntity(name, classification)
        self.entity_map[name] = entity
        return True

    def _add_connection_list(self, entity_name: str, connections: list):
        if entity_name not in self.entity_map:
            print(f"Entity {entity_name} does not exist")
            return

        for connect in connections:
            if connect not in self.entity_map:
                print(f"The provided entity does not exist: {connect}")
                continue
            self.entity_map[entity_name].add_connection(connect)
            self.entity_map[connect].add_connection(entity_name)

    def _add_connection(self, entity_name: str, connection_name: str):
        if entity_name not in self.entity_map or connection_name not in self.entity_map:
            print("One of the provided entities does not exist")
        self.entity_map[entity_name].add_connection(connection_name)
        self.entity_map[connection_name].add_connection(entity_name)

    def new_connection(self, entity_name: str, connections: str | list):
        if isinstance(connections, str):
            self._add_connection(entity_name, connections)
        elif isinstance(connections, list):
            self._add_connection_list(entity_name, connections)

    def bfs(self, start: str | SocialEntity):
        # determine type of start
        if isinstance(start, SocialEntity):
            start = start.name  # pull only the name

        # handle bad/missing start node
        if start not in self.entity_map:
            print(f"Entity '{start}' was not found")
            return None

        discovered = []
        to_visit = deque()

        discovered.append(start)
        to_visit.append(start)

        while len(to_visit) > 0:
            current_vector: str = to_visit.popleft()  # get next vertex

            # need to look at each entity's connections attribute
            for adjacent in self.entity_map[current_vector].connections:
                if adjacent not in discovered:
                    discovered.append(adjacent)
                    to_visit.append(adjacent)

        return discovered

    def __str__(self):
        s = ""
        for k, v in self.entity_map.items():
            s = s + f"{k} [{v.classification}]: {', '.join(v.connections)}\n"
        return s
