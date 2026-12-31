import hashlib
import tempfile
import unittest
from pathlib import Path

from cloud_mapa import cabe_no_github, contem_segredo, manifesto, onde_mora, sha256_arquivo


class TestCloudMapa(unittest.TestCase):
    def test_camadas(self):
        self.assertEqual(onde_mora("foto_pessoal"), "google_pessoal")
        self.assertEqual(onde_mora("dataset_projeto"), "kaggle_projeto")
        self.assertEqual(onde_mora("codigo"), "github_codigo")
        self.assertEqual(onde_mora("segredo"), "cofre")
        self.assertEqual(onde_mora("desconhecido"), "samuel_copia")

    def test_hash_e_manifesto(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "amostra.txt"
            p.write_bytes(b"mikael samuel cloud")
            esperado = hashlib.sha256(b"mikael samuel cloud").hexdigest()
            self.assertEqual(sha256_arquivo(p), esperado)
            m = manifesto("amostra.txt", "documentacao", p.stat().st_size, esperado)
            self.assertEqual(m["camada"], "github_codigo")
            self.assertFalse(m["cartao"])
            self.assertFalse(m["publicar_sem_ok"])

    def test_manifesto_invalido(self):
        with self.assertRaises(ValueError):
            manifesto("x", "codigo", -1, "0" * 64)
        with self.assertRaises(ValueError):
            manifesto("x", "codigo", 1, "nao-e-hash")

    def test_segredo_e_limite(self):
        self.assertFalse(contem_segredo("texto limpo de estudo"))
        self.assertTrue(contem_segredo("gh" + "p_" + "A" * 24))
        self.assertTrue(cabe_no_github(1024))
        self.assertFalse(cabe_no_github(101 * 1024 * 1024))


if __name__ == "__main__":
    unittest.main()
