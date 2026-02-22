"""
Floresta de Steiner — 6 grupos de terminais
"""

import itertools
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches


# ─────────────────────────────────────────────
# 1. GRAFO BASE (20 nós para acomodar 6 grupos)
# ─────────────────────────────────────────────

def build_graph():
    G = nx.Graph()
    G.add_nodes_from(range(20))

    edges = [
        # cluster superior esquerdo
        (0, 1, 3), (0, 2, 5), (1, 2, 2), (1, 3, 4), (2, 4, 6),
        # cluster superior direito
        (5, 6, 2), (5, 7, 4), (6, 7, 3), (6, 8, 5), (7, 9, 2),
        # cluster central
        (3, 10, 3), (4, 10, 2), (8, 11, 4), (9, 11, 3),
        (10, 11, 5), (10, 12, 4), (11, 13, 3),
        # cluster inferior esquerdo
        (12, 14, 2), (12, 15, 5), (14, 15, 3), (14, 16, 4),
        # cluster inferior direito
        (13, 17, 2), (13, 18, 4), (17, 18, 3), (17, 19, 5),
        # pontes entre clusters
        (2, 5, 7),  (3, 6, 6),  (4, 9, 5),
        (15, 16, 2),(16, 19, 6),(18, 19, 2),
        (1, 10, 8), (8, 13, 7), (12, 17, 6),
    ]
    for u, v, w in edges:
        G.add_edge(u, v, weight=w)
    return G


# ─────────────────────────────────────────────
# 2. SEIS GRUPOS DE TERMINAIS
# ─────────────────────────────────────────────

TERMINAL_GROUPS = [
    [0, 2, 7],        # Grupo A
    [3, 6, 13],       # Grupo B
    [1, 11, 19],      # Grupo C
    [4, 14, 17],      # Grupo D
    [5, 10, 16],      # Grupo E
    [8, 15, 18],      # Grupo F
]

GROUP_COLORS = [
    '#e74c3c',  # A vermelho
    '#2980b9',  # B azul
    '#27ae60',  # C verde
    '#8e44ad',  # D roxo
    '#e67e22',  # E laranja
    '#16a085',  # F teal
]
GROUP_LABELS = ['Grupo A', 'Grupo B', 'Grupo C',
                'Grupo D', 'Grupo E', 'Grupo F']

EDGE_HIGHLIGHT_COLORS = [
    '#e74c3c', '#2980b9', '#27ae60',
    '#8e44ad', '#e67e22', '#16a085',
]


# ─────────────────────────────────────────────
# 3. HEURÍSTICA SPH
# ─────────────────────────────────────────────

def steiner_tree_heuristic(G, terminals):
    metric_edges = []
    paths = {}
    for u, v in itertools.combinations(terminals, 2):
        try:
            path = nx.shortest_path(G, u, v, weight='weight')
            cost = nx.shortest_path_length(G, u, v, weight='weight')
            metric_edges.append((u, v, cost))
            paths[(u, v)] = path
            paths[(v, u)] = list(reversed(path))
        except nx.NetworkXNoPath:
            pass

    metric_G = nx.Graph()
    metric_G.add_nodes_from(terminals)
    for u, v, w in metric_edges:
        metric_G.add_edge(u, v, weight=w)

    mst = nx.minimum_spanning_tree(metric_G, weight='weight')

    steiner_edges = set()
    for u, v in mst.edges():
        path = paths.get((u, v), paths.get((v, u), []))
        for i in range(len(path) - 1):
            a, b = path[i], path[i + 1]
            steiner_edges.add((min(a, b), max(a, b)))

    sub = G.edge_subgraph([(a, b) for (a, b) in steiner_edges
                           if G.has_edge(a, b)]).copy()
    return sub


def build_steiner_forest(G, groups):
    forest_edges = {}   # edge -> group_index
    trees = []
    for gi, terminals in enumerate(groups):
        tree = steiner_tree_heuristic(G, terminals)
        trees.append(tree)
        for u, v in tree.edges():
            key = (min(u, v), max(u, v))
            if key not in forest_edges:
                forest_edges[key] = gi
    return forest_edges, trees


# ─────────────────────────────────────────────
# 4. CLI
# ─────────────────────────────────────────────

def print_results(G, trees, forest_edges):
    print("=" * 60)
    print("        FLORESTA DE STEINER — 6 GRUPOS — RESULTADOS")
    print("=" * 60)
    custo_total_grafo = sum(d['weight'] for _, _, d in G.edges(data=True))
    print(f"  Grafo base : {G.number_of_nodes()} nós, "
          f"{G.number_of_edges()} arestas, custo total = {custo_total_grafo}")
    print()

    custo_floresta = 0
    for i, (tree, terminals) in enumerate(zip(trees, TERMINAL_GROUPS)):
        custo = sum(tree[u][v]['weight'] for u, v in tree.edges())
        custo_floresta += custo
        nos_steiner = sorted(set(tree.nodes()) - set(terminals))
        print(f"  [{GROUP_LABELS[i]}]  terminais: {terminals}")
        print(f"    Nós de Steiner : {nos_steiner if nos_steiner else 'nenhum'}")
        arestas = sorted((min(u,v), max(u,v)) for u,v in tree.edges())
        print(f"    Arestas        : {arestas}")
        print(f"    Custo          : {custo}")
        print()

    reducao = round((1 - custo_floresta / custo_total_grafo) * 100, 1)
    print(f"  Custo total da floresta         : {custo_floresta}")
    print(f"  Arestas na floresta             : {len(forest_edges)}")
    print(f"  Redução vs. grafo completo      : {reducao}%")
    print("=" * 60)


# ─────────────────────────────────────────────
# 5. VISUALIZAÇÃO  (3 painéis)
# ─────────────────────────────────────────────

def draw(G, trees, forest_edges):
    pos = nx.spring_layout(G, seed=7, k=2.2)

    # mapa nó → grupo
    node_group = {}
    for gi, terminals in enumerate(TERMINAL_GROUPS):
        for t in terminals:
            node_group[t] = gi

    fig, axes = plt.subplots(1, 3, figsize=(22, 8))
    fig.suptitle("Floresta de Steiner — 6 grupos", fontsize=15, fontweight='bold')

    # ── cores dos nós ──
    def get_node_colors(nodelist):
        colors = []
        for n in nodelist:
            if n in node_group:
                colors.append(GROUP_COLORS[node_group[n]])
            else:
                colors.append('#bdc3c7')
        return colors

    # ── Painel 1: grafo completo ──
    ax = axes[0]
    ax.set_title("Grafo base completo", fontsize=11)
    nx.draw_networkx_edges(G, pos, ax=ax, edge_color='#dfe6e9', width=1.2, alpha=0.7)
    nx.draw_networkx_nodes(G, pos, ax=ax,
                           node_color=get_node_colors(G.nodes()),
                           node_size=550)
    nx.draw_networkx_labels(G, pos, ax=ax, font_size=8,
                            font_color='white', font_weight='bold')
    elabels = {(u, v): d['weight'] for u, v, d in G.edges(data=True)}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=elabels,
                                 ax=ax, font_size=6, label_pos=0.35)
    ax.axis('off')

    # ── Painel 2: grafo base + floresta destacada ──
    ax2 = axes[1]
    ax2.set_title("Grafo base + Floresta destacada", fontsize=11)

    edge_colors = []
    edge_widths = []
    for u, v in G.edges():
        key = (min(u, v), max(u, v))
        if key in forest_edges:
            gi = forest_edges[key]
            edge_colors.append(EDGE_HIGHLIGHT_COLORS[gi])
            edge_widths.append(4.0)
        else:
            edge_colors.append('#dfe6e9')
            edge_widths.append(1.0)

    nx.draw_networkx_edges(G, pos, ax=ax2,
                           edge_color=edge_colors, width=edge_widths, alpha=0.85)
    nx.draw_networkx_nodes(G, pos, ax=ax2,
                           node_color=get_node_colors(G.nodes()),
                           node_size=550)
    nx.draw_networkx_labels(G, pos, ax=ax2, font_size=8,
                            font_color='white', font_weight='bold')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=elabels,
                                 ax=ax2, font_size=6, label_pos=0.35)

    patches = [mpatches.Patch(color=GROUP_COLORS[i], label=GROUP_LABELS[i])
               for i in range(len(TERMINAL_GROUPS))]
    patches.append(mpatches.Patch(color='#bdc3c7', label='Nó de Steiner'))
    ax2.legend(handles=patches, loc='lower left', fontsize=7)
    ax2.axis('off')

    # ── Painel 3: apenas a floresta ──
    ax3 = axes[2]
    ax3.set_title("Floresta de Steiner isolada", fontsize=11)

    forest_graph = nx.Graph()
    for tree in trees:
        forest_graph.add_edges_from(tree.edges(data=True))

    fe_edge_colors = []
    fe_edge_widths = []
    for u, v in forest_graph.edges():
        key = (min(u, v), max(u, v))
        gi = forest_edges.get(key, 0)
        fe_edge_colors.append(EDGE_HIGHLIGHT_COLORS[gi])
        fe_edge_widths.append(3.5)

    forest_node_colors = get_node_colors(forest_graph.nodes())

    nx.draw_networkx_edges(forest_graph, pos, ax=ax3,
                           edge_color=fe_edge_colors, width=fe_edge_widths)
    nx.draw_networkx_nodes(forest_graph, pos, ax=ax3,
                           node_color=forest_node_colors, node_size=600)
    nx.draw_networkx_labels(forest_graph, pos, ax=ax3,
                            font_size=8, font_color='white', font_weight='bold')
    fe_labels = {(u, v): d['weight'] for u, v, d in forest_graph.edges(data=True)}
    nx.draw_networkx_edge_labels(forest_graph, pos, edge_labels=fe_labels,
                                 ax=ax3, font_size=7)

    patches3 = [mpatches.Patch(color=GROUP_COLORS[i], label=GROUP_LABELS[i])
                for i in range(len(TERMINAL_GROUPS))]
    patches3.append(mpatches.Patch(color='#bdc3c7', label='Nó de Steiner'))
    ax3.legend(handles=patches3, loc='lower left', fontsize=7)
    ax3.axis('off')

    plt.tight_layout()
    plt.savefig('steiner_forest_6.png', dpi=150, bbox_inches='tight')
    print("\n  Gráfico salvo em: steiner_forest_6.png")
    plt.show()


# ─────────────────────────────────────────────
# 6. MAIN
# ─────────────────────────────────────────────

if __name__ == '__main__':
    G = build_graph()
    forest_edges, trees = build_steiner_forest(G, TERMINAL_GROUPS)
    print_results(G, trees, forest_edges)
    draw(G, trees, forest_edges)
