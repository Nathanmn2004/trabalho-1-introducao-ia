import heapq
from collections import deque
from typing import List, Tuple, Dict, Optional
from models import Grafo, Estado

# --- Auxiliar: Caminhos Mínimos entre Todos os Pares ---
def calcular_caminhos_minimos_todos_pares(grafo: Grafo) -> Dict[str, Dict[str, float]]:
    """
    Calcula caminhos mínimos entre todos os pares de nós usando Floyd-Warshall ou Dijkstra.
    """
    nos = grafo.obter_todos_nos()
    dist = {u: {v: float('inf') for v in nos} for u in nos}
    
    for u in nos:
        dist[u][u] = 0
        for v, w in grafo.obter_vizinhos(u).items():
            dist[u][v] = w
            
    for k in nos:
        for i in nos:
            for j in nos:
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

# --- Heurística ---
def calcular_heuristica(estado: Estado, grafo: Grafo, matriz_dist: Dict[str, Dict[str, float]]) -> float:
    """
    Heurística: soma das menores distâncias até todos os clientes não visitados.
    """
    nao_visitados = grafo.clientes - estado.clientes_visitados
    if not nao_visitados:
        return 0.0
    
    dist_total = 0.0
    for cliente in nao_visitados:
        dist_total += matriz_dist[estado.no_atual][cliente]
    return dist_total

# --- Busca Gulosa ---
def busca_gulosa(grafo: Grafo) -> Tuple[Optional[List[str]], float, int, int]:
    """
    Retorna: (caminho_de_nos, custo_total, nos_expandidos, profundidade_maxima)
    """
    matriz_dist = calcular_caminhos_minimos_todos_pares(grafo)
    estado_inicial = grafo.obter_estado_inicial()
    
    # Fila de Prioridade: (valor_heuristica, custo_ate_agora, estado, caminho)
    pq = []
    h_init = calcular_heuristica(estado_inicial, grafo, matriz_dist)
    heapq.heappush(pq, (h_init, 0.0, estado_inicial, [estado_inicial.no_atual]))
    
    estados_visitados = set()
    nos_expandidos = 0
    
    while pq:
        h, custo, estado_atual, caminho = heapq.heappop(pq)
        
        if estado_atual in estados_visitados:
            continue
        estados_visitados.add(estado_atual)
        nos_expandidos += 1
        
        if grafo.eh_objetivo(estado_atual):
            return caminho, custo, nos_expandidos, len(caminho)
        
        # Expandir
        for vizinho, peso in grafo.obter_vizinhos(estado_atual.no_atual).items():
            novos_visitados = set(estado_atual.clientes_visitados)
            if vizinho in grafo.clientes:
                novos_visitados.add(vizinho)
            
            novo_estado = Estado(vizinho, frozenset(novos_visitados))
            if novo_estado not in estados_visitados:
                novo_h = calcular_heuristica(novo_estado, grafo, matriz_dist)
                novo_custo = custo + peso
                heapq.heappush(pq, (novo_h, novo_custo, novo_estado, caminho + [vizinho]))
                
    return None, float('inf'), nos_expandidos, 0

# --- Busca Híbrida ---

def busca_hibrida(grafo: Grafo, limite_custo: float) -> Tuple[Optional[List[str]], float, int, int]:
    """
    Fase 1: BFS até custo > limite_custo. Coletar estados.
    Fase 2: Selecionar melhores prefixos.
    Fase 3: DFS a partir desses prefixos.
    """
    estado_inicial = grafo.obter_estado_inicial()
    
    # Fase 1: BFS
    # Fila: (estado, custo, caminho)
    fila = deque([(estado_inicial, 0.0, [estado_inicial.no_atual])])
    
    estados_bfs = [] # Lista de (estado, custo, caminho)
    visitados_bfs = set() 
    visitados_bfs.add(estado_inicial)
    
    nos_expandidos = 0
    
    while fila:
        estado, custo, caminho = fila.popleft()
        
        if custo > limite_custo:
            continue
            
        nos_expandidos += 1
        
        # Verificar objetivo
        if grafo.eh_objetivo(estado):
            return caminho, custo, nos_expandidos, len(caminho)
        
        # Armazenar estado válido para Fase 2
        estados_bfs.append((estado, custo, caminho))
        
        # Expandir
        for vizinho, peso in grafo.obter_vizinhos(estado.no_atual).items():
            novo_custo = custo + peso
            if novo_custo <= limite_custo:
                novos_visitados = set(estado.clientes_visitados)
                if vizinho in grafo.clientes:
                    novos_visitados.add(vizinho)
                novo_estado = Estado(vizinho, frozenset(novos_visitados))
                
                if novo_estado not in visitados_bfs:
                    visitados_bfs.add(novo_estado)
                    fila.append((novo_estado, novo_custo, caminho + [vizinho]))

    # Fase 2: Selecionar prefixos
    # Critério: Maior número de clientes visitados, depois Menor custo
    
    def pontuar_estado(item):
        s, c, p = item
        return len(s.clientes_visitados) * 1000 - c
        
    estados_bfs.sort(key=pontuar_estado, reverse=True)
    melhores_prefixos = estados_bfs[:10] # Pegar top 10
    
    # Fase 3: DFS
    melhor_solucao = None
    custo_minimo = float('inf')
    
    global_visited_dfs: Dict[Estado, float] = {}

    for estado_ini, custo_ini, caminho_ini in melhores_prefixos:
        # Pilha DFS: (estado, custo, caminho)
        pilha = [(estado_ini, custo_ini, caminho_ini)]
        
        while pilha:
            atual, c, p = pilha.pop()
            
            if c >= custo_minimo: # Poda
                continue
            
            # Poda por redundância global
            if atual in global_visited_dfs and global_visited_dfs[atual] <= c:
                continue
            global_visited_dfs[atual] = c
                
            nos_expandidos += 1
            
            if grafo.eh_objetivo(atual):
                if c < custo_minimo:
                    custo_minimo = c
                    melhor_solucao = p
                continue
            
            # Limite de profundidade
            if len(p) > 2 * len(grafo.obter_todos_nos()):
                continue

            for vizinho, peso in grafo.obter_vizinhos(atual.no_atual).items():
                novo_c = c + peso
                if novo_c >= custo_minimo:
                    continue
                    
                novos_visitados = set(atual.clientes_visitados)
                if vizinho in grafo.clientes:
                    novos_visitados.add(vizinho)
                novo_estado = Estado(vizinho, frozenset(novos_visitados))
                
                # Não checamos visited set ao empilhar, mas ao desempilhar (para garantir melhor custo)
                # Otimização: se já temos custo melhor registrado, nem empilha
                if novo_estado in global_visited_dfs and global_visited_dfs[novo_estado] <= novo_c:
                     continue
                     
                pilha.append((novo_estado, novo_c, p + [vizinho]))

    if melhor_solucao:
        return melhor_solucao, custo_minimo, nos_expandidos, len(melhor_solucao)
    
    return None, float('inf'), nos_expandidos, 0
