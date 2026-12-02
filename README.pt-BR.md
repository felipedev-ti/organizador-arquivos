# Organizador de Arquivos

🇺🇸 [Read in English](README.md)

Ferramenta de linha de comando, em **Python puro** (só biblioteca padrão), que organiza os arquivos de uma pasta em subpastas por categoria.

> A partir da versão 1.1, o código, as mensagens do terminal e os nomes das pastas de destino estão em inglês (`Images`, `Documents`, `Archives`...). A documentação completa está no [README em inglês](README.md).

## Segurança

- **Simula por padrão:** sem `--execute`, nada é movido.
- **Nunca sobrescreve:** nomes repetidos viram `foto (1).jpg`.
- Ignora subpastas, arquivos ocultos, temporários e de sistema.

## Como usar

```powershell
# Windows (PowerShell), na pasta do projeto
$env:PYTHONPATH = "src"
python -m organizer "$env:USERPROFILE\Downloads"
```

| Opção | O que faz |
|---|---|
| `folder` | Pasta a organizar (obrigatório) |
| `--execute` | Move os arquivos de verdade (sem ela, apenas simula) |
| `--by-date` | Cria subpastas `ano/mês` dentro de cada categoria |
| `--version` | Mostra a versão |

## Testes

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

## Próximas versões

- [ ] Histórico de movimentações e `--undo`
- [ ] Categorias personalizáveis por arquivo JSON
- [ ] Organização recursiva de subpastas

## Licença

MIT. Veja o arquivo [LICENSE](LICENSE).