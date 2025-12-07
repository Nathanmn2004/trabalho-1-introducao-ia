import time
import random
from typing import List, Dict, Any
from models import Grafo
from search_strategies import busca_gulosa, busca_hibrida

class ExecutorExperimentos:
    def __init__(self):
        self.resultados = []

    def gerar_grafo_aleatorio(self, num_nos: int, num_clientes: int, prob_aresta: float = 0.3) -> Grafo:
        g = Grafo()
        nos = [f"N{i}" for i in range(num_nos)]
        
        # Garantir conectividade (caminho simples N0->N1->...->Nn)
        for i in range(num_nos - 1):
            g.adicionar_aresta(nos[i], nos[i+1], random.randint(1, 100))
            
        # Adicionar arestas aleatórias
        for i in range(num_nos):
            for j in range(i + 2, num_nos):
                if random.random() < prob_aresta:
                    g.adicionar_aresta(nos[i], nos[j], random.randint(1, 100))
                    
        # Selecionar clientes
        clientes = random.sample(nos[1:], num_clientes) # Excluir N0 (depósito)
        g.definir_clientes(clientes)
        g.definir_deposito(nos[0])
        
        return g

    def executar_experimento_unico(self, nome: str, grafo: Grafo):
        print(f"--- Executando Experimento: {nome} ---")
        print(f"Nós: {len(grafo.obter_todos_nos())}, Clientes: {len(grafo.clientes)}")
        
        # Executar Gulosa
        inicio = time.time()
        caminho_g, custo_g, nos_g, prof_g = busca_gulosa(grafo)
        tempo_g = time.time() - inicio
        
        print(f"Gulosa: Custo={custo_g}, Nós={nos_g}, Tempo={tempo_g:.4f}s")
        
        # Executar Híbrida
        limite_custo = custo_g * 0.8 if custo_g != float('inf') else 50
        
        inicio = time.time()
        caminho_h, custo_h, nos_h, prof_h = busca_hibrida(grafo, limite_custo)
        tempo_h = time.time() - inicio
        
        print(f"Híbrida: Custo={custo_h}, Nós={nos_h}, Tempo={tempo_h:.4f}s")
        
        self.resultados.append({
            "experimento": nome,
            "gulosa": {"custo": custo_g, "nos": nos_g, "tempo": tempo_g},
            "hibrida": {"custo": custo_h, "nos": nos_h, "tempo": tempo_h}
        })
        print("-" * 30)

    def imprimir_resumo(self):
        print("\n=== Resumo Final ===")
        print(f"{'Experimento':<20} | {'Estratégia':<10} | {'Custo':<10} | {'Nós':<10} | {'Tempo (s)':<10}")
        print("-" * 70)
        
        for res in self.resultados:
            nome = res["experimento"]
            g = res["gulosa"]
            h = res["hibrida"]
            
            print(f"{nome:<20} | {'Gulosa':<10} | {g['custo']:<10} | {g['nos']:<10} | {g['tempo']:<10.4f}")
            print(f"{'':<20} | {'Híbrida':<10} | {h['custo']:<10} | {h['nos']:<10} | {h['tempo']:<10.4f}")
            print("-" * 70)



    def executar_todos(self):
        # Grafo Pequeno
        g_pequeno = self.gerar_grafo_aleatorio(8, 3, 0.4)
        self.executar_experimento_unico("Pequeno (8 nós)", g_pequeno)
        
        
        self.imprimir_resumo()
