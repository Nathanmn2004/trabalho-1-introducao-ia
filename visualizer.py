import networkx as nx
from PyQt5.QtWidgets import QGraphicsView, QGraphicsScene, QGraphicsEllipseItem, QGraphicsLineItem, QGraphicsTextItem, QGraphicsItem
from PyQt5.QtCore import Qt, QPointF, QRectF
from PyQt5.QtGui import QPen, QBrush, QColor, QFont, QPainter
from models import Grafo
from typing import List, Optional, Dict

class Visualizador(QGraphicsView):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.scene = QGraphicsScene(self)
        self.setScene(self.scene)
        self.setRenderHint(QPainter.Antialiasing)
        self.setDragMode(QGraphicsView.ScrollHandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorUnderMouse)
        
        self.grafo_nx = None
        self.pos = None
        self.grafo_logico = None
        
        # Configuração Visual
        self.node_radius = 20
        self.scene_width = 800
        self.scene_height = 600

    def carregar_grafo(self, grafo: Grafo):
        self.grafo_logico = grafo
        self.grafo_nx = nx.Graph()
        
        for u in grafo.obter_todos_nos():
            self.grafo_nx.add_node(u)
            for v, peso in grafo.obter_vizinhos(u).items():
                self.grafo_nx.add_edge(u, v, weight=peso)
        
        # Layout mais "bonito" e espaçado
        self.pos = nx.spring_layout(self.grafo_nx, seed=42, scale=250)
        self.desenhar()

    def desenhar(self, caminho: Optional[List[str]] = None, visitados: Optional[List[str]] = None):
        self.scene.clear()
        
        if not self.grafo_nx:
            return

        # Centralizar no view
        self.scene.setSceneRect(-self.scene_width/2, -self.scene_height/2, self.scene_width, self.scene_height)

        # Cores
        cor_padrao = QColor("#E0E0E0")
        cor_borda = QColor("#555555")
        cor_cliente = QColor("#FFB74D") # Laranja suave
        cor_deposito = QColor("#81C784") # Verde suave
        cor_visitado = QColor("#E57373") # Vermelho suave
        cor_caminho = QColor("#64B5F6") # Azul suave
        cor_texto = QColor("#000000")

        # Desenhar Arestas
        for u, v, data in self.grafo_nx.edges(data=True):
            x1, y1 = self.pos[u]
            x2, y2 = self.pos[v]
            
            # Ajustar coordenadas (layout retorna entre -1 e 1, escalar para cena)
            p1 = QPointF(x1, y1)
            p2 = QPointF(x2, y2)
            
            pen = QPen(cor_borda)
            pen.setWidth(3) # Aumentado de 2 para 3
            
            # Se a aresta faz parte do caminho, destacar
            if caminho:
                # Verificar se a aresta (u,v) ou (v,u) está no caminho
                # Caminho é lista de nós [A, B, C...]
                eh_caminho = False
                for i in range(len(caminho) - 1):
                    if (caminho[i] == u and caminho[i+1] == v) or (caminho[i] == v and caminho[i+1] == u):
                        eh_caminho = True
                        break
                if eh_caminho:
                    pen.setColor(cor_caminho)
                    pen.setWidth(6) # Aumentado de 4 para 6
            
            line = self.scene.addLine(p1.x(), p1.y(), p2.x(), p2.y(), pen)
            line.setZValue(0) # Fundo

            # Removido exibição de peso no grafo para limpeza

        # Desenhar Nós
        for node in self.grafo_nx.nodes():
            x, y = self.pos[node]
            
            # Determinar cor
            brush = QBrush(cor_padrao)
            if node == self.grafo_logico.deposito:
                brush = QBrush(cor_deposito)
            elif node in self.grafo_logico.clientes:
                brush = QBrush(cor_cliente)
            
            # Sobrepor cor se visitado (mas manter distinção de cliente/depósito se possível? 
            # Ou apenas mudar borda? Vamos mudar o fundo para simplificar, mas priorizar caminho)
            
            if caminho and node in caminho:
                brush = QBrush(cor_caminho)
            elif visitados and node in visitados:
                # Se foi visitado mas não é caminho final
                if node != self.grafo_logico.deposito and node not in self.grafo_logico.clientes:
                     brush = QBrush(cor_visitado)

            ellipse = self.scene.addEllipse(
                x - self.node_radius, 
                y - self.node_radius, 
                self.node_radius * 2, 
                self.node_radius * 2, 
                QPen(cor_borda, 2), 
                brush
            )
            ellipse.setZValue(1) # Frente

            # Texto do Nó
            text = QGraphicsTextItem(str(node))
            text.setFont(QFont("Arial", 10, QFont.Bold))
            text.setDefaultTextColor(cor_texto)
            # Centralizar texto
            rect = text.boundingRect()
            text.setPos(x - rect.width() / 2, y - rect.height() / 2)
            text.setZValue(2) # Mais a frente
            self.scene.addItem(text)

    def wheelEvent(self, event):
        # Zoom com scroll do mouse
        zoom_in_factor = 1.15
        zoom_out_factor = 1 / zoom_in_factor

        if event.angleDelta().y() > 0:
            zoom_factor = zoom_in_factor
        else:
            zoom_factor = zoom_out_factor

        self.scale(zoom_factor, zoom_factor)
