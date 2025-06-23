import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QFrame
)
import pyqtgraph as pg

from csv_loader import CSVLoader


class PlotArea(pg.PlotWidget):
    def __init__(self):
        super().__init__()
        self.setBackground("w")
        self.setTitle("Gráfico de Dados CSV")
        self.plotItem.showGrid(x=True, y=True)

    def plot_csv_data(self, x, y, color = 'b'):
        self.plot(x, y, pen=pg.mkPen(color=color, width=2))


class ControlPanel(QWidget):
    def __init__(self, parent_callback_selecionar_csv):
        super().__init__()
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        self.label_arquivo = QLabel("Nenhum arquivo selecionado")
        self.layout.addWidget(self.label_arquivo)

        self.botao_csv = QPushButton("Selecionar CSV")
        self.botao_csv.clicked.connect(parent_callback_selecionar_csv)
        self.layout.addWidget(self.botao_csv)

        linha = QFrame()
        linha.setFrameShape(QFrame.HLine)
        linha.setFrameShadow(QFrame.Sunken)
        self.layout.addWidget(linha)

        self.layout.addStretch()

    def atualizar_label_arquivo(self, caminho):
        self.label_arquivo.setText(f"Selecionado: {os.path.basename(caminho)}")


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Visualizador de Dados CSV")
        self.setGeometry(100, 100, 1000, 600)

        self.csv_loader = CSVLoader()

        layout_principal = QHBoxLayout()
        self.setLayout(layout_principal)

        self.control_panel = ControlPanel(self.selecionar_csv)
        layout_principal.addWidget(self.control_panel, stretch=1)

        self.plot_area = PlotArea()
        layout_principal.addWidget(self.plot_area, stretch=4)

    def selecionar_csv(self):
        arquivo, _ = QFileDialog.getOpenFileName(
            self,
            "Abrir arquivo CSV",
            "",
            "Arquivos CSV (*.csv);;Todos os arquivos (*)"
        )
        if arquivo:
            print(f"[DEBUG] Arquivo selecionado: {arquivo}")
            self.control_panel.atualizar_label_arquivo(arquivo)

            self.csv_loader.carregar(arquivo)
            if self.csv_loader.esta_carregado():
                self.plot_area.clear()

                x = self.csv_loader.get_timestamp()
                y = self.csv_loader.get_coluna("X")
                self.plot_area.plot_csv_data(x, y)

                x = self.csv_loader.get_timestamp()
                y = self.csv_loader.get_coluna("Y")
                self.plot_area.plot_csv_data(x, y, 'r')

                x = self.csv_loader.get_timestamp()
                y = self.csv_loader.get_coluna("Z")
                self.plot_area.plot_csv_data(x, y, 'g')


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = MainWindow()
    janela.show()
    sys.exit(app.exec_())
