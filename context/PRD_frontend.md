PRD – Interface Gráfica para o Sistema de Planejamento de Rotas (até 20 entregas)

Grupo: 3
Tecnologia: Python
Escopo: Criar interface visual para o problema 3 do trabalho de IA.
Objetivo: Permitir visualizar o grafo, configurar clientes, executar buscas e observar rotas.

1. 🎯 Visão Geral

Este PRD define os requisitos para implementar uma interface gráfica (GUI) em Python para o sistema de busca de rotas de entrega.

A GUI deve:

Permitir visualizar o grafo e seus custos.

Selecionar até 20 clientes para entrega.

Permitir selecionar e executar algoritmos de busca:

Busca Gulosa com heurística

Busca híbrida BFS → DFS

Exibir a rota final encontrada no grafo.

Permitir exibir animações ou etapas intermediárias (expansão de nós).

Exibir métricas de desempenho.

A GUI deve ser projetada de forma clara e modular, possibilitando integração fácil com o módulo de busca já definido no PRD anterior.

2. 📐 Modelagem de Dados Necessária na Interface

A interface deve trabalhar com os seguintes dados:

✔ Grafo

Representado como dicionário de adjacência.

Interface deve exibir os nós como círculos e arestas com seus pesos.

✔ Até 20 clientes

Usuário deve poder marcar quais nós são clientes.

Cada nó pode ser marcado/desmarcado como cliente.

✔ Depósito

Interface deve permitir escolher um nó como ponto de partida.

✔ Configurações dos algoritmos

Limite de custo inicial para BFS.

Número máximo de prefixos selecionados.

Profundidade máxima para DFS.

3. 🖼 Requisitos da Interface Gráfica

A interface deve incluir os seguintes componentes:

3.1 Área de Visualização do Grafo

Janela contendo o grafo desenhado com:

nós representados por círculos marcados com seu nome ("A", "B"...)

arestas visíveis com pesos

destaque para:

depósito

clientes

rota final

nós visitados durante a expansão de BFS/DFS/Gulosa

Funcionalidades:

Realçar clientes com cor específica.

Realçar caminho final com outra cor.

Opcional: animar expansão do algoritmo.

3.2 Painel de Controle (Sidebar)

Deve conter:

✔ Seleção de clientes (até 20)

Lista de nós com checkboxes:

Ex.: [ ] A, [ ] B, [ ] C

Limitar no máximo 20 selecionados.

✔ Seleção do depósito

Dropdown list com nomes dos nós.

✔ Seleção do algoritmo

Botões ou radio buttons:

( ) Busca Gulosa
( ) BFS → DFS

✔ Parâmetros para BFS → DFS

Campo para informar limite de custo da BFS.

Campo para número máximo de prefixos selecionados.

Campo para profundidade máxima da DFS.

✔ Controles de Execução

Botões essenciais:

Executar

Limpar Mapa

Mostrar Métricas

Salvar Resultados (opcional)

3.3 Painel de Métricas

Exibir:

Número de nós expandidos

Tempo total de execução

Custo da rota encontrada

Profundidade

Algoritmo utilizado

Deve aparecer após execução.

4. 🔍 Fluxo de Uso da Interface

Usuário abre a GUI.

O grafo é exibido visualmente.

Usuário marca até 20 clientes.

Usuário escolhe o depósito.

Usuário seleciona o algoritmo:

Gulosa

BFS → DFS

Se BFS → DFS for escolhido, o usuário informa parâmetros.

Usuário clica em Executar.

A interface deve:

Rodar o algoritmo

Exibir a expansão (opcional)

Exibir o caminho final destacado

Métricas são mostradas no painel ou em janela separada.

5. 📊 Requisitos de Visualização

A IA deve implementar mecanismos de visualização com:

✔ Destaque de cores:

Depósito → verde

Clientes → laranja

Caminho final → azul

Nós expandidos → gradiente de vermelho (opcional)

✔ Possibilidade de animação:

Expansão de BFS

Expansão de gulosa

DFS percorrendo caminhos profundos

Se animação for complexa, pode ser desativada por botão.

6. 🧠 Integração com Algoritmos

A GUI deve se comunicar com os módulos lógicos da seguinte forma:

✔ Entrada

Lista de clientes

Depósito

Grafo

Algoritmo escolhido

Parâmetros do algoritmo

✔ Saída dos módulos lógicos (que a GUI deve exibir)

Caminho encontrado

Custo

Nós expandidos

Métricas

Log da execução (para animação)

📚 Bibliotecas Permitidas e Sugeridas

O PRD autoriza a IA a utilizar:

✔ Tkinter (interface simples e nativa)
✔ PyQt5 ou PySide6 (interface profissional)
✔ NetworkX para processamento e desenho do grafo
✔ Matplotlib embed para exibir o grafo dentro da GUI
✔ Pillow (opcional para ícones)

Sugestão do PRD:
PyQt5 + NetworkX + Matplotlib → melhor visual e maior capacidade para até 20 client