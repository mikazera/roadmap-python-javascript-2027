"""Engenharia reversa cloud defensiva — Mikael / Samuel.

Mapeia onde cada arquivo mora (Google pessoal, Kaggle projeto,
GitHub código, Samuel cópia verificada) sem burlar quota,
sem cartão e sem segredo em arquivo.
"""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

CAMADAS = {
    "google_pessoal": "Drive + Gmail + Fotos, quota compartilhada",
    "kaggle_projeto": "dataset/modelo de projeto com manifesto",
    "github_codigo": "código, documentação e manifesto pequeno",
    "samuel_copia": "cópia verificada, hash e laboratório",
    "cofre": "senha/token/chave só no cofre seguro",
}

# Padrões genéricos de segredo para auditoria defensiva do próprio repo.
PADROES_SEGREDO = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
]


def onde_mora(tipo: str) -> str:
    """Decide a camada certa; tipo desconhecido fica no Samuel."""
    tabela = {
        "foto_pessoal": "google_pessoal",
        "video_pessoal": "google_pessoal",
        "email": "google_pessoal",
        "dataset_projeto": "kaggle_projeto",
        "modelo_ia": "kaggle_projeto",
        "codigo": "github_codigo",
        "documentacao": "github_codigo",
        "manifesto": "github_codigo",
        "copia_verificada": "samuel_copia",
        "segredo": "cofre",
    }
    return tabela.get(tipo, "samuel_copia")


def sha256_arquivo(caminho: str | Path) -> str:
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        for bloco in iter(lambda: f.read(1024 * 1024), b""):
            h.update(bloco)
    return h.hexdigest()


def manifesto(nome: str, tipo: str, tamanho_bytes: int, sha256: str) -> dict:
    """Manifesto sem dado pessoal: só projeto, tipo, tamanho e hash."""
    if tamanho_bytes < 0:
        raise ValueError("tamanho negativo")
    if not re.fullmatch(r"[0-9a-f]{64}", sha256):
        raise ValueError("sha256 inválido")
    return {
        "nome": nome,
        "tipo": tipo,
        "camada": onde_mora(tipo),
        "tamanho_bytes": tamanho_bytes,
        "sha256": sha256,
        "cartao": False,
        "publicar_sem_ok": False,
    }


def contem_segredo(texto: str) -> bool:
    return any(p.search(texto) for p in PADROES_SEGREDO)


def cabe_no_github(tamanho_bytes: int, limite_mib: int = 100) -> bool:
    """Arquivo comum do GitHub: até 100 MiB. Mídia grande não é drive."""
    return 0 <= tamanho_bytes <= limite_mib * 1024 * 1024
