from dataclasses import dataclass, field
from typing import List, Set, Dict, Tuple, Optional, FrozenSet

@dataclass(frozen=True)
class Estado:
    no_atual: str
    clientes_visitados: FrozenSet[str]
    
    def __repr__(self):
        return f"Estado(no={self.no_atual}, visitados={set(self.clientes_visitados)})"

    def __lt__(self, outro):
        # Necessário para fila de prioridade
        return self.no_atual < outro.no_atual

class Grafo:
    def __init__(self):
        self.adj: Dict[str, Dict[str, float]] = {}
        self.clientes: Set[str] = set()
        self.deposito: str = ""

    def adicionar_aresta(self, u: str, v: str, peso: float):
        if u not in self.adj: self.adj[u] = {}
        if v not in self.adj: self.adj[v] = {}
        self.adj[u][v] = peso
        self.adj[v][u] = peso  # Assumindo grafo não direcionado

    def definir_clientes(self, clientes: List[str]):
        self.clientes = set(clientes)

    def definir_deposito(self, deposito: str):
        self.deposito = deposito

    def obter_vizinhos(self, u: str) -> Dict[str, float]:
        return self.adj.get(u, {})

    def eh_objetivo(self, estado: Estado) -> bool:
        return self.clientes.issubset(estado.clientes_visitados)

    def obter_estado_inicial(self) -> Estado:
        return Estado(no_atual=self.deposito, clientes_visitados=frozenset())

    def obter_todos_nos(self) -> List[str]:
        return list(self.adj.keys())
