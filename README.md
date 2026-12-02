# Organizador de Arquivos

[![Tests](https://github.com/felipedev-ti/organizador-arquivos/actions/workflows/tests.yml/badge.svg)](https://github.com/felipedev-ti/organizador-arquivos/actions/workflows/tests.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/github/license/felipedev-ti/organizador-arquivos)](LICENSE)
[![Release](https://img.shields.io/github/v/release/felipedev-ti/organizador-arquivos)](https://github.com/felipedev-ti/organizador-arquivos/releases)

Ferramenta de linha de comando que organiza os arquivos de uma pasta (como o Downloads) em subpastas por categoria. Feita em **Python puro**, usando apenas a biblioteca padrão, sem nenhuma dependência externa.

## Por que ele é seguro

- **Simula por padrão:** sem a opção `--executar`, ele só mostra o que faria e não move nada.
- **Nunca sobrescreve:** se já existir `foto.jpg` no destino, o novo arquivo vira `foto (1).jpg`.
- **Não mexe em subpastas** nem em arquivos ocultos, temporários (`.crdownload`, `.part`, `.tmp`) ou de sistema.

## Requisitos

- Python 3.10 ou superior
- Nenhuma instalação de pacotes

## Como usar

Clone o repositório e, na pasta do projeto, informe onde está o código:

```powershell
# Windows (PowerShell)
$env:PYTHONPATH = "src"
python -m organizador "$env:USERPROFILE\Downloads"
```

```bash
# Linux / macOS
PYTHONPATH=src python3 -m organizador ~/Downloads
```

### Opções

| Opção | O que faz |
|---|---|
| `pasta` | Pasta a organizar (obrigatório) |
| `--executar` | Move os arquivos de verdade (sem ela, apenas simula) |
| `--por-data` | Cria subpastas `ano/mês` dentro de cada categoria |
| `--version` | Mostra a versão |

### Exemplo de saída

```
Modo: SIMULAÇÃO (nada será movido)
Pasta: C:\Users\voce\Downloads

  foto.jpg  ->  Imagens\foto.jpg
  relatorio.pdf  ->  Documentos\relatorio.pdf
  setup.exe  ->  Programas\setup.exe
  backup.zip  ->  Compactados\backup.zip

Resumo:
  Compactados  1
  Documentos   1
  Imagens      1
  Programas    1
  Total        4

Use --executar para aplicar.
```

Para aplicar de verdade:

```powershell
python -m organizador "$env:USERPROFILE\Downloads" --executar
```

## Categorias

| Categoria | Extensões |
|---|---|
| Imagens | jpg, jpeg, png, gif, bmp, webp, svg |
| Documentos | pdf, doc, docx, txt, odt, xls, xlsx, ppt, pptx, csv |
| Videos | mp4, mkv, avi, mov, wmv |
| Audio | mp3, wav, flac, ogg, m4a |
| Compactados | zip, rar, 7z, tar, gz |
| Codigo | py, c, cpp, h, java, js, ts, html, css, json |
| Programas | exe, msi, msix, appx |
| Outros | qualquer outra extensão |

## Como o código está organizado

```
src/organizador/
├── categorias.py    # extensão -> categoria
├── organizador.py   # planejar, executar e resumir a movimentação
├── cli.py           # argumentos e saída no terminal
└── __main__.py      # permite rodar com python -m organizador
tests/               # testes com unittest
```

**Decisão de projeto:** o programa separa *planejar* de *executar*. `planejar()` apenas lê o disco e devolve uma lista de movimentos imutáveis (`dataclass(frozen=True)`); só `executar()` altera arquivos. É isso que torna a simulação confiável: o plano mostrado é exatamente o que será aplicado.

## Testes

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

Os testes usam pastas temporárias e não tocam em nenhum arquivo seu.

## Biblioteca padrão utilizada

`pathlib`, `shutil`, `argparse`, `dataclasses`, `collections`, `datetime`, `unittest`, `tempfile`

## Próximas versões

- [ ] 1.1: histórico de movimentações e `--desfazer`
- [ ] 1.1: categorias personalizáveis por arquivo JSON
- [ ] Opção para organizar subpastas recursivamente

## Licença

MIT. Veja o arquivo [LICENSE](LICENSE).