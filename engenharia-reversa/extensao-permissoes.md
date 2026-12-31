# Permissões das extensões locais — engenharia reversa defensiva

Leitura dos `manifest.json` reais das duas extensões locais do Mikael
(31/12/2026). Só análise: nada instalado, nada alterado.

## 1. Samuel — Ligação Brave Hermes (v0.1.0, MV3)

- `permissions`: `sidePanel`, `storage`, `activeTab`
- `host_permissions`: `http://127.0.0.1:8642/*` (só rede local)
- Leitura: painel lateral + guardar configuração local + ler a aba
  ativa só quando o dono clica. Sem `<all_urls>`, sem `tabs`,
  sem `cookies`, sem `webRequest`. Rede só para o Hermes local.
- Risco residual: se algo escutar na porta 8642 local, a extensão
  fala com ele. Mitigação: serviço local só do dono, sem expor porta.

## 2. Samuel — Armazenamento em Nuvem (v0.1.0, MV3)

- `permissions`: `sidePanel`, `storage`
- `host_permissions`: nenhum
- Leitura: painel informativo pt-BR (Google/GitHub/Kaggle/Samuel),
  sem rede automática, sem ler aba, sem cookie. Permissão mínima.
- Risco residual: dados do painel são estáticos/registrados; conferir
  números antes de afirmar quota atual.

## Regra de ouro (vale para qualquer extensão)

1. Permissão mínima: cada permissão precisa de motivo escrito.
2. Sem `<all_urls>` sem necessidade provada e OK do dono.
3. Sem segredo em código, `storage` ou print.
4. Instalação só no Brave do dono, com tela mostrada e OK dele.
5. Antes de instalar: reler o manifesto, comparar com esta ficha.

Estado real: as duas estão prontas localmente, **não instaladas**
no Brave pessoal do Mikael.
