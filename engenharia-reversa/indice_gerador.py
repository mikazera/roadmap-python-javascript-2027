"""Gera o índice da pasta engenharia-reversa a partir dos arquivos reais.

Leitura reversa simples: lista nome, tamanho e tipo de cada arquivo da
pasta (sem __pycache__), em Markdown pt-BR. Só leitura, nada publica.
"""
from pathlib import Path

TIPOS = {".py": "código Python", ".md": "documento", ".json": "dados"}


def gerar_indice(pasta: Path) -> str:
    arquivos = sorted(
        p for p in pasta.iterdir()
        if p.is_file() and p.name not in ("__pycache__", "indice.md")
    )
    linhas = [
        "# Índice — engenharia-reversa",
        "",
        f"Total de arquivos: {len(arquivos)}",
        "",
        "| Arquivo | Tipo | Bytes |",
        "|---|---|---|",
    ]
    for p in arquivos:
        linhas.append(f"| `{p.name}` | {TIPOS.get(p.suffix, 'outro')} | {p.stat().st_size} |")
    linhas += ["", "Gerado por `indice_gerador.py` sobre os arquivos reais da pasta."]
    return "\n".join(linhas) + "\n"


if __name__ == "__main__":
    print(gerar_indice(Path(__file__).parent), end="")
