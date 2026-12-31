"""Auditoria defensiva do próprio repositório — Mikael / Samuel.

Varre pasta local: arquivo grande demais pro GitHub, padrão de
segredo e README ausente/velho. Só leitura, nada apaga nem publica.
"""
from __future__ import annotations
import time
from pathlib import Path
from cloud_mapa import cabe_no_github, contem_segredo

IGNORAR = {".git", "__pycache__", "node_modules"}
TEXTO = {".py", ".md", ".txt", ".json", ".js", ".yml", ".yaml", ".toml", ".cfg"}

def auditar(raiz: str | Path, readme_dias: int = 90, agora: float | None = None) -> dict:
    raiz = Path(raiz); agora = agora or time.time()
    grandes, segredos, arquivos = [], [], 0
    for p in sorted(raiz.rglob("*")):
        if any(parte in IGNORAR for parte in p.parts) or not p.is_file():
            continue
        arquivos += 1
        if not cabe_no_github(p.stat().st_size):
            grandes.append(str(p.relative_to(raiz)))
        if p.suffix.lower() in TEXTO and p.stat().st_size <= 2_000_000:
            if contem_segredo(p.read_text(errors="ignore")):
                segredos.append(str(p.relative_to(raiz)))
    readme = raiz / "README.md"
    readme_estado = "ausente" if not readme.exists() else (
        "velho" if agora - readme.stat().st_mtime > readme_dias * 86400 else "ok")
    return {"arquivos": arquivos, "grandes": grandes, "segredos": segredos,
            "readme": readme_estado, "aprovado": not grandes and not segredos and readme_estado == "ok"}

if __name__ == "__main__":
    import json, sys
    print(json.dumps(auditar(sys.argv[1] if len(sys.argv) > 1 else "."), ensure_ascii=False, indent=2))
