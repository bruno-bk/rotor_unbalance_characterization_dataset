# Dataset -- Caracterização de Desbalanceamento em Sistemas Rotativos

## Visão Geral

Este repositório contém o conjunto de dados experimental utilizado para
a caracterização de desbalanceamento em sistemas rotativos sob
diferentes condições operacionais e cenários de discrepância de domínio.

Os dados foram adquiridos em uma bancada experimental composta por eixo
principal acionado por motor elétrico, acelerômetro triaxial e encoder
incremental, operando em diferentes velocidades de rotação e
configurações de desbalanceamento, incluindo ensaios com interferência
de um segundo eixo rotativo.

O dataset foi estruturado para aplicações em análise de vibração,
aprendizado de máquina, adaptação de domínio e diagnóstico inteligente
de falhas.

------------------------------------------------------------------------

## Parâmetros de Aquisição

-   Frequência de amostragem: **1 kHz**
-   Formato dos arquivos: **CSV**
-   Separador: **vírgula (, )**
-   Aquisição simultânea nos três eixos do acelerômetro triaxial
-   Encoder incremental: **1 pulso por volta (1 PPR)**
-   Tempo de aquisição: definido para garantir **regime estacionário**
    em cada ensaio
-   Configuração do acelerômetro: faixa ajustada para aquisição em ±2 g

------------------------------------------------------------------------

## Convenção de Nomenclatura dos Arquivos

Todos os arquivos seguem o padrão:

    teste_<configuração de desbalanceamento>_<rotação>.csv

Onde:

-   `<configuração de desbalanceamento>`: identifica o tipo e o nível de
    desbalanceamento aplicado ao sistema (eixo principal e, quando
    aplicável, condição do segundo eixo).
-   `<rotação>`: velocidade do eixo principal em RPM.

| Nome do arquivo | detalhe |
|--------|-------------|
| teste_X_Y  | X - 1 a 5, sendo as configurações de desbalanceamento do eixo 1 <br> Y - 500, 1000 ou 2000, rotações dos ensaios |
| teste_AB_Y |A - 1 ou 2, 1: eixo 2 balanceado, 2: eixo 2 desbalanceado <br> B - 1 a 5, sendo as configurações de desbalanceamento do eixo 1 <br> Y - 500, 1000 ou 2000, rotações dos ensaios |

Essa padronização garante rastreabilidade experimental e permite
associar cada arquivo diretamente às condições físicas do ensaio.

------------------------------------------------------------------------

## Estrutura dos Arquivos

Cada arquivo CSV contém medições temporais sincronizadas de vibração e
rotação com o seguinte cabeçalho:

    X, Y, Z, RPM, sec, usec

### Descrição das Colunas


| Coluna | Unidade     | Descrição                                          | Tipo de Dado |
|--------|-------------|----------------------------------------------------|--------------|
| X      | g (ou m/s²) | Sinal de vibração no eixo X do acelerômetro        |Float         |
| Y      | g (ou m/s²) | Sinal de vibração no eixo Y do acelerômetro        |Float         |
| Z      | g (ou m/s²) | Sinal de vibração no eixo Z do acelerômetro        |Float         |
| RPM    | rpm         | Rotação instantânea estimada a partir do encoder   |Float         |
| sec    | s           | Parte inteira do tempo desde o início da aquisição |Inteiro       |
| usec   | µs          | Parte fracionária do tempo em  microssegundos      |Inteiro       |

As colunas `sec` e `usec` compõem o carimbo temporal da aquisição,permitindo reconstrução precisa da base temporal e sincronização entre vibração e rotação.

------------------------------------------------------------------------

## Condições Experimentais

Os ensaios foram realizados nas seguintes velocidades do eixo principal:

-   500 RPM (baixa rotação)
-   1000 RPM (média rotação)
-   2000 RPM (alta rotação)

Foram aplicados diferentes níveis de desbalanceamento por meio da
inserção controlada de massas na flange do eixo principal. Ensaios
adicionais incluíram a operação de um segundo eixo rotativo,
introduzindo interferência dinâmica controlada e caracterizando cenários
de discrepância de domínio.

As massas de desbalanceamento aplicadas ao eixo principal foram definidas de forma incremental, permitindo avaliar a resposta vibracional do sistema sob diferentes níveis de excitação centrífuga. Foram utilizadas massas de 0 g (condição balanceada), 2,1 g, 5 g, 7,9 g e 10,8 g, fixadas em posição radial constante na flange do eixo, garantindo que a variação experimental estivesse associada exclusivamente à magnitude da massa excêntrica. Essa escolha possibilitou analisar o comportamento aproximadamente proporcional entre a força centrífuga (F ∝ m·ω²) e a amplitude vibracional medida, além de fornecer diferentes níveis de severidade para o treinamento e validação dos modelos de aprendizado de máquina. Em ensaios específicos, também foram aplicadas massas no segundo eixo, com o objetivo de introduzir interferência dinâmica controlada e simular discrepância de domínio entre cenários experimentais.

------------------------------------------------------------------------

## Observações

-   Todos os dados foram coletados em ambiente laboratorial controlado.
-   Os sinais passaram por validação visual prévia para garantir
    integridade e consistência.
-   O dataset representa cenários realistas com sobreposição de
    harmônicos e interferência entre múltiplos eixos rotativos.
