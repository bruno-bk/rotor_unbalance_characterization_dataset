import numpy as np

class CSVLoader:
    def __init__(self):
        self.data = None
        self.columns = ["X", "Y", "Z", "sec", "usec"]
        self.timestamp = None
        self.path = ""

    def carregar(self, caminho_csv):
        self.path = caminho_csv
        try:
            self.data = np.genfromtxt(
                caminho_csv,
                delimiter=",",
                names=True,
                dtype=None,
                encoding="utf-8"
            )

            for col in self.columns:
                if col not in self.data.dtype.names:
                    raise ValueError(f"Coluna ausente no CSV: {col}")

            self.timestamp = self.data["sec"] + self.data["usec"] / 1_000_000

            print(f"[INFO] CSV carregado com {len(self.timestamp)} linhas")

        except Exception as e:
            print(f"[ERRO] Falha ao carregar CSV: {e}")
            self.data = None
            self.timestamp = None

    def esta_carregado(self):
        return self.data is not None

    def get_coluna(self, nome):
        if self.esta_carregado() and nome in self.data.dtype.names:
            return self.data[nome]
        return None

    def get_timestamp(self):
        return self.timestamp
