import pyqtgraph as pg
from PyQt5 import QtWidgets, QtGui
from PyQt5.QtCore import QSize, QTimer
import numpy as np

app = QtWidgets.QApplication([])

Kp, Ki, Sp = 0, 0, 0
ser = None
pause = False

font = QtGui.QFont()
font.setPointSize(12)

def send_serial(msg):
    if ser and ser.is_open:
        msg = (f"{msg}\n").encode()
        ser.write(msg)
        print(msg)

def toggle_pause():
    global pause
    pause = not pause
    button_pause.setText("Continuar" if pause else "Pausar")

def on_button_update():
    global Kp, Ki, Sp, ser, pause
    if(pause): toggle_pause()
    def get_input_value(input_field):
        try:
            value = input_field.text().replace(',', '.')
            return round(float(value),3) if value != '' else 0
        except ValueError:
            return 0
    Kp = get_input_value(input_kp)
    Ki = get_input_value(input_ki)
    Sp = get_input_value(input_sp)

    sentido = 0 if sense_selector.currentText() == "Horário" else 1
    if (sentido == 0 and Sp > 0) or (sentido == 1 and Sp < 0):
        Sp = Sp * -1
    
    send_serial(f"{Sp}|{Kp}|{Ki}")

win = QtWidgets.QWidget()
win.setWindowTitle("Controlador de velocidade")
main_layout = QtWidgets.QHBoxLayout()
win.setLayout(main_layout)

control_layout = QtWidgets.QVBoxLayout()
control_layout.setContentsMargins(5, 0, 5, 0)

input_kp_label = QtWidgets.QLabel("Ganho KP:")
input_kp_label.setFont(font)
input_kp = QtWidgets.QLineEdit("0.18")
input_kp.setValidator(QtGui.QDoubleValidator())
input_kp.setFixedSize(QSize(180, 30))
input_kp.setFont(font)
control_layout.addWidget(input_kp_label)
control_layout.addWidget(input_kp)

input_ki_label = QtWidgets.QLabel("Ganho KI:")
input_ki_label.setFont(font)
input_ki = QtWidgets.QLineEdit("0.8")
input_ki.setValidator(QtGui.QDoubleValidator())
input_ki.setFixedSize(QSize(180, 30))
input_ki.setFont(font)
control_layout.addWidget(input_ki_label)
control_layout.addWidget(input_ki)

input_sp_label = QtWidgets.QLabel("Setpoint:")
input_sp_label.setFont(font)
input_sp = QtWidgets.QLineEdit("2000")
input_sp.setValidator(QtGui.QDoubleValidator())
input_sp.setFixedSize(QSize(180, 30))
input_sp.setFont(font)
control_layout.addWidget(input_sp_label)
control_layout.addWidget(input_sp)

sense_selector_label = QtWidgets.QLabel("Sentido:")
sense_selector_label.setFont(font)
control_layout.addWidget(sense_selector_label)
sense_selector = QtWidgets.QComboBox()
sense_selector.addItem("Horário")
sense_selector.addItem("Anti-horário")
sense_selector.setFixedSize(QSize(180, 30))
sense_selector.setFont(font)
control_layout.addWidget(sense_selector)

button_atualizar = QtWidgets.QPushButton("Atualizar")
button_atualizar.setFixedSize(QSize(180, 50))
button_atualizar.setFont(font)
button_atualizar.clicked.connect(on_button_update)
control_layout.addWidget(button_atualizar)

button_pause = QtWidgets.QPushButton("Pausar")
button_pause.setFixedSize(QSize(180, 50))
button_pause.setFont(font)
button_pause.clicked.connect(toggle_pause)
control_layout.addWidget(button_pause)

control_layout.addStretch()

connection_status = QtWidgets.QLabel("Status: Desconectado")
connection_status.setFont(font)
control_layout.addWidget(connection_status)

main_layout.addLayout(control_layout, 0)

graph_widget = pg.GraphicsLayoutWidget()
plot = graph_widget.addPlot()
plot.addLegend()
plot.showGrid(x=True, y=True)
plot.setLimits(minYRange=1000)
curve = plot.plot(pen='g', name = "RPM")
curve_sp = plot.plot(pen='r', name = "Setpoint")
main_layout.addWidget(graph_widget, 1)

data = np.zeros(500)
data_sp = [Sp] * 500
tempo = np.linspace(0, 10, 500)
ptr = 0

def update():
    global data, data_sp, ptr, Sp, ser
    
    data[:-1] = data[1:]
    data[-1] = 500 * np.sin(np.pi * ptr / 100)
    curve.setData(tempo, data)

    ptr += 1

    data_sp[:-1] = data_sp[1:]
    data_sp[-1] = Sp
    curve_sp.setData(tempo, data_sp)

timer = QTimer()
timer.timeout.connect(update)
timer.start(20)

win.show()

QtWidgets.QApplication.instance().exec_()
