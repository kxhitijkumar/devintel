import networkx as nx

def build_call_graph(symbols: list):
    G = nx.DiGraph()
    for s in symbols:
        G.add_node(s['name'], **s)
        for call in s.get('calls', []):
            G.add_edge(s['name'], call)
    return G