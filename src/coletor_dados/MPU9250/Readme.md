# Leitura do Acelerômetro MPU-9250 via SPI (C)

Este programa realiza a leitura do acelerômetro do sensor **MPU-9250** usando
a interface **SPI**, com uma taxa de amostragem de **1000 Hz**, e imprime os
valores de aceleração (X, Y, Z) junto com o timestamp em microsegundos.

## ✅ Requisitos

- Raspberry Pi com SPI habilitado (`/dev/spidev0.0`)
- Sensor MPU-9250 conectado via SPI
- Biblioteca padrão do Linux (`libc`)
- Compilador `gcc`

## 📁 Arquivos

- `main.c`: Código principal de aquisição.
- `mpu9250.c`: Funções para comunicação SPI com o MPU-9250.
- `mpu9250.h`: Header com definições da interface do sensor.

## ⚙️ Compilação

```bash
gcc -o mpu_read main.c mpu9250.c -Wall
```

## ▶️ Execução

```bash
./mpu_read
```

## 🧾 Saída esperada (exemplo)

```
0.012451, -0.003906, 0.998779, 1718144432.123456
0.012207, -0.003418, 0.998535, 1718144432.124456
```

Formato:  
`ax [g], ay [g], az [g], timestamp [seg.microsegundos]`

## 🔍 Observações

- O tempo é controlado com precisão via `gettimeofday()` + alvo fixo 
(`SAMPLE_PERIOD_US`) para evitar acúmulo de erro.
- O código realiza exatamente **10.000 amostras**, mas pode ser modificado
para rodar indefinidamente ou gravar em arquivo.
