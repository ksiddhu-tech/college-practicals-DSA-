import heapq
from itertools import permutations


class PizzaDelivery:
    def __init__(self):
        self.graph = {
            'Shop': {'A': 4, 'B': 2},
            'A': {'Shop': 4, 'B': 1, 'C': 5},
            'B': {'Shop': 2, 'A': 1, 'C': 8, 'D': 10},
            'C': {'A': 5, 'B': 8, 'D': 2, 'E': 6},
            'D': {'B': 10, 'C': 2, 'E': 3},
            'E': {'C': 6, 'D': 3}
        }

    def dijkstra(self, start):
        dist = {node: float('inf') for node in self.graph}
        dist[start] = 0

        pq = [(0, start)]

        while pq:
            d, u = heapq.heappop(pq)

            if d > dist[u]:
                continue

            for v, w in self.graph[u].items():
                if d + w < dist[v]:
                    dist[v] = d + w
                    heapq.heappush(pq, (dist[v], v))

        return dist

    def deliver(self, customers):
        nodes = ['Shop'] + customers

        distances = {n: self.dijkstra(n) for n in nodes}

        best_time = float('inf')
        best_route = None

        for order in permutations(customers):
            route = ('Shop',) + order

            total = sum(
                distances[a][b]
                for a, b in zip(route, route[1:])
            )

            if total < best_time:
                best_time = total
                best_route = route

        print("Optimal Delivery Route:", " -> ".join(best_route))

        print("\nDelivery Details:")
        for a, b in zip(best_route, best_route[1:]):
            print(f"{a} to {b}: {distances[a][b]} minutes")

        print("\nMinimum Total Delivery Time =", best_time, "minutes")


system = PizzaDelivery()
system.deliver(['A', 'C', 'D', 'E'])