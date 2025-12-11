# Conclusão dos Testes: Busca Gulosa vs. BFS + DFS (Híbrida)

Com base nos experimentos realizados utilizando o programa de busca, comparamos duas estratégias para resolver a rota de entrega com múltiplos clientes: **Busca Gulosa** e **Busca Híbrida (BFS + DFS)**.

## Resultados Observados

Foram executadas 5 iterações de teste em grafos aleatórios de 10 nós com 3 clientes. Os resultados demonstram um padrão claro de comportamento para cada algoritmo:

| Teste | Estratégia | Custo Total | Nós Expandidos | Observação |
|-------|------------|-------------|----------------|------------|
| 1     | Gulosa     | 166.0       | 5              | Rápida, subótima |
|       | Híbrida    | 165.0       | 112            | Melhora marginal, muito mais custosa (nós) |
| 2     | Gulosa     | 166.0       | 5              | - |
|       | **Híbrida**| **97.0**    | 21             | **Grande melhora de custo (-41%)** |
| 3     | Gulosa     | 231.0       | 7              | - |
|       | Híbrida    | 195.0       | 118            | Melhor custo (-15%) |
| 4     | Gulosa     | 243.0       | 9              | - |
|       | Híbrida    | 211.0       | 100            | Melhor custo (-13%) |
| 5     | Gulosa     | 254.0       | 8              | - |
|       | Híbrida    | 190.0       | 40             | Melhor custo (-25%) |

## Análise Comparativa

### 1. Busca Gulosa
- **Eficiência**: Extremamente eficiente em termos de memória e processamento. O número de nós expandidos foi consistentemente baixo (entre 5 e 9 nós).
- **Qualidade da Solução**: Produziu, em todos os casos, soluções com custo superior (ou igual, mas nunca melhor) à busca híbrida. A estratégia de "seguir para o mais próximo" tende a cair em ótimos locais, ignorando rotas que podem ser globalmente mais eficientes.
- **Uso Ideal**: Situações onde a velocidade de resposta é crítica e uma solução aproximada é aceitável, ou em grafos muito grandes onde buscas exaustivas são inviáveis.

### 2. Busca Híbrida (BFS + DFS)
- **Eficiência**: Explora significativamente mais nós (frequentemente 10 a 20 vezes mais que a gulosa). O uso combinada de BFS (para explorar o início do espaço de busca em largura) e DFS (para aprofundar em promissoras) aumenta o custo computacional.
- **Qualidade da Solução**: Encontrou rotas consistentemente melhores. Em alguns casos (como no Teste 2), a redução de custo foi drástica (quase metade do custo da gulosa).
- **Uso Ideal**: Problemas onde a qualidade da rota (menor custo) é prioritária sobre o tempo de cálculo imediato, especialmente em grafos de tamanho moderado.

## Conclusão Final

Os testes confirmam o trade-off clássico entre desempenho e otimalidade:

> A **Busca Gulosa** é a escolha para **velocidade**, sacrificando a qualidade do caminho.
> A **Busca Híbrida**, ao combinar a amplitude da BFS com a profundidade da DFS, consegue escapar de mínimos locais e encontrar **caminhos de menor custo**, pagando o preço de visitar uma porção muito maior do espaço de estados.

Para este problema de roteamento, se o objetivo é economizar combustível/distância (custo), a abordagem **Híbrida** provou-se superior.
