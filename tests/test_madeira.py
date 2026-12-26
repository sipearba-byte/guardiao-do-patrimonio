import re
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FICHEIROS = ("madeira-natal.md", "madeira-falar.md", "portugal-mapa.md")


def ler(nome):
    return (RAIZ / "references" / nome).read_text(encoding="utf-8")


class Madeira(unittest.TestCase):
    def test_todas_as_citacoes_existem_nas_fontes(self):
        for nome in FICHEIROS:
            corpo, fontes = ler(nome).split("\n## Fontes\n")
            numeros = {int(n) for n in re.findall(r"^(\d+)\. ", fontes, re.M)}
            citados = {int(n) for n in re.findall(r"\[(\d+)\]", corpo)}
            self.assertEqual(citados - numeros, set(), nome)
            for linha in fontes.strip().splitlines():
                self.assertIn("http", linha, nome)

    def test_linhas_das_tabelas_de_calendario_e_sotaque_tem_grau(self):
        for nome, cab in (("madeira-natal.md", "| Quando |"), ("madeira-falar.md", "| Traço |"),
                          ("portugal-mapa.md", "| Região |"), ("portugal-mapa.md", "| Zona | Traço |")):
            linhas = ler(nome).split(cab)[1].split("\n\n")[0].splitlines()[2:]
            self.assertTrue(linhas)
            for linha in linhas:
                self.assertRegex(linha, r"`(doc|sec|pop|nc)`", nome)

    def test_referencias_no_skill_existem(self):
        skill = (RAIZ / "SKILL.md").read_text(encoding="utf-8")
        for caminho in re.findall(r"`(references/[\w-]+\.md)`", skill):
            self.assertTrue((RAIZ / caminho).is_file(), caminho)


if __name__ == "__main__":
    unittest.main()
