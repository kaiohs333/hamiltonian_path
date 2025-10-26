"""
Implementação do Algoritmo para Caminho Hamiltoniano em Python.
Utiliza a técnica de Backtracking para determinar se um Caminho Hamiltoniano existe em um grafo
e, em caso afirmativo, encontrá-lo.
"""
from typing import List, Optional

class Grafo:
    """
    Representação de um grafo usando lista de adjacência.
    """
    def __init__(self, num_vertices: int):
        self.V = num_vertices
        # Lista de adjacência. Onde adj[i] contém todos os vértices adjacentes a i
        self.adj = [[] for _ in range(num_vertices)]

    def adicionar_aresta(self, u: int, v: int, orientado: bool = False):
        """Adiciona uma aresta ao grafo."""
        self.adj[u].append(v)
        if not orientado:
            self.adj[v].append(u)

def encontrar_caminho_hamiltoniano(grafo: Grafo) -> Optional[List[int]]:
    """
    Função principal que inicia a busca pelo Caminho Hamiltoniano.
    """
    # Inicializa o caminho com -1 (indicando vértices não visitados)
    path = [-1] * grafo.V
    
    # O vértice 0 será o ponto de partida.
    for start_node in range(grafo.V):
        path[0] = start_node
        if _resolver_caminho_hamiltoniano(grafo, path, 1):
            return path
        # Se não encontrou a partir de start_node, reseta o caminho para a próxima tentativa
        path = [-1] * grafo.V
    
    return None

def _resolver_caminho_hamiltoniano(grafo: Grafo, path: List[int], pos: int) -> bool:
    """
    Função recursiva de Backtracking para encontrar o Caminho Hamiltoniano.
    
    :param grafo: O objeto Grafo.
    :param path: A lista que armazena o caminho Hamiltoniano atual.
    :param pos: A posição atual a ser preenchida no caminho (índice em 'path').
    :return: True se um Caminho Hamiltoniano for encontrado, False caso contrário.
    """
    # Caso base: Se todos os vértices foram incluídos no caminho
    if pos == grafo.V:
        return True

    # Tenta diferentes vértices como próximos na posição 'pos'
    u = path[pos - 1] # Vértice anterior no caminho
    
    # Itera sobre todos os vizinhos 'v' do vértice anterior 'u'
    for v in grafo.adj[u]:
        if _eh_seguro(v, path, pos):
            path[pos] = v

            if _resolver_caminho_hamiltoniano(grafo, path, pos + 1):
                return True

            # Backtracking: Remove o vértice se o caminho não levar a uma solução
            path[pos] = -1

    return False

def _eh_seguro(v: int, path: List[int], pos: int) -> bool:
    """
    Verifica se o vértice 'v' pode ser adicionado à posição 'pos' no caminho.
    
    :param v: O vértice a ser verificado.
    :param path: O caminho atual.
    :param pos: A posição atual no caminho.
    :return: True se for seguro (o vértice ainda não está no caminho), False caso contrário.
    """
    # Verifica se o vértice 'v' já foi incluído no caminho
    # A verificação é feita apenas nos 'pos' primeiros elementos do array 'path'
    for i in range(pos):
        if path[i] == v:
            return False
        
    return True

# --- Exemplos de Uso ---
def exemplo_uso():
    print("--- Testes de Caminho Hamiltoniano ---")
    
    # Exemplo 1: Grafo com Caminho Hamiltoniano (Caminho simples de 4 vértices)
    g1 = Grafo(4)
    g1.adicionar_aresta(0, 1)
    g1.adicionar_aresta(1, 2)
    g1.adicionar_aresta(2, 3)
    g1.adicionar_aresta(3, 0) 

    caminho1 = encontrar_caminho_hamiltoniano(g1)
    print(f"Grafo 1 (4 vértices): Caminho Hamiltoniano encontrado: {caminho1}") # Esperado: [0, 1, 2, 3] ou similar

    # Exemplo 2: Grafo sem Caminho Hamiltoniano (Grafo bipartido com 3 e 2 vértices)
    g2 = Grafo(5)
    g2.adicionar_aresta(0, 2)
    g2.adicionar_aresta(0, 3)
    g2.adicionar_aresta(1, 2)
    g2.adicionar_aresta(1, 4)
    g2.adicionar_aresta(3, 4)

    caminho2 = encontrar_caminho_hamiltoniano(g2)
    print(f"Grafo 2 (5 vértices): Caminho Hamiltoniano encontrado: {caminho2}") # Esperado: None

    # Exemplo 3: Grafo para visualização ( este é o view.py)
    # Caminho: 0-1-3-4-2.
    g_visual = Grafo(5)
    g_visual.adicionar_aresta(0, 1)
    g_visual.adicionar_aresta(0, 3)
    g_visual.adicionar_aresta(1, 2)
    g_visual.adicionar_aresta(1, 3)
    g_visual.adicionar_aresta(2, 4)
    g_visual.adicionar_aresta(3, 4)
    
    caminho_visual = encontrar_caminho_hamiltoniano(g_visual)
    print(f"Grafo Visual (5 vértices): Caminho Hamiltoniano encontrado: {caminho_visual}")
    
    if caminho_visual:
        print("\nGrafo para visualização e caminho encontrado:")
        print(f"Vértices: {g_visual.V}")
        print(f"Arestas: {[(u, v) for u in range(g_visual.V) for v in g_visual.adj[u] if u < v]}")
        print(f"Caminho: {caminho_visual}")
    
    # Salvar o grafo e o caminho para uso no view.py
    # O main.py deve ser capaz de ser executado independentemente, mas para o view.py, 
    # é melhor ter uma função que retorne o grafo e o caminho para importação.
    return g_visual, caminho_visual

if __name__ == "__main__":
    exemplo_uso()
