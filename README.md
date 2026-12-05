# Simulador SCADA de Subestação

Treine manobras de subestação com intertravamentos punitivos, defeitos, alarmes, sequência de eventos (SOE) e manutenção guiada. Gratuito.

**[Baixar para Windows](https://github.com/nilberthsouza/SCADA-SIMULATOR/releases/latest/download/SimuladorSCADA.exe)** · [Página do projeto](https://nilberthsouza.github.io/SCADA-SIMULATOR/)

*Substation switching training simulator (SCADA style) built with Python and PySide6.*

![Tela de operação](docs/img/tela-operacao.png)

## Arranjos de barra
Barra simples, principal e transferência, barra dupla a 3 e a 4 chaves, disjuntor e meio. Lado de média tensão em 13,8 kV.

| Defeito e trip | Manutenção guiada |
|---|---|
| ![Defeito](docs/img/tela-defeito-trip.png) | ![Guiado](docs/img/tela-guiado.png) |

## Rodar do código-fonte
```
python -m venv .venv
.venv\Scripts\pip install PySide6 numpy pyinstaller
.venv\Scripts\python main.py
```

## Testes
```
python -m unittest discover -s tests -t .
```

## Gerar o executável
```
.venv\Scripts\python -m PyInstaller --noconfirm --onefile --windowed --name SimuladorSCADA main.py
```

## Licença
[MIT](LICENSE)
