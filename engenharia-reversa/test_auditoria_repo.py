import os, tempfile, time, unittest
from pathlib import Path
from auditoria_repo import auditar

class TestAuditoria(unittest.TestCase):
    def test_limpo_aprovado(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "README.md").write_text("# ok")
            Path(d, "a.py").write_text("x=1")
            r = auditar(d); self.assertTrue(r["aprovado"]); self.assertEqual(r["arquivos"], 2)
    def test_segredo_detectado(self):
        with tempfile.TemporaryDirectory() as d:
            Path(d, "README.md").write_text("# ok")
            Path(d, "b.txt").write_text("ghp_" + "A" * 30)
            r = auditar(d); self.assertEqual(r["segredos"], ["b.txt"]); self.assertFalse(r["aprovado"])
    def test_readme_ausente_e_velho(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(auditar(d)["readme"], "ausente")
            p = Path(d, "README.md"); p.write_text("# velho")
            velho = time.time() - 200 * 86400; os.utime(p, (velho, velho))
            self.assertEqual(auditar(d)["readme"], "velho")

if __name__ == "__main__":
    unittest.main()
