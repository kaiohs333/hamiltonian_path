"""
Implementação da visualização do Caminho Hamiltoniano usando NetworkX e Matplotlib.
"""
import networkx as nx
import matplotlib.pyplot as plt
from typing import List, Optional, Tuple

# Importa as classes e funções necessárias do main.py
# Assumimos que main.py está no mesmo diretório
from main import Grafo, encontrar_caminho_hamiltoniano

def visualizar_caminho_hamiltoniano(grafo: Grafo, caminho: Optional[List[int]], filename: str = "assets/caminho_hamiltoniano.png"):
    """
    Desenha o grafo e destaca o Caminho Hamiltoniano (se encontrado).
    
    :param grafo: O objeto Grafo.
    :param caminho: A lista de vértices que compõem o Caminho Hamiltoniano, ou None.
    :param filename: O nome do arquivo para salvar a imagem.
    """
    # 1. Criar o objeto NetworkX Graph
    G = nx.Graph()
    G.add_nodes_from(range(grafo.V))
    
    # Adicionar arestas
    arestas_grafo = []
    for u in range(grafo.V):
        for v in grafo.adj[u]:
            # Adiciona apenas uma vez para grafos não-orientados
            if u < v:
                arestas_grafo.append((u, v))
                
    G.add_edges_from(arestas_grafo)

    # 2. Definir a posição dos nós (layout)
    pos = nx.spring_layout(G, seed=42) # Para layout consistente

    # 3. Desenhar o grafo original
    plt.figure(figsize=(10, 7))
    
    # Desenhar todos os nós
    nx.draw_networkx_nodes(G, pos, node_color='lightblue', node_size=1000, alpha=0.9)
    
    # Desenhar todas as arestas (em cinza claro, como fundo)
    nx.draw_networkx_edges(G, pos, edgelist=arestas_grafo, edge_color='gray', style='dashed', alpha=0.5)
    
    # Desenhar rótulos dos nós
    node_labels = {i: str(i) for i in range(grafo.V)}
    nx.draw_networkx_labels(G, pos, labels=node_labels, font_size=14, font_weight='bold')

    # 4. Destaque o Caminho Hamiltoniano (se existir)
    if caminho:
        arestas_caminho = []
        for i in range(len(caminho) - 1):
            # Arestas no caminho
            u, v = caminho[i], caminho[i+1]
            # NetworkX espera a tupla (menor, maior) para grafos não-orientados,
            # mas para destacar, podemos usar a ordem do caminho.
            arestas_caminho.append((u, v))
        
        # Desenhar as arestas do caminho em destaque (vermelho e sólido)
        nx.draw_networkx_edges(G, pos, edgelist=arestas_caminho, edge_color='red', width=3, style='solid')
        
        plt.title(f"Caminho Hamiltoniano Encontrado: {caminho}", fontsize=16)
    else:
        plt.title("Grafo sem Caminho Hamiltoniano", fontsize=16)

    plt.axis('off') # Remover os eixos
    
    # 5. Salvar a imagem
    plt.savefig(filename)
    print(f"Visualização salva em: {filename}")
    
    # Limpa a figura para evitar sobreposição em execuções futuras
    plt.close()

def criar_grafo_exemplo() -> Tuple[Grafo, Optional[List[int]]]:
    """
    Cria o grafo de exemplo e encontra o Caminho Hamiltoniano para visualização.
    """
    # Grafo de exemplo (o mesmo usado no main.py para visualização)
    # Caminho esperado: 0-1-3-4-2.
    g_visual = Grafo(5)
    g_visual.adicionar_aresta(0, 1)
    g_visual.adicionar_aresta(0, 3)
    g_visual.adicionar_aresta(1, 2)
    g_visual.adicionar_aresta(1, 3)
    g_visual.adicionar_aresta(2, 4)
    g_visual.adicionar_aresta(3, 4)
    
    # O main.py tem a função encontrar_caminho_hamiltoniano
    caminho = encontrar_caminho_hamiltoniano(g_visual)
    
    return g_visual, caminho

if __name__ == "__main__":
    # Garante que o diretório 'assets' existe
    import os
    if not os.path.exists("assets"):
        os.makedirs("assets")
        
    grafo_exemplo, caminho_encontrado = criar_grafo_exemplo()
    visualizar_caminho_hamiltoniano(grafo_exemplo, caminho_encontrado)
