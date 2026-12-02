"""Núcleo do organizador: planejar e executar a movimentação de arquivos."""

import shutil
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from .categorias import categoria_de

# Downloads incompletos e arquivos de sistema não devem ser movidos.
EXTENSOES_IGNORADAS = {".crdownload", ".part", ".tmp"}
NOMES_IGNORADOS = {"desktop.ini", "thumbs.db"}


@dataclass(frozen=True)
class Movimento:
    """Um arquivo que será movido de `origem` para `destino`."""

    origem: Path
    destino: Path
    categoria: str


def _destino_livre(destino: Path, reservados: set[Path]) -> Path:
    """Evita sobrescrever: foto.jpg vira foto (1).jpg, foto (2).jpg..."""
    candidato = destino
    contador = 1
    while candidato.exists() or candidato in reservados:
        candidato = destino.with_name(f"{destino.stem} ({contador}){destino.suffix}")
        contador += 1
    return candidato


def _deve_ignorar(arquivo: Path) -> bool:
    return (
        arquivo.name.startswith(".")
        or arquivo.name.lower() in NOMES_IGNORADOS
        or arquivo.suffix.lower() in EXTENSOES_IGNORADAS
    )


def planejar(pasta: Path, por_data: bool = False) -> list[Movimento]:
    """Monta a lista de movimentos sem alterar nada no disco."""
    movimentos: list[Movimento] = []
    reservados: set[Path] = set()

    for arquivo in sorted(pasta.iterdir()):
        if not arquivo.is_file() or _deve_ignorar(arquivo):
            continue

        categoria = categoria_de(arquivo)
        pasta_destino = pasta / categoria
        if por_data:
            data = datetime.fromtimestamp(arquivo.stat().st_mtime)
            pasta_destino = pasta_destino / f"{data:%Y}" / f"{data:%m}"

        destino = _destino_livre(pasta_destino / arquivo.name, reservados)
        reservados.add(destino)
        movimentos.append(Movimento(arquivo, destino, categoria))

    return movimentos


def executar(movimentos: list[Movimento]) -> None:
    """Move de verdade os arquivos do plano."""
    for movimento in movimentos:
        movimento.destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(movimento.origem), str(movimento.destino))


def resumo(movimentos: list[Movimento]) -> Counter:
    """Conta quantos arquivos vão para cada categoria."""
    return Counter(m.categoria for m in movimentos)