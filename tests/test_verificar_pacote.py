import os
import subprocess
import sys
import tempfile
import unittest

AQUI = os.path.dirname(__file__)
S = os.path.join(AQUI, "..", "scripts")
sys.path.insert(0, S)
import verificar_pacote as V

BOM = """# Pacote de património — Teste

## Itens
| # | Nome | Domínio | Grau | Fonte | Falta confirmar |
|---|---|---|---|---|---|
| 1 | Pião | jogo | `sec` | Museu | |
| 2 | Lenda X | oral | lenda | Livro | [confirmar: data] |

## Museum in a Suitcase
- Objeto: pião
- História (1 min, EN): This is a spinning top. It comes from my village.

## Jogo
"""


class TestVerificar(unittest.TestCase):
    def test_pacote_bom_sem_problemas(self):
        r = V.verificar(BOM)
        self.assertEqual(r["sem_grau"], [])
        self.assertEqual(r["historia_palavras"], 10)
        self.assertFalse(r["historia_longa"])
        self.assertEqual(r["por_confirmar"], 1)

    def test_item_sem_grau(self):
        t = BOM.replace("| 2 | Lenda X | oral | lenda |", "| 2 | Lenda X | oral | ? |")
        self.assertEqual(V.verificar(t)["sem_grau"], ["Lenda X"])

    def test_grau_com_intérprete_conta(self):
        t = BOM.replace("| `sec` |", "| oral, via intérprete |")
        self.assertEqual(V.verificar(t)["sem_grau"], [])

    def test_historia_longa(self):
        t = BOM.replace("It comes from my village.", "word " * 160)
        r = V.verificar(t)
        self.assertTrue(r["historia_longa"])

    def test_linha_de_comando(self):
        with tempfile.TemporaryDirectory() as d:
            f = os.path.join(d, "p.md")
            open(f, "w", encoding="utf-8").write(BOM.replace("| `sec` |", "| |"))
            r = subprocess.run([sys.executable, os.path.join(S, "verificar_pacote.py"), f],
                               capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertIn("Pião", r.stdout)

    def test_modelo_vazio_nao_rebenta(self):
        modelo = os.path.join(AQUI, "..", "templates", "pacote-patrimonio.md")
        r = V.verificar(open(modelo, encoding="utf-8").read())
        self.assertEqual(r["sem_grau"], [])


if __name__ == "__main__":
    unittest.main()
