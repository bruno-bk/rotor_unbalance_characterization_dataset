from csv_loader import CSVLoader

csv_loader = CSVLoader()
csv_loader.carregar('D:/Documentos/USF/google_drive/10-1-TCC/ensaio-25-07-30/teste_1.csv')

if csv_loader.esta_carregado():
    ts = csv_loader.get_timestamp()

    min = ts[1] - ts[0]
    max = min
    for i in range(len(ts) - 1):
        diff = ts[i+1] - ts[i]
        if diff < min:
            min = diff
        if diff > max:
            max = diff

    min = round(min * 1000, 4)
    max = round(max * 1000, 4)

    print(f"tempo minimo {min}")
    print(f"tempo maximo {max}")