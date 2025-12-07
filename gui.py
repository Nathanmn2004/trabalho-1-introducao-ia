import sys
import random
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QComboBox, QCheckBox, QScrollArea, 
                             QGroupBox, QFormLayout, QLineEdit, QMessageBox, QRadioButton, QButtonGroup,
                             QGroupBox, QFormLayout, QLineEdit, QMessageBox, QRadioButton, QButtonGroup,
                             QTabWidget, QTableWidget, QTableWidgetItem, QHeaderView, QListWidget)
from PyQt5.QtCore import Qt
from visualizer import Visualizador
from models import Grafo
from search_strategies import busca_gulosa, busca_hibrida
from experiments import ExecutorExperimentos

class JanelaPrincipal(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Otimização de Rotas de Entrega")
        self.setGeometry(100, 100, 1200, 800)

        # Dados
        self.grafo = self.gerar_grafo_inicial()
        self.visualizador = Visualizador(self) # Removido width/height
        self.visualizador.carregar_grafo(self.grafo)

        # Layout Principal
        widget_central = QWidget()
        self.setCentralWidget(widget_central)
        layout_principal = QHBoxLayout(widget_central)

        # Sidebar (Controles)
        sidebar = QWidget()
        sidebar.setFixedWidth(300)
        layout_sidebar = QVBoxLayout(sidebar)
        
        # 1. Seleção de Clientes
        group_clientes = QGroupBox("Selecionar Clientes (Máx 20)")
        layout_clientes = QVBoxLayout()
        self.scroll_clientes = QScrollArea()
        self.widget_lista_clientes = QWidget()
        self.layout_lista_clientes = QVBoxLayout(self.widget_lista_clientes)
        self.checkboxes_clientes = {}
        
        self.atualizar_lista_clientes()
        
        self.scroll_clientes.setWidget(self.widget_lista_clientes)
        self.scroll_clientes.setWidgetResizable(True)
        layout_clientes.addWidget(self.scroll_clientes)
        group_clientes.setLayout(layout_clientes)
        layout_sidebar.addWidget(group_clientes)

        # 2. Seleção de Depósito
        group_deposito = QGroupBox("Selecionar Depósito")
        layout_deposito = QVBoxLayout()
        self.combo_deposito = QComboBox()
        # Ordenar depósito também
        self.combo_deposito.addItems(sorted(self.grafo.obter_todos_nos(), key=self.sort_key))
        self.combo_deposito.currentTextChanged.connect(self.atualizar_deposito)
        layout_deposito.addWidget(self.combo_deposito)
        group_deposito.setLayout(layout_deposito)
        layout_sidebar.addWidget(group_deposito)

        # 3. Seleção de Algoritmo
        group_algo = QGroupBox("Algoritmo")
        layout_algo = QVBoxLayout()
        self.radio_gulosa = QRadioButton("Busca Gulosa")
        self.radio_hibrida = QRadioButton("Busca Híbrida (BFS -> DFS)")
        self.radio_gulosa.setChecked(True)
        
        self.group_btn_algo = QButtonGroup()
        self.group_btn_algo.addButton(self.radio_gulosa)
        self.group_btn_algo.addButton(self.radio_hibrida)
        
        layout_algo.addWidget(self.radio_gulosa)
        layout_algo.addWidget(self.radio_hibrida)
        
        # Parâmetros Híbrida
        self.input_limite_custo = QLineEdit("50")
        layout_algo.addWidget(QLabel("Limite Custo BFS:"))
        layout_algo.addWidget(self.input_limite_custo)
        
        group_algo.setLayout(layout_algo)
        layout_sidebar.addWidget(group_algo)

        # 4. Botões de Ação
        self.btn_executar = QPushButton("Executar")
        self.btn_executar.clicked.connect(self.executar_busca)
        self.btn_limpar = QPushButton("Limpar Mapa")
        self.btn_limpar.clicked.connect(self.limpar_mapa)
        self.btn_novo_grafo = QPushButton("Gerar Novo Grafo")
        self.btn_novo_grafo.clicked.connect(self.novo_grafo)
        
        layout_sidebar.addWidget(self.btn_executar)
        layout_sidebar.addWidget(self.btn_limpar)
        layout_sidebar.addWidget(self.btn_novo_grafo)

        # 5. Métricas
        group_metricas = QGroupBox("Métricas")
        self.lbl_metricas = QLabel("Aguardando execução...")
        layout_metricas = QVBoxLayout()
        layout_metricas.addWidget(self.lbl_metricas)
        group_metricas.setLayout(layout_metricas)
        layout_sidebar.addWidget(group_metricas)

        layout_sidebar.addStretch()
        layout_principal.addWidget(sidebar)

        # Área Central com Abas
        self.tabs = QTabWidget()
        layout_principal.addWidget(self.tabs)

        # Aba 1: Visualização
        self.tabs.addTab(self.visualizador, "Grafo")

        # Aba 2: Detalhes (Tabela)
        self.tab_detalhes = QWidget()
        self.layout_detalhes = QVBoxLayout(self.tab_detalhes)
        self.tabela_arestas = QTableWidget()
        self.tabela_arestas.setColumnCount(3)
        self.tabela_arestas.setHorizontalHeaderLabels(["De (Origem)", "Para (Destino)", "Custo"])
        self.tabela_arestas.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.layout_detalhes.addWidget(self.tabela_arestas)
        self.tabs.addTab(self.tab_detalhes, "Detalhes de Custos")

        # Aba 3: Sequência da Rota
        self.tab_sequencia = QWidget()
        self.layout_sequencia = QVBoxLayout(self.tab_sequencia)
        self.lista_sequencia = QListWidget()
        self.layout_sequencia.addWidget(self.lista_sequencia)
        self.tabs.addTab(self.tab_sequencia, "Sequência da Rota")
        
        # Preencher tabela inicial
        self.atualizar_tabela_detalhes()

    def atualizar_tabela_detalhes(self):
        self.tabela_arestas.setRowCount(0)
        arestas = []
        
        nos = sorted(self.grafo.obter_todos_nos(), key=self.sort_key)
        
        # Mostrar todas as opções de saída de cada nó (A->B e B->A)
        for u in nos:
            # Ordenar vizinhos também
            vizinhos = sorted(self.grafo.obter_vizinhos(u).items(), key=lambda x: self.sort_key(x[0]))
            for v, peso in vizinhos:
                arestas.append((u, v, peso))
        
        # Não precisa ordenar arestas novamente se já inserimos na ordem correta
        
        self.tabela_arestas.setRowCount(len(arestas))
        for row, (u, v, peso) in enumerate(arestas):
            self.tabela_arestas.setItem(row, 0, QTableWidgetItem(str(u)))
            self.tabela_arestas.setItem(row, 1, QTableWidgetItem(str(v)))
            self.tabela_arestas.setItem(row, 2, QTableWidgetItem(str(peso)))

    def atualizar_sequencia_rota(self, caminho, custo_total):
        self.lista_sequencia.clear()
        if not caminho:
            self.lista_sequencia.addItem("Nenhuma rota encontrada.")
            return

        self.lista_sequencia.addItem(f"--- Rota Encontrada (Custo Total: {custo_total}) ---")
        
        custo_acumulado = 0
        for i in range(len(caminho) - 1):
            u = caminho[i]
            v = caminho[i+1]
            peso = self.grafo.obter_vizinhos(u)[v]
            custo_acumulado += peso
            self.lista_sequencia.addItem(f"{i+1}. {u} -> {v} (Custo: {peso}, Acumulado: {custo_acumulado})")
        
        self.lista_sequencia.addItem(f"--- Fim da Rota ---")
        # Mudar para a aba de sequência para dar feedback imediato?
        # self.tabs.setCurrentIndex(2) # Opcional, pode ser irritante se o usuário quiser ver o grafo

    def gerar_grafo_inicial(self):
        # Usar o gerador existente
        executor = ExecutorExperimentos()
        return executor.gerar_grafo_aleatorio(16, 9, 0.3)

    def novo_grafo(self):
        self.grafo = self.gerar_grafo_inicial()
        self.visualizador.carregar_grafo(self.grafo)
        self.atualizar_lista_clientes()
        self.atualizar_tabela_detalhes() # Atualizar tabela
        self.lista_sequencia.clear() # Limpar sequencia
        self.combo_deposito.clear()
        self.combo_deposito.addItems(sorted(self.grafo.obter_todos_nos(), key=self.sort_key))
        self.lbl_metricas.setText("Novo grafo gerado.")

    def sort_key(self, nome):
        if nome.startswith('N') and nome[1:].isdigit():
            return int(nome[1:])
        return nome

    def atualizar_lista_clientes(self):
        # Limpar layout anterior
        for i in reversed(range(self.layout_lista_clientes.count())): 
            self.layout_lista_clientes.itemAt(i).widget().setParent(None)
        
        self.checkboxes_clientes = {}
        nos = sorted(self.grafo.obter_todos_nos(), key=self.sort_key)
        
        for no in nos:
            chk = QCheckBox(no)
            if no in self.grafo.clientes:
                chk.setChecked(True)
            self.checkboxes_clientes[no] = chk
            self.layout_lista_clientes.addWidget(chk)

    def atualizar_deposito(self, texto):
        if texto:
            self.grafo.definir_deposito(texto)
            # Atualizar visualização para mostrar novo depósito
            self.visualizador.carregar_grafo(self.grafo) # Recarrega para atualizar cores

    def obter_clientes_selecionados(self):
        selecionados = []
        for no, chk in self.checkboxes_clientes.items():
            if chk.isChecked():
                selecionados.append(no)
        return selecionados

    def executar_busca(self):
        # Atualizar clientes no grafo
        clientes = self.obter_clientes_selecionados()
        if len(clientes) > 20:
            QMessageBox.warning(self, "Aviso", "Selecione no máximo 20 clientes.")
            return
        
        self.grafo.definir_clientes(clientes)
        self.visualizador.carregar_grafo(self.grafo) # Atualizar visualização dos clientes

        caminho = None
        custo = 0
        nos_expandidos = 0
        profundidade = 0
        
        try:
            if self.radio_gulosa.isChecked():
                caminho, custo, nos_expandidos, profundidade = busca_gulosa(self.grafo)
                algo_nome = "Gulosa"
            else:
                limite = float(self.input_limite_custo.text())
                caminho, custo, nos_expandidos, profundidade = busca_hibrida(self.grafo, limite)
                algo_nome = "Híbrida"
            
            if caminho:
                self.visualizador.desenhar(caminho=caminho)
                self.atualizar_sequencia_rota(caminho, custo) # Atualizar sequencia
                texto_metricas = (f"Algoritmo: {algo_nome}\n"
                                  f"Custo: {custo}\n"
                                  f"Nós Expandidos: {nos_expandidos}\n"
                                  f"Profundidade: {profundidade}")
                self.lbl_metricas.setText(texto_metricas)
            else:
                self.lbl_metricas.setText("Nenhum caminho encontrado.")
                self.lista_sequencia.clear()
                self.lista_sequencia.addItem("Nenhuma rota encontrada.")
                QMessageBox.information(self, "Info", "Não foi possível encontrar uma rota para todos os clientes.")
                
        except ValueError:
            QMessageBox.critical(self, "Erro", "Verifique os parâmetros numéricos.")

    def limpar_mapa(self):
        self.visualizador.desenhar()
        self.lbl_metricas.setText("Mapa limpo.")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = JanelaPrincipal()
    janela.show()
    sys.exit(app.exec_())
