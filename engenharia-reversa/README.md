# Engenharia Reversa Defensiva Educacional — Mikael

31/12/2026, São Paulo, Brasil. Samuel coordena, Mikael comanda.

## Regra central

Estudar como sistema funciona para defender, aprender e construir. Sem burlar proteção, sem malware, sem acesso indevido, sem quebrar licença, sem invadir conta/servidor de terceiro.

## Estrutura

1. Alvo próprio ou autorizado: código nosso, app nosso, arquivo de treino, CTF, laboratório.
2. Pergunta clara: o que queremos entender? formato, fluxo, segurança, desempenho.
3. Cópia e hash: trabalhar na cópia, registrar SHA-256, original intocado.
4. Análise estática: ler sem executar.
5. Análise dinâmica: executar só em laboratório isolado.
6. Relatório: achado, evidência, risco, correção, próximo passo.
7. Correção/defesa: aplicar no nosso projeto, testar de novo.

## Ferramentas gratuitas

- Ghidra: descompilador, análise binário.
- radare2 / rizin: análise terminal.
- strings, file, sha256sum: triagem rápida Linux.
- Wireshark: rede no nosso laboratório.
- Burp Suite Community / OWASP ZAP: web/API autorizada.
- Python: scripts de leitura, parser, automação.
- VS Code / Brave DevTools: web própria.
- Docker/VM: laboratório isolado.

## Fluxo binário

file -> hash -> strings -> imports/libs -> Ghidra funções -> fluxo entrada/saída -> hipótese -> teste laboratório -> relatório defesa.

## Fluxo web

DevTools rede -> HTML/JS público -> API própria/autorizada -> headers/status -> entrada validada? -> erro seguro? -> relatório correção.

## Fluxo API

Documentação -> autenticação própria -> requisição teste -> limite taxa -> validação -> log sem segredo -> relatório.

## Laboratório seguro

- VM/container sem dado pessoal, rede isolada quando executar desconhecido.
- Snapshot antes, cópia depois.
- Senha/token só cofre seguro, nunca relatório/print/Git.
- Nada executar arquivo suspeito no computador principal.
- Parada é parada.

## Próximos alvos possíveis

1. Nosso script Python/JavaScript: mapa funções e fluxo.
2. Extensão Samuel-Brave-Hermes local: permissões e mensagens.
3. Extensão nuvem Samuel local: painel e regras.
4. Site Central Samuel: HTML/JS, desempenho, acessibilidade.
5. CTF iniciante autorizado: crackme educacional.
6. API própria de teste: validação e limite.
7. Vídeo IA pipeline: entrada, legenda, saída, erro.

## Métricas reais

0 invasão, 0 malware, 0 proteção burlada. Aprendizado com alvo autorizado.
