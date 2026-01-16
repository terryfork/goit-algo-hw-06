import networkx as nx
import matplotlib.pyplot as plt
from grafdata import get_graf_data

def main():
       nodes, edges = get_graf_data()
       G = nx.Graph()
       G.add_nodes_from(nodes)
       G.add_edges_from(edges)

       print(f"Кількість нод у графі: {G.number_of_nodes()}")
       print(f"Кількість ребер у графі: {G.number_of_edges()}")

       n = 5
       print(f"Ноди з найбільшим ступенем центральності (top-{n}):")
       centrality = dict(sorted(nx.degree_centrality(G).items(), key=lambda item: item[1], reverse=True))
       for station, c in centrality.items():
              print(f"{station} : {c}")
              n -= 1
              if n == 0:
                     break

       nx.draw(G, with_labels=True)
       plt.show()


if __name__ == "__main__":
    main()