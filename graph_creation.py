# GRAPH CREATION 
# Based on the code provided by P.Eirinakis, K.Giannakos, D.Tsakoumis, S.Plitsos , G.Koronakos
#
# Create a directed bipartite graph for the dual-gripper setup (w/o using networkx)
# This function interprets the distance matrix as a bipartite graph between:
#       -set_1 : KH (kit holder) nodes, including the starting node 0.0
#       -set_2:  GR (gravity rack) nodes, including the return node 0.0.0
#
#
#
# Node classification is based on the name format:
#       -Nodes with two dot-separated parts --> KH (set_1)
#       -Nodes with three dot-separated parts --> GR (set_2)
#
#
#
# Special edge rules:
#   0.0 --> GR          (all GR nodes except '0.0.0')
#   KH --> 0.0.0        (all KH nodes except '0.0')
#   0.0.0 --> 0.0       (single closing with fixed weight 1)
#   KH <--> GR          (bidirectional edges where distance < 1000000)
#   KH --> KH           (only between 'active_kh_positions', excluding '0.0')
#   GR --> GR           (all GR-->GR edges except those involving '0.0.0')

import random


def create_directed_bipartite_graph(nodes_list, active_kh_positions, large_number=1000000):
    nodes = {}  
    edges = {}

    def add_weight():
        return random.randint(1, large_number)

# Definition of node groups
    set_1 = [node for node in nodes_list if len(str(node).split(".")) == 2 or node == "0.0"]
    set_2 = [node for node in nodes_list if len(str(node).split(".")) == 3 or node == "0.0.0"]


# Add nodes with bipartite attributes
    for node in set_1:
        nodes[node] = {"bipartite": 0}
    for node in set_2:
        nodes[node] = {"bipartite": 1}

# Edges from 0.0 to GR (except 0.0.0)
    for gr in set_2:
        if gr != "0.0.0":
            weight = add_weight()
            if weight < large_number:
                edges[("0.0", gr)] = weight

# Edges from KH --> 0.0.0 (except 0.0)
    for kh in set_1:
        if kh != "0.0":
            weight = add_weight()
            if weight < large_number:
                edges[(kh, "0.0.0")] = weight

#   Return edge 0.0.0-->0.0
    edges[("0.0.0", "0.0")] = 1
    print(f"Return from 0.0.0 to 0.0 confirmed")

# Bidirectional edges between KH and GR
    for kh in set_1:
     for gr in set_2:
         if kh != "0.0" and gr != "0.0.0":
            w_kh_to_gr = add_weight()
            w_gr_to_kh = add_weight()
            if w_kh_to_gr < large_number:
                 edges[(kh, gr)] = w_kh_to_gr
            if w_gr_to_kh < large_number:
                edges[(gr, kh)] = w_gr_to_kh
    print("KH nodes", [n for n in set_1 if n != "0.0"])


# Edges from KH to KH (except 0.0)
    for u in active_kh_positions:
            for v in active_kh_positions:
                if u != v and u != "0.0" and v != "0.0":
                        weight = add_weight()
                        if weight < large_number:
                            edges[(u,v)] = weight

# Edges from GR to GR (except 0.0.0)
    for u in set_2:
        for v in set_2:
            if u != v and u != "0.0.0" and v != "0.0.0":
                weight = add_weight()
                if weight < large_number:
                    edges[(u,v)] = weight
    graph = {"nodes": nodes, "edges": edges}
    return graph, set_1, set_2



### TEST ###
if __name__ == "__main__":
    

    test_nodes = ["0.0", "1.1", "1.2", "1.1.1", "1.1.3", "0.0.0"]
    active_kh = ["1.1", "1.2"]

    graph, set_1, set_2 = create_directed_bipartite_graph(
        nodes_list = test_nodes,
        active_kh_positions = active_kh,
        large_number = 100
    )

    print("set_1:", set_1)
    print("set_2:", set_2)
    print(f"Total nodes: {len(graph['nodes'])}, Total edges: {len(graph['edges'])}")
    print("Edges (u --> v : weight):")
    for (u, v), weight in sorted(graph["edges"].items()):
        print(f" {u} --> {v} : {weight}")



