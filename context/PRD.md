1. 🎯 Visão Geral

O projeto consiste em desenvolver um sistema em Python capaz de encontrar rotas ótimas ou quase ótimas para um entregador que deve visitar todos os clientes de um bairro representado como um grafo.

O sistema deverá implementar:

Uma estratégia de busca com informação (busca gulosa), baseada em heurística.

Uma estratégia de busca sem informação, utilizando:

BFS até um limite de custo predeterminado

Depois DFS a partir dos prefixos mais promissores encontrados na fase BFS.

Comparação experimental entre ambas as abordagens.

Preparação para apresentação em sala.

Este PRD descreve apenas o que deve ser gerado pela IA ao criar o código, não o código em si.

2. 📐 Modelagem Formal (a ser implementada pela IA)

A IA deverá criar o código considerando a seguinte modelagem:

2.1 Estado

Um estado deve ser representado por:

nó atual no grafo

conjunto de clientes já atendidos

Representação abstrata:

( local_atual, clientes_atendidos )

2.2 Ações

Mover para qualquer vizinho no grafo.

Registrar entrega quando o estado estiver sobre um cliente ainda não atendido.

2.3 Estado Inicial

Nó inicial correspondente ao depósito.

Conjunto vazio de clientes visitados.

2.4 Teste de Objetivo

A IA deverá considerar o estado objetivo como:

todos os clientes foram visitados

2.5 Custo

O custo de movimento é o peso das arestas no grafo.

3. 🧠 Estratégia de Busca com Informação (Gulosa)

A IA deverá implementar apenas busca gulosa, com uma única heurística, definida abaixo.

3.1 Heurística da Busca Gulosa

A heurística deve estimar o "quão promissor" um estado é com base em:

✔ Heurística: soma das menores distâncias até todos os clientes não visitados

Isto significa:

Para cada cliente ainda não atendido, calcular a menor distância em linha ou em grafo.

Somar essas distâncias para produzir o valor heurístico.

A busca gulosa deve sempre expandir o estado com menor valor heurístico.

Requisitos da heurística:

Deve ser não admissível (aceitável nesse caso).

Deve ser simples de calcular.

Deve favorecer estados mais “perto” de limpar todos os clientes restantes.

4. 🌀 Estratégia Sem Informação (Híbrido BFS → DFS)

A IA deverá implementar uma estratégia híbrida definida assim:

4.1 Fase 1 — BFS até certo custo máximo

A IA deverá:

Executar BFS a partir do estado inicial.

Parar a expansão de um estado quando seu custo acumulado ultrapassar o custo limite predefinido.

Registrar todos os estados alcançados na BFS cujo custo acumulado esteja dentro do limite.

4.2 Seleção dos melhores prefixos

Entre todos os estados gerados pela BFS, a IA deverá:

Selecionar os prefixos mais promissores, utilizando algum critério simples, como:

Menor custo acumulado

Maior número de clientes visitados

4.3 Fase 2 — DFS profunda a partir dos melhores prefixos

Para cada prefixo selecionado:

Realizar DFS limitada em profundidade ou por alguma regra definida.

Explorar agressivamente até encontrar soluções completas.

Retornar a melhor solução encontrada entre todas as DFS.

4.4 Objetivo da hibridização

A estratégia híbrida deve:

Evitar explosão de nós (BFS puro)

Evitar caminhos ruins (DFS puro)

Balancear diversidade (BFS) com profundidade (DFS)

5. 🧪 Análise Experimental (a ser gerada pela IA)

A IA deverá gerar mecanismos para comparar:

5.1 Métricas

Número total de nós expandidos.

Tempo total de execução.

Custo final da rota encontrada.

Profundidade da solução (quando aplicável).

5.2 Instâncias de Teste

A IA deverá produzir testes com:

Um grafo pequeno (5–8 nós).

Um grafo médio (10–20 nós).

Versões com diferentes distribuições de clientes.

Algum caso extremo (cliente distante, grafo pouco conectado).

5.3 Formato de Saída

A IA deve gerar:

Tabelas comparativas

Conclusões textuais

Discussões sobre vantagens e limitações das abordagens

6. 📊 Arquitetura Geral do Código (a IA deve gerar)

A IA deverá estruturar o código em módulos claros, incluindo:

Representação do grafo

Funções de estados e ações

Busca gulosa

BFS inicial com limite de custo

DFS aprofundada

Sistema de coleta de métricas

Executor de experimentos

Ferramentas de comparação

Funções para exibição dos resultados

Nenhum dos módulos deve ser implementado agora — apenas descrito.

7. 🖥 Entrega Esperada da IAquando solicitada

Quando o usuário pedir "Gerar o código", a IA deverá criar:

Implementação completa em Python, com:

Busca gulosa com heurística especificada

BFS até limite de custo

Seleção de prefixos

DFS profunda

Comparação experimental

Documentação embutida, descrevendo funções e parâmetros.

Possibilidade de executar experimentos facilmente.

Arquivos organizados conforme a arquitetura definida.