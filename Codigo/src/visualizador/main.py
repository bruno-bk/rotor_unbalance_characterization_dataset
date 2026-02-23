import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QFrame, QLineEdit,
    QFormLayout, QSlider, QCheckBox
)
from PyQt5.QtCore import Qt
import pyqtgraph as pg
import datetime
import numpy as np

from csv_loader import CSVLoader


class PlotAcell(pg.PlotWidget):
    def __init__(self):
        axis = DateAxisItem()
        super().__init__(axisItems={'bottom': axis})
        self.setBackground("w")
        self.setTitle("Gráfico de Dados do acelerômetro")
        self.plotItem.showGrid(x=True, y=True)
        self.plotItem.addLegend()

    def plot_csv_data(self, x, series_dict):
        self.clear()
        self.plotItem.legend.clear()
        cores = {"X": "b", "Y": "g", "Z": "r"}

        for eixo, y in series_dict.items():
            cor = cores.get(eixo, "k")
            self.plotItem.plot(x, y,
                               pen=pg.mkPen(color=cor, width=2),
                               name=eixo
                            )
        self.plotItem.autoRange()


class PlotRPM(pg.PlotWidget):
    def __init__(self):
        axis = DateAxisItem()
        super().__init__(axisItems={'bottom': axis})
        self.setBackground("w")
        self.setTitle("Gráfico de Rotação")
        self.plotItem.showGrid(x=True, y=True)
        self.plotItem.addLegend()

    def plot_csv_data(self, x, rpm):
        self.clear()
        self.plotItem.legend.clear()

        self.plotItem.plot(x, rpm,
                            pen=pg.mkPen(color='k', width=2),
                            name="rpm"
                        )
        self.plotItem.autoRange()
            

class DateAxisItem(pg.AxisItem):
    def __init__(self, *args, **kwargs):
        super().__init__(orientation='bottom', *args, **kwargs)

    def tickStrings(self, values, scale, spacing):
        return [datetime.datetime.fromtimestamp(v).strftime("%H:%M:%S.%f")[:-3] for v in values]


class ControlPanel(QWidget):
    def __init__(self, parent_callback_selecionar_csv, parent_callback_atualizar_visualizacao):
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

        form = QFormLayout()
        self.input_janela_tempo = QLineEdit("100")
        self.input_janela_tempo.editingFinished.connect(parent_callback_atualizar_visualizacao)
        form.addRow("Duração da janela (ms):", self.input_janela_tempo)

        self.input_posicao = QLineEdit("50")
        self.input_posicao.editingFinished.connect(self.sync_text_slider)
        form.addRow("Posição da janela (%):", self.input_posicao)

        self.slider_posicao = QSlider(Qt.Horizontal)
        self.slider_posicao.setRange(0, 100)
        self.slider_posicao.setValue(50)
        self.slider_posicao.setTickInterval(10)
        self.slider_posicao.setTickPosition(QSlider.TicksBelow)
        self.slider_posicao.valueChanged.connect(self.sync_slider_text)
        self.slider_posicao.valueChanged.connect(parent_callback_atualizar_visualizacao)
        form.setWidget(form.rowCount(), QFormLayout.SpanningRole, self.slider_posicao)

        layout_eixos = QHBoxLayout()
        self.checkbox_x = QCheckBox("X")
        self.checkbox_y = QCheckBox("Y")
        self.checkbox_z = QCheckBox("Z")
        self.checkbox_x.setChecked(True)
        self.checkbox_x.stateChanged.connect(parent_callback_atualizar_visualizacao)
        self.checkbox_y.stateChanged.connect(parent_callback_atualizar_visualizacao)
        self.checkbox_z.stateChanged.connect(parent_callback_atualizar_visualizacao)
        layout_eixos.addWidget(self.checkbox_x)
        layout_eixos.addWidget(self.checkbox_y)
        layout_eixos.addWidget(self.checkbox_z)
        form.addRow("Eixos a visualizar:", layout_eixos)

        self.periodo_min = QLineEdit("0")
        self.periodo_min.setReadOnly(True)
        form.addRow("Periodo min(ms):", self.periodo_min)

        self.periodo_max = QLineEdit("0")
        self.periodo_max.setReadOnly(True)
        form.addRow("Periodo max(ms):", self.periodo_max)

        # self.freq_principal = QLineEdit("0")
        # self.freq_principal.setReadOnly(True)
        # form.addRow("Freq dominante(Hz):", self.freq_principal)

        self.layout.addLayout(form)

        self.layout.addStretch()

    def sync_slider_text(self, value):
        self.input_posicao.setText(str(value))

    def sync_text_slider(self):
        try:
            valor = int(self.input_posicao.text())
            if 0 <= valor <= 100:
                self.slider_posicao.setValue(valor)
            else:
                raise ValueError
        except ValueError:
            self.input_posicao.setText(str(self.slider_posicao.value()))

    def atualizar_label_arquivo(self, texto):
        self.label_arquivo.setText(texto)

    def get_parametros_janela(self, total_duracao):
        try:
            duracao = float(self.input_janela_tempo.text())/1000
            if duracao <= 0 or duracao > total_duracao:
                raise ValueError()
        except ValueError:
            duracao = min(10, total_duracao)

        porcentagem = float(self.input_posicao.text()) / 100.0
        centro = porcentagem * total_duracao
        inicio = max(0.0, centro - duracao / 2)
        fim = min(total_duracao, inicio + duracao)
        return inicio, fim
    
    def get_eixos_selecionados(self):
        eixos = []
        if self.checkbox_x.isChecked():
            eixos.append("X")
        if self.checkbox_y.isChecked():
            eixos.append("Y")
        if self.checkbox_z.isChecked():
            eixos.append("Z")
        return eixos
    
    def atualizar_periodos(self, x):
        min = x[1] - x[0]
        max = min
        for i in range(len(x) - 1):
            diff = x[i+1] - x[i]
            if diff < min:
                min = diff
            if diff > max:
                max = diff

        min = round(min * 1000, 4)
        max = round(max * 1000, 4)

        self.periodo_min.setText(str(min))
        self.periodo_max.setText(str(max))

    def calcular_fft(self, x):
        n = len(x)
        frequencias = np.fft.rfftfreq(n, d=1/1000)
        espectro = np.abs(np.fft.rfft(x))
        indice_max = np.argmax(espectro)
        self.freq_principal.setText(str(round(frequencias[indice_max], 2)))


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Visualizador de Dados do acelerômetro")
        self.setGeometry(100, 100, 1000, 600)

        self.csv_loader = CSVLoader()

        layout_principal = QHBoxLayout()
        self.setLayout(layout_principal)

        self.control_panel = ControlPanel(self.selecionar_csv, self.atualizar_janela_visualizacao)
        layout_principal.addWidget(self.control_panel, stretch=1)

        layout_graficos = QVBoxLayout()
        self.plot_acell = PlotAcell()
        layout_graficos.addWidget(self.plot_acell, stretch=4)

        self.plot_rpm = PlotRPM()
        self.plot_rpm.setXLink(self.plot_acell)
        layout_graficos.addWidget(self.plot_rpm, stretch=2)

        layout_principal.addLayout(layout_graficos, stretch=4)

    def atualizar_janela_visualizacao(self):
        if not self.csv_loader.esta_carregado():
            self.limpar_tela()
            return

        timestamp = self.csv_loader.get_timestamp()
        tempo_inicial = timestamp[0]
        tempo_final = timestamp[-1]
        duracao_total = tempo_final - tempo_inicial

        inicio_rel, fim_rel = self.control_panel.get_parametros_janela(duracao_total)
        inicio_abs = tempo_inicial + inicio_rel
        fim_abs = tempo_inicial + fim_rel

        mask = (timestamp >= inicio_abs) & (timestamp <= fim_abs)

        x = timestamp[mask]
        eixos = self.control_panel.get_eixos_selecionados()
        series = {}

        for eixo in eixos:
            y = self.csv_loader.get_coluna(eixo)[mask]
            series[eixo] = y

        print(f"[INFO] Plotando eixos: {eixos} | Intervalo: {inicio_abs:.2f}s → {fim_abs:.2f}s")
        self.plot_acell.plot_csv_data(x, series)

        y = self.csv_loader.get_coluna("RPM")
        if y is not None:
            y = y[mask]
            self.plot_rpm.plot_csv_data(x, y)

        self.control_panel.atualizar_periodos(x)
        # self.control_panel.calcular_fft(self.csv_loader.get_coluna("X")[mask])

    def limpar_tela(self):
        self.plot_acell.clear()
        self.plot_rpm.clear()

    def selecionar_csv(self):
        arquivo, _ = QFileDialog.getOpenFileName(
            self,
            "Abrir arquivo CSV",
            "",
            "Arquivos CSV (*.csv);;Todos os arquivos (*)"
        )
        if arquivo:
            print(f"[DEBUG] Arquivo selecionado (teste): {arquivo}")
            self.limpar_tela()
            self.control_panel.atualizar_label_arquivo("Carregando arquivo...")
            QApplication.processEvents()
            self.csv_loader.carregar(arquivo)
            if self.csv_loader.esta_carregado():
                self.control_panel.atualizar_label_arquivo(f"Selecionado: {os.path.basename(arquivo)}")
                self.atualizar_janela_visualizacao()
            else:
                self.control_panel.atualizar_label_arquivo(f"Erro ao carregar o arquivo: {os.path.basename(arquivo)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    janela = MainWindow()
    janela.show()
    sys.exit(app.exec_())
