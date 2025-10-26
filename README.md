# Implementação do Algoritmo para Caminho Hamiltoniano

## Descrição do Projeto

Este projeto implementa o algoritmo de **Backtracking** (Retrocesso) para encontrar um **Caminho Hamiltoniano** em um grafo não-orientado. Um Caminho Hamiltoniano é um caminho que visita cada vértice do grafo exatamente uma vez.

A implementação principal está no arquivo `main.py`, que define a estrutura de dados para o grafo e as funções recursivas de Backtracking. O arquivo `view.py` é um ponto extra opcional que utiliza as bibliotecas `NetworkX` e `Matplotlib` para visualizar o grafo e o caminho encontrado.

### Lógica do Algoritmo (main.py - Linha a Linha)

O algoritmo utiliza uma abordagem recursiva de Backtracking, que explora exaustivamente as possibilidades de caminhos, "voltando atrás" (backtracking) sempre que uma escolha não leva a uma solução válida.

| Linhas | Descrição |
| :--- | :--- |
| **8-21** | **Classe `Grafo`**: Implementa a estrutura de um grafo usando uma lista de adjacência (`self.adj`). O método `adicionar_aresta` cria arestas bidirecionais por padrão (grafo não-orientado). |
| **23-40** | **Função `encontrar_caminho_hamiltoniano`**: Função principal que inicializa o processo. Ela itera sobre todos os vértices (`start_node`) como possíveis pontos de partida para o caminho. Para cada ponto de partida, ela chama a função recursiva `_resolver_caminho_hamiltoniano`. |
| **42-69** | **Função `_resolver_caminho_hamiltoniano`**: A função recursiva de Backtracking. O caso base (linha 52) é atingido quando todos os vértices (`pos == grafo.V`) foram incluídos no caminho, retornando `True`. O loop (linha 59) itera sobre os vizinhos do vértice anterior (`u`) e verifica se o vizinho (`v`) é um candidato seguro (linha 60) para a próxima posição. Se for seguro, ele é adicionado ao caminho e a função se chama recursivamente (linha 63). Se a chamada recursiva falhar, o vértice é removido do caminho (linha 67 - **Backtracking**). |
| **71-86** | **Função `_eh_seguro`**: Verifica se um vértice (`v`) pode ser adicionado à posição atual (`pos`) do caminho. A única condição para um Caminho Hamiltoniano é que o vértice ainda não tenha sido visitado (linha 82-84). A condição de adjacência já é garantida pelo loop na função recursiva. |
| **88-138** | **Função `exemplo_uso` e `if __name__ == "__main__"`**: Contém exemplos de uso da classe `Grafo` e da função principal, testando grafos com e sem Caminho Hamiltoniano e um grafo específico para a visualização. |

## Como Executar o Projeto

Para rodar o projeto em seu ambiente local, siga os passos abaixo:

### 1. Pré-requisitos
Certifique-se de ter o Python3 instalado.

### 2. Instalação de Dependências
O projeto requer as bibliotecas `networkx` e `matplotlib` para a funcionalidade de visualização (Ponto Extra). Instale-as usando o arquivo `requirements.txt`:

```bash
pip3 install -r requirements.txt
```

### 3. Execução do Algoritmo
Para executar o algoritmo e ver os testes de exemplo, navegue até a pasta do projeto e execute o `main.py`:

```bash
cd hamiltonian_path
python3 main.py
```
O output mostrará o Caminho Hamiltoniano encontrado para os grafos de teste, ou `None` caso não exista.

### 4. Execução da Visualização (Ponto Extra)
Para gerar a visualização do grafo de exemplo e o caminho encontrado, navegue até a pasta do projeto e execute o `view.py`:

```bash
cd hamiltonian_path
python3 view.py
```
Este comando irá gerar o arquivo de imagem `assets/caminho_hamiltoniano.png`.

## Relatório Técnico

### Análise da Complexidade Computacional

#### Classes P, NP, NP-Completo e NP-Difícil

O **Problema do Caminho Hamiltoniano (PCH)**, na sua forma de decisão (determinar se um Caminho Hamiltoniano existe em um dado grafo $G$), é um problema clássico de complexidade computacional.

1.  **Enquadramento nas Classes de Complexidade:**
    O PCH é classificado como **NP-Completo** [1].

2.  **Justificativa:**
    *   **NP (Tempo Polinomial Não-Determinístico):** O PCH pertence à classe **NP**. Isso significa que, dada uma solução candidata (uma sequência de vértices), é possível verificar em tempo polinomial se essa sequência constitui um Caminho Hamiltoniano válido. A verificação exige apenas checar se a sequência visita cada vértice exatamente uma vez e se existe uma aresta entre vértices consecutivos, o que pode ser feito em tempo $O(V)$, onde $V$ é o número de vértices [1].
    *   **NP-Completo:** Para ser NP-Completo, o problema deve estar em NP e ser NP-Difícil (NP-Hard). Um problema é NP-Difícil se todo problema em NP puder ser reduzido a ele em tempo polinomial. O PCH é provado ser NP-Difícil por redução polinomial a partir do Problema do Ciclo Hamiltoniano, que é um problema conhecido por ser NP-Completo.
    *   **Relação com o Problema do Caixeiro Viajante (PCV):** O PCV é um problema de otimização (encontrar o caminho de custo mínimo que visita todos os vértices) e é classificado como **NP-Difícil** [2]. O PCH pode ser visto como um caso especial de PCV onde o custo das arestas é 1 e se pergunta se existe um ciclo (ou caminho) de custo $V$ (ou $V-1$). A complexidade do PCH é intrinsecamente ligada à do PCV, sendo ambos problemas que, até o momento, não possuem algoritmos de solução conhecidos que rodem em tempo polinomial.

#### Análise da Complexidade Assintótica de Tempo

O algoritmo implementado para encontrar o Caminho Hamiltoniano utiliza a técnica de **Backtracking** (Retrocesso).

1.  **Complexidade Temporal do Algoritmo (Pior Caso):**
    A complexidade temporal do algoritmo de Backtracking para o PCH é, no pior caso, **$O(V!)$**, onde $V$ é o número de vértices [3].

2.  **Determinação da Complexidade:**
    A complexidade é determinada pela **contagem de operações** no pior cenário. O algoritmo de Backtracking explora todas as possíveis permutações de vértices até encontrar um Caminho Hamiltoniano ou esgotar as possibilidades.
    *   Em um grafo completo ($K_V$), o algoritmo pode, teoricamente, explorar todas as $V!$ permutações de vértices antes de determinar se um caminho existe.
    *   Para cada passo da recursão (posição $pos$ no caminho), o algoritmo itera sobre os vizinhos do vértice anterior. No pior caso, o número de vizinhos a serem explorados é $O(V)$.
    *   A verificação de segurança (`_eh_seguro`) verifica se o vértice já está no caminho, o que leva $O(V)$ tempo.
    *   Como o algoritmo tem profundidade $V$, e em cada nível pode haver $V$ ramificações, a árvore de busca pode crescer até $O(V!)$ nós no pior caso (quando o grafo é denso, mas não tem um caminho, ou o caminho é encontrado por último).

#### Aplicação do Teorema Mestre

1.  **Verificação de Aplicabilidade:**
    **Não é possível** aplicar o Teorema Mestre diretamente ao algoritmo de Backtracking para o PCH.

2.  **Justificativa:**
    O Teorema Mestre é uma ferramenta para resolver relações de recorrência da forma $T(n) = aT(n/b) + f(n)$, que tipicamente surgem em algoritmos de **Divisão e Conquista** (Divide and Conquer), onde um problema de tamanho $n$ é dividido em $a$ subproblemas de tamanho $n/b$, e $f(n)$ é o custo da divisão e combinação.
    *   O algoritmo de Backtracking para o PCH não segue o paradigma de Divisão e Conquista. A relação de recorrência para o PCH é mais complexa, dependendo da estrutura do grafo. Em um cenário simplificado, a recorrência se assemelha a $T(V) = \sum_{i=1}^{V-1} T(V-i)$, ou mais precisamente, $T(V) \le V \cdot T(V-1)$, que é uma recorrência que leva a $O(V!)$ e não se encaixa no formato $T(n) = aT(n/b) + f(n)$ [4].

#### Análise dos Casos de Complexidade

O desempenho do algoritmo de Backtracking para o PCH varia drasticamente dependendo da estrutura do grafo e da ordem em que os vértices são explorados.

| Caso de Complexidade | Descrição | Complexidade Assintótica | Impacto no Desempenho |
| :--- | :--- | :--- | :--- |
| **Pior Caso** | O grafo não possui Caminho Hamiltoniano, ou o único caminho é encontrado por último. O algoritmo é forçado a explorar a maior parte ou toda a árvore de busca de permutações. | $O(V!)$ | O desempenho é exponencial, tornando-se impraticável para grafos com mais de 20 vértices. |
| **Melhor Caso** | O grafo possui um Caminho Hamiltoniano, e o algoritmo o encontra logo nas primeiras tentativas (por exemplo, se o grafo for um caminho simples e o vértice inicial for bem escolhido). | $O(V)$ (ou $O(V^2)$) | O desempenho é quase linear. A complexidade é dominada pelo tempo necessário para construir o caminho de $V$ vértices e as verificações de adjacência em cada passo. |
| **Caso Médio** | O desempenho depende da densidade do grafo e da distribuição das arestas. | Geralmente exponencial, mas menor que $O(V!)$. | É difícil de analisar formalmente. O desempenho prático é melhor que o pior caso, pois o Backtracking "poda" (prunes) a árvore de busca mais cedo. |

**Impacto no Desempenho:**
A principal diferença é a **poda** (pruning) da árvore de busca.
*   No **pior caso**, a poda é mínima, e o algoritmo se comporta como uma busca exaustiva, resultando em tempo fatorial.
*   No **melhor caso**, a poda é máxima, pois a solução é encontrada rapidamente, resultando em um tempo próximo do linear.
*   O algoritmo de Backtracking é uma melhoria significativa em relação à força bruta pura (que sempre verifica $V!$ permutações), pois ele para de explorar um caminho parcial assim que uma violação é detectada (o vértice já foi visitado ou não há aresta), economizando tempo de forma significativa no caso médio.

## Ponto Extra: Visualização do Caminho Hamiltoniano

A visualização do grafo e do Caminho Hamiltoniano foi implementada no arquivo `view.py` utilizando as bibliotecas **NetworkX** e **Matplotlib**.

O `view.py` importa a lógica do `main.py` para criar um grafo de exemplo e encontrar o Caminho Hamiltoniano. Em seguida, ele desenha o grafo, destacando o caminho encontrado (se houver) com arestas em **vermelho e sólidas**, enquanto as arestas do grafo original são mostradas em cinza tracejado.

### Grafo Visualizado

O grafo de exemplo utilizado é um grafo não-orientado de 5 vértices (0 a 4) e arestas: (0, 1), (0, 3), (1, 2), (1, 3), (2, 4), (3, 4).

O Caminho Hamiltoniano encontrado pelo algoritmo é: `[0, 1, 2, 4, 3]`.

![Visualização do Caminho Hamiltoniano](assets/caminho_hamiltoniano.png)

## Referências

[1] Wikipedia. Problema do caminho hamiltoniano. Disponível em: [https://pt.wikipedia.org/wiki/Problema_do_caminho_hamiltoniano](https://pt.wikipedia.org/wiki/Problema_do_caminho_hamiltoniano)
[2] GeeksforGeeks. Proof that Hamiltonian Path is NP-Complete. Disponível em: [https://www.geeksforgeeks.org/theory-of-computation/proof-hamiltonian-path-np-complete/](https://www.geeksforgeeks.org/theory-of-computation/proof-hamiltonian-path-np-complete/)
[3] InterviewBit. Hamiltonian Path Problem. Disponível em: [https://www.interviewbit.com/blog/hamiltonian-path-problem/](https://www.interviewbit.com/blog/hamiltonian-path-problem/)
[4] GeeksforGeeks. Master Theorem for Divide and Conquer. Disponível em: [https://www.geeksforgeeks.org/master-theorem-for-divide-and-conquer/](https://www.geeksforgeeks.org/master-theorem-for-divide-and-conquer/)
