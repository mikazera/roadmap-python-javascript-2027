# Engenharia Reversa Cloud Defensiva — Mikael

**Data:** 31/12/2026  
**Comando:** Mikael  
**Coordenação:** Samuel  
**Foco:** entender a arquitetura cloud que já usamos — Google, Kaggle, GitHub e Samuel — para defender contas, organizar armazenamento, respeitar quotas e construir sem cartão.

## Regra central

Engenharia reversa aqui é **defensiva e educacional**: mapear sistema próprio/autorizado, permissões, fluxos, limites e riscos para corrigir e construir melhor.

Não fazer:

- burlar proteção, quota, login, verificação, paywall ou limite de uso;
- criar contas múltiplas para somar quota;
- disfarçar backup pessoal de dataset/modelo/código;
- usar Kaggle/GitHub/Samuel como servidor permanente, endpoint público, mineração ou serviço comercial fora dos termos;
- extrair, publicar ou guardar senha, token, chave, cookie de sessão ou dado pessoal em arquivo, Git, print ou chat;
- apagar mídia sem cópia baixada, aberta e verificada por hash + OK de Mikael no escopo exato;
- cadastrar cartão, assinar plano ou aceitar cobrança sem aprovação explícita do valor exato. Regra atual: **sem cartão**.

## Mapa da arquitetura

```text
Mikael comanda
   |
Samuel coordena, verifica, registra e mostra a tela
   |
   +-- Google pessoal: Drive + Gmail + Fotos = 15 GB compartilhados
   |      +-- uso real: mídia pessoal, e-mail, documentos pessoais
   |      +-- estado 30/12/2026: 15,007/15 GiB, Drive 12 KB, peso no Fotos
   |
   +-- Kaggle mikaelkenedymota: nuvem de projeto de dados/IA
   |      +-- datasets privados: quota de projeto, tela 0/214,75 GB em 30/12/2026
   |      +-- models privados: quota de projeto, tela 0/214,75 GB em 30/12/2026
   |      +-- /kaggle/working: até 20 GB de saída salva por execução
   |      +-- computação CPU/GPU/TPU é temporária, não armazenamento permanente
   |
   +-- GitHub mikazera: código, documentação, manifesto e histórico
   |      +-- arquivo comum até 100 MiB; repositório ideal <1 GB, recomendado <5 GB
   |      +-- commit real preenche bloquinho verde; sem backdating/fake
   |
   +-- Samuel/workspace: cópia verificada, hash, fila, relatório e laboratório
          +-- cerca de 140 GB livres medidos em 30/12/2026
          +-- apoio operacional, não promessa de nuvem infinita/permanente
```

## Leitura reversa por camada

### 1. Identidade e permissão

Perguntas de defesa:

1. Qual conta está ativa?
2. Quem autorizou esta ação?
3. A permissão é de leitura, escrita, publicação ou exclusão?
4. A ação é reversível?
5. O conteúdo exato foi mostrado a Mikael quando publica/envia em nome dele?

Controles:

- senha/token/chave só no cofre seguro ou fluxo oficial da plataforma;
- login bloqueado não se força: usa recuperação oficial, aparelho/rede conhecidos e toque de Mikael;
- permissão de sessão não é permissão permanente ilimitada;
- publicar, abordar, enviar ou apagar exige OK no conteúdo/escopo exato, salvo ordem direta específica já dada para aquela ação;
- parada é parada: tarefas agendadas desativadas em 29/12/2026 não religam sem ordem explícita.

### 2. Google pessoal — Drive, Gmail e Fotos

**Função real:** nuvem pessoal.  
**Quota:** 15 GB no total, compartilhados.  
**Estado registrado:** 15,007/15 GiB em 30/12/2026 às 17:58 -03; Drive só 12 KB; peso no Fotos; Gmail pararia em 08/01/2027 se nada liberar.

Fluxo seguro:

1. Mikael libera login pelo cofre seguro ou assume o navegador.
2. Exportar só o Fotos em partes de 2 GB, com OK explícito.
3. Baixar para o Samuel.
4. Conferir tamanho, abertura e SHA-256 de cada parte.
5. Mostrar lista exata de remoção.
6. Só com novo OK, mover para lixeira do Fotos.
7. Remedir quota antes/depois e confirmar Gmail.

Risco principal: apagar antes de verificar cópia.  
Defesa: **download-first**. `VID_20261010_203256924.mp4` segue intocado até existir cópia verificada.

### 3. Kaggle — datasets, models e saída de execução

**Função real:** projeto de dados/IA, estudo e prova técnica.  
**Tela registrada em 30/12/2026:** Private Datasets 0 B/214,75 GB e Private Models 0 B/214,75 GB.  
**Documentação registrada:** limite de 200 GB por dataset e 200 GB no total de datasets privados; models privados também com quota própria de projeto. A tela da conta manda sobre artigo/resumo.  
**Saída:** `/kaggle/working` até 20 GB salvos por execução.  
**Computação:** CPU/GPU/TPU são temporárias; 330 GB da TPU é RAM da VM, não disco.

Fluxo legítimo:

1. Separar dado de projeto no Samuel.
2. Criar manifesto: projeto, origem, direito de uso, arquivos, tamanhos e SHA-256.
3. Mostrar conteúdo exato e aguardar OK.
4. Subir dataset/modelo privado pequeno de teste.
5. Baixar de volta.
6. Comparar hash.
7. Remedir quota e registrar.
8. Escalar em lotes somente se o teste fechar.

Teste de legitimidade: se não dá para explicar em uma frase qual projeto de dados/IA usa o arquivo, ele não entra no Kaggle.

Riscos:

- transformar Kaggle em backup pessoal disfarçado;
- publicar dado pessoal/documento/conversa/mídia sem direito de uso;
- depender de saída temporária como cofre;
- vender computação de cliente dentro da quota pessoal;
- prometer servidor permanente.

Defesa: manifesto, privado por padrão, hash, download de volta, quota remedida e uso ligado a projeto real.

### 4. GitHub — código e prova pública

**Função real:** código, documentação, automação, manifesto e histórico verificável.  
**Limites práticos:** arquivo comum até 100 MiB; repositório idealmente abaixo de 1 GB e fortemente recomendado abaixo de 5 GB.  
**Estado registrado:** perfil `mikazera`, 33 contribuições no último ano e 32 em 30/12/2026 na verificação das 18:24 -03; publicação `CENARIO-DIGITAL-MUNDO.md` verificada.

Fluxo seguro:

1. Preparar arquivo local.
2. Rodar teste quando for código.
3. Buscar segredo antes de publicar.
4. Mostrar conteúdo exato quando for publicação nova em nome de Mikael, salvo ordem direta específica.
5. Commit real, mensagem clara, sem backdating.
6. Verificar página publicada e mostrar a aba.

Riscos:

- vazar token/senha/chave em commit;
- subir mídia grande como se GitHub fosse drive;
- commit falso só para pintar bloquinho;
- publicar dado pessoal ou texto não aprovado.

Defesa: busca de segredos, arquivo pequeno, manifesto sem dado sensível, commit de trabalho real e verificação visual.

### 5. Samuel — laboratório e cópia verificada

**Função real:** organizar, baixar, verificar, testar, registrar e preparar publicação.  
**Espaço registrado:** cerca de 140 GB livres de 150 GB em 30/12/2026; workspace cerca de 8,1–8,2 GB.

Fluxo seguro:

1. Receber cópia.
2. Calcular SHA-256.
3. Abrir/testar arquivo.
4. Registrar origem, tamanho, hash e destino.
5. Preparar manifesto e fila.
6. Só então propor upload/publicação/remoção.

Risco principal: tratar espaço local como nuvem infinita ou cópia única de arquivo crítico.  
Defesa: dizer o limite plainamente, manter manifesto e não apagar origem sem cópia verificada + OK.

## Matriz de decisão: onde cada coisa mora

| Tipo de arquivo | Lugar certo | Não usar |
|---|---|---|
| Foto/vídeo pessoal | Google Fotos dentro dos 15 GB ou cópia verificada no Samuel | Kaggle disfarçado, GitHub como drive |
| E-mail e anexo pessoal | Gmail, com limpeza só por escopo aprovado | Apagar em massa para “resolver” quota sem medir |
| Dataset de projeto com manifesto | Kaggle privado | Drive cheio, GitHub com arquivo gigante |
| Modelo treinado/adaptado | Kaggle Models privado + código no GitHub | Backup pessoal renomeado |
| Código Python/JavaScript | GitHub `mikazera` | Kaggle como repositório principal |
| Manifesto, README, relatório | GitHub e/ou Samuel | Arquivo com segredo/dado pessoal |
| Saída de execução | Baixar do Kaggle para Samuel e verificar | Deixar só em `/kaggle/working` como cofre |
| Segredo | Cofre seguro/fluxo oficial | Chat, Git, notebook, print, relatório |

## Fluxo cloud completo, sem cartão

```text
1. Mikael dá comando e prioridade
2. Samuel mostra tela/aba e ponteiro
3. Identificar camada: Google pessoal, Kaggle projeto, GitHub código ou Samuel cópia
4. Conferir quota/permissão antes de agir
5. Preparar local com manifesto e hash
6. Mostrar conteúdo/escopo exato
7. Executar só com OK quando publica/envia/apaga
8. Baixar de volta ou reler página
9. Comparar hash/status/quota
10. Registrar resultado real, incluindo zero quando for zero
```

## Riscos e defesas

| Risco | Sinal | Defesa |
|---|---|---|
| Conta Google cheia | Gmail perto de parar, upload falhando | Download-first, exportação Fotos 2 GB, remediar quota |
| Login bloqueado | senha antiga, código temporariamente bloqueado | Cofre seguro, recuperação oficial, aparelho conhecido, sem chute |
| Quota mal lida | número de artigo diferente da tela | Tela da conta manda; remediar antes/depois |
| Uso fora dos termos | backup pessoal no Kaggle/GitHub | Manifesto de projeto, privado, direito de uso |
| Vazamento de segredo | token em código/print/log | Busca de segredos, cofre, revogar se vazar |
| Publicação errada | texto sobre Mikael quando era mundo/tecnologia | Show-first, corrigir arquivo e verificar tela |
| Falsa sensação de renda | tela aberta/proposta tratada como venda | Métrica real: abordagens, clientes e Pix separados |
| Cartão em checkout R$ 0 | plano “grátis” pedindo pagamento | Pular fase, buscar rota sem cartão |

## Experimentos defensivos permitidos

1. **Teste Kaggle pequeno:** dataset privado com README + manifesto + arquivo de projeto, baixar de volta e comparar SHA-256.
2. **Mapa de permissões:** listar onde cada conta está conectada, sem expor segredo.
3. **Auditoria GitHub:** buscar segredo, arquivo grande e README desatualizado nos repositórios próprios.
4. **Auditoria Samuel:** medir workspace, arquivos grandes, duplicados e cópias sem hash.
5. **Simulação de quota:** calcular quanto cabe em Google/Kaggle/GitHub/Samuel antes de mover arquivo.
6. **Revisão de extensão local:** permissões mínimas da extensão Samuel-Brave-Hermes e da extensão nuvem, sem instalar no Brave pessoal sem toque de Mikael.

## Estado real para não confundir

- Google pessoal cheio: **15,007/15 GiB** em 30/12/2026.
- Kaggle datasets/models privados: **0 B usados** na tela registrada em 30/12/2026.
- GitHub: código e publicação verificados; bloquinho só com commit real.
- Samuel: apoio com cerca de **140 GB livres** medidos em 30/12/2026.
- Produtos campeões: **0 abordagens, 0 clientes, R$ 0 Pix** até o registro mais recente.
- Nada nesta engenharia reversa autoriza burlar limite, invadir conta, publicar sem OK ou cadastrar cartão.

## Próximo passo recomendado

Executar o **teste Kaggle pequeno e legítimo** quando Mikael aprovar o conteúdo exato: manifesto no Samuel, upload privado, download de volta, comparação de hash e quota remedida. Em paralelo, destravar o Google pessoal pelo cofre seguro para exportação do Fotos em partes de 2 GB, sem apagar nada antes da cópia verificada.
