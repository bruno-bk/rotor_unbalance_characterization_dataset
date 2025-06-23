
# Visualizador de Dados CSV com PyQt5 e PyQtGraph

Este projeto é uma aplicação em Python que permite visualizar dados contidos em um arquivo `.csv` com os campos:

- `X`, `Y`, `Z`: acelerações nos eixos
- `sec`, `usec`: tempo em segundos e microssegundos

## 📦 Estrutura do Projeto

- `main.py` — Interface principal (PyQt5)
- `csv_loader.py` — Classe para carregar e manipular os dados do CSV usando NumPy

## ▶️ Como executar

1. Crie um ambiente virtual:

   ```bash
   python -m venv venv
   source venv/bin/activate  # ou .\venv\Scripts\activate no Windows
   ```

2. Instale as dependências:

   ```bash
   pip install PyQt5 pyqtgraph numpy
   ```

3. Execute a aplicação:

   ```bash
   python main.py
   ```

## 🧠 Funcionamento

- O botão **"Selecionar CSV"** abre um diálogo para escolher um arquivo `.csv`
- O gráfico principal exibe o eixo `X` em função do tempo (`sec + usec`)
- Mais controles poderão ser adicionados na lateral com o tempo (eixos, filtros, etc)

## 📄 Formato do CSV esperado

```csv
X,Y,Z,sec,usec
0.017822,0.016602,1.039062,1750702068,152560
...
```

## 🚀 Próximos passos sugeridos

- Seleção de eixo (X, Y, Z)
- Zoom, pan e exportação do gráfico
- Filtros temporais
- Leitura em tempo real

---

Desenvolvido com ❤️ por Bruno Bilhar
