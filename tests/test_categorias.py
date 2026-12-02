import unittest
from pathlib import Path

from organizador.categorias import CATEGORIA_PADRAO, categoria_de


class TestCategoriaDe(unittest.TestCase):
    def test_imagem(self):
        self.assertEqual(categoria_de(Path("foto.jpg")), "Imagens")

    def test_extensao_maiuscula(self):
        self.assertEqual(categoria_de(Path("FOTO.JPG")), "Imagens")

    def test_programa(self):
        self.assertEqual(categoria_de(Path("setup.exe")), "Programas")

    def test_compactado_com_dupla_extensao(self):
        self.assertEqual(categoria_de(Path("backup.tar.gz")), "Compactados")

    def test_extensao_desconhecida(self):
        self.assertEqual(categoria_de(Path("arquivo.xyz")), CATEGORIA_PADRAO)

    def test_sem_extensao(self):
        self.assertEqual(categoria_de(Path("Makefile")), CATEGORIA_PADRAO)


if __name__ == "__main__":
    unittest.main()