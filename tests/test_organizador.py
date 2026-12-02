import os
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from organizador.organizador import _destino_livre, executar, planejar, resumo


class TestOrganizador(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.pasta = Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def _criar(self, *nomes):
        for nome in nomes:
            (self.pasta / nome).write_text("x")

    def test_planejar_nao_altera_o_disco(self):
        self._criar("foto.jpg")
        planejar(self.pasta)
        self.assertTrue((self.pasta / "foto.jpg").exists())
        self.assertFalse((self.pasta / "Imagens").exists())

    def test_executar_move_os_arquivos(self):
        self._criar("foto.jpg", "relatorio.pdf")
        executar(planejar(self.pasta))
        self.assertTrue((self.pasta / "Imagens" / "foto.jpg").exists())
        self.assertTrue((self.pasta / "Documentos" / "relatorio.pdf").exists())
        self.assertFalse((self.pasta / "foto.jpg").exists())

    def test_nao_sobrescreve_arquivo_existente(self):
        (self.pasta / "Imagens").mkdir()
        (self.pasta / "Imagens" / "foto.jpg").write_text("antigo")
        self._criar("foto.jpg")

        plano = planejar(self.pasta)
        self.assertEqual(plano[0].destino.name, "foto (1).jpg")

        executar(plano)
        self.assertEqual((self.pasta / "Imagens" / "foto.jpg").read_text(), "antigo")
        self.assertTrue((self.pasta / "Imagens" / "foto (1).jpg").exists())

    def test_destino_livre_respeita_reservados(self):
        destino = self.pasta / "a.txt"
        livre = _destino_livre(destino, {destino})
        self.assertEqual(livre.name, "a (1).txt")

    def test_ignora_ocultos_temporarios_e_de_sistema(self):
        self._criar(".oculto", "video.mp4.crdownload", "desktop.ini", "ok.txt")
        nomes = [m.origem.name for m in planejar(self.pasta)]
        self.assertEqual(nomes, ["ok.txt"])

    def test_ignora_subpastas(self):
        (self.pasta / "sub").mkdir()
        self.assertEqual(planejar(self.pasta), [])

    def test_por_data_cria_subpastas_ano_mes(self):
        self._criar("foto.jpg")
        quando = datetime(2025, 3, 15, 12).timestamp()
        os.utime(self.pasta / "foto.jpg", (quando, quando))

        plano = planejar(self.pasta, por_data=True)
        esperado = self.pasta / "Imagens" / "2025" / "03" / "foto.jpg"
        self.assertEqual(plano[0].destino, esperado)

    def test_resumo_conta_por_categoria(self):
        self._criar("a.jpg", "b.png", "c.pdf")
        contagem = resumo(planejar(self.pasta))
        self.assertEqual(contagem, {"Imagens": 2, "Documentos": 1})


if __name__ == "__main__":
    unittest.main()