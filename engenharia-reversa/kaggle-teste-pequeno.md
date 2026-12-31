# Teste pequeno Kaggle — dataset privado legítimo (roteiro)

Objetivo: provar a rota de armazenamento de projeto no Kaggle
(conta `mikaelkenedymota`) sem cartão e sem depender do Google.

## Estado real registrado (30/12/2026)

- Private Datasets: 0 B / 214,75 GB na tela de configurações
  (documentação: até 200 GB por dataset / total privado).
- Private Models: 0 B / 214,75 GB.
- Notebook público pausado por ordem do Mikael ("esqueça notebook").
- Kaggle é nuvem de projeto de dados/IA, **não** backup pessoal
  genérico disfarçado. Uso legítimo, com manifesto.

## Roteiro do teste (executar só com OK no conteúdo exato)

1. Preparar no Samuel um dataset privado pequeno e legítimo:
   README + manifesto (origem, direito de uso, tamanhos, SHA-256).
   Candidato: saída do `cloud_mapa.py` + `manifesto-exemplo.json`.
2. Mostrar o conteúdo exato ao Mikael e aguardar o OK.
3. Subir como **privado** no Kaggle (nada público sem OK).
4. Baixar de volta e comparar SHA-256 arquivo a arquivo.
5. Remedir a quota em Settings e registrar antes/depois.
6. Registrar resultado (bytes, hashes, quota) neste repositório.

## Travas

- Sem cartão, sem compra, sem assinatura.
- Senha/token só no cofre seguro, nunca em chat/Git/print.
- Nada apagar em lugar nenhum por causa deste teste.
- Se o login do Kaggle pedir verificação, parar e alertar o Mikael.
