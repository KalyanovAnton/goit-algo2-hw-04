
import networkx as nx

def build_logistics_graph():
    G = nx.DiGraph()
    edges = [
        ("Термінал 1", "Склад 1", 25), ("Термінал 1", "Склад 2", 20), ("Термінал 1", "Склад 3", 15),
        ("Термінал 2", "Склад 3", 15), ("Термінал 2", "Склад 4", 30), ("Термінал 2", "Склад 2", 10),
        ("Склад 1", "Магазин 1", 15), ("Склад 1", "Магазин 2", 10), ("Склад 1", "Магазин 3", 20),
        ("Склад 2", "Магазин 4", 15), ("Склад 2", "Магазин 5", 10), ("Склад 2", "Магазин 6", 25),
        ("Склад 3", "Магазин 7", 20), ("Склад 3", "Магазин 8", 15), ("Склад 3", "Магазин 9", 10),
        ("Склад 4", "Магазин 10", 20), ("Склад 4", "Магазин 11", 10), ("Склад 4", "Магазин 12", 15),
        ("Склад 4", "Магазин 13", 5), ("Склад 4", "Магазин 14", 10)
    ]
    
    for u, v, capacity in edges:
        G.add_edge(u, v, capacity=capacity)
    
    return G

def calculate_max_flow():
    G = build_logistics_graph()
    G.add_edge("SuperSource", "Термінал 1", capacity=float('inf'))
    G.add_edge("SuperSource", "Термінал 2", capacity=float('inf'))
    
    for i in range(1, 15):
        G.add_edge(f"Магазин {i}", "SuperSink", capacity=float('inf'))
    
    flow_value, flow_dict = nx.maximum_flow(G, "SuperSource", "SuperSink", flow_func=nx.algorithms.flow.edmonds_karp)
    return flow_value, flow_dict

total_flow, flow_details = calculate_max_flow()

print(f"Загальний максимальний потік: {total_flow}")
print("-" * 30)
print(f"{'Термінал':<15} | {'Магазин':<12} | {'Потік'}")
for t in ["Термінал 1", "Термінал 2"]:
    for s in flow_details[t]: # Склади
        for m in flow_details[s]: # Магазини
            if m.startswith("Магазин") and flow_details[s][m] > 0:
                print(f"{t:<15} | {m:<12} | {flow_details[s][m]}")