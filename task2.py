import networkx as nx
import matplotlib.pyplot as plt
from grafdata import get_graf_data

def main():
       nodes, edges = get_graf_data()
       G = nx.Graph()
       G.add_nodes_from(nodes)
       G.add_edges_from(edges)

       dfs_tree = nx.dfs_tree(G, source='Alexanderplatz')
       print("DFS: ", list(dfs_tree.edges())[1:10])
       bfs_tree = nx.bfs_tree(G, source='Alexanderplatz')
       print("BFS: ", list(bfs_tree.edges())[1:10])


if __name__ == "__main__":
    main()