import networkx as nx
import random
from grafdata import get_graf_data


def main():
       nodes, edges = get_graf_data()
       G = nx.Graph()
       G.add_nodes_from(nodes)
       for edge in edges:
            #G.add_edge(edge[0], edge[1], weight=1)
            #G.add_edge(edge[0], edge[1], weight=hash(edge[0]+edge[1])%9+1)
            #G.add_edge(edge[0], edge[1], weight=random.randint(1,10))
            G.add_edge(edge[0], edge[1], weight=random.randint(1,10) if edge[1] != 'Kurfurstendamm' else 100)

       station1 = "Wittenau"
       station2 = "Krumme Lanke"

       shortest_path = nx.shortest_path(G, station1, station2, weight="weight")
       shortest_path_len = nx.shortest_path_length(G, station1, station2, weight="weight")
       print(f"Найкоротший шлях у зваженому графі з ноди {station1} до ноди {station2}): ", shortest_path)
       print(f"Довжина шляху: {shortest_path_len}")



if __name__ == "__main__":
    main()