"""Mapeamento de extensões de arquivo para categorias."""

from pathlib import Path

CATEGORIAS: dict[str, set[str]] = {
    "Imagens": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Documentos": {".pdf", ".doc", ".docx", ".txt", ".odt", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Videos": {".mp4", ".mkv", ".avi", ".mov", ".wmv"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Compactados": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Codigo": {".py", ".c", ".cpp", ".h", ".java", ".js", ".ts", ".html", ".css", ".json"},
    "Programas": {".exe", ".msi", ".msix", ".appx"},
}

CATEGORIA_PADRAO = "Outros"


def categoria_de(arquivo: Path) -> str:
    """Retorna o nome da categoria de um arquivo, com base na extensão."""
    extensao = arquivo.suffix.lower()
    for nome, extensoes in CATEGORIAS.items():
        if extensao in extensoes:
            return nome
    return CATEGORIA_PADRAO