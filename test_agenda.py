"""Testes de integração do programa de terminal com a biblioteca padrão."""
import subprocess
import tempfile
import unittest
from pathlib import Path


class Agenda(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pasta = tempfile.TemporaryDirectory()
        cls.addClassCleanup(pasta.cleanup)
        cls.binario = Path(pasta.name) / "agenda.exe"
        fonte = Path(__file__).resolve().parent / "agendamento_avl.cpp"
        subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", str(fonte),
                        "-o", str(cls.binario)], check=True)

    def executar(self, entradas):
        return subprocess.run([str(self.binario)], input=entradas + "2\n3\n",
                              text=True, capture_output=True, timeout=5, check=True).stdout

    def test_conflitos(self):
        for inicio, fim in [("09:59", "10:01"), ("10:25", "10:50"),
                            ("10:00", "11:00"), ("09:00", "18:00")]:
            with self.subTest(inicio=inicio, fim=fim):
                saida = self.executar(f"1\nTeste\n{inicio}\n{fim}\n")
                self.assertIn("Conflito", saida)
                self.assertNotIn("| Teste", saida)

    def test_limites_e_ordem(self):
        saida = self.executar("1\nDepois\n11:00\n12:00\n1\nAntes\n09:00\n10:00\n")
        self.assertEqual(saida.count("sucesso"), 2)
        nomes = [linha.split("| ")[1] for linha in saida.splitlines() if "| " in linha]
        self.assertEqual(nomes, ["Antes", "Daily Standup", "Depois", "Planejamento Trimestral"])

    def test_intervalos_invalidos(self):
        for inicio in ["14:00", "15:00", "25:00", "12:61"]:
            with self.subTest(inicio=inicio):
                self.assertIn("Horario invalido", self.executar(f"1\nTeste\n{inicio}\n14:00\n"))


if __name__ == "__main__":
    unittest.main()
