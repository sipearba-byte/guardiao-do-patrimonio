# Guardião do Património

Uma skill do Claude para recolher, explicar e organizar o património cultural de uma terra (lendas, histórias, jogos tradicionais, comida e bebida, festas, ofícios, canções), com foco em Portugal e adaptável a outros países.

**Ideia central:** cada item diz de onde vem e com que fiabilidade (`doc`, `sec`, `oral`, `pop`, `lenda`, `nc`). Nada inventado passa por tradição.

## Conteúdo
- `SKILL.md` — a skill.
- `references/` — fontes em Portugal, ética e consentimento, outros países, pacote para intercâmbios.
- `templates/` — ficha de item, guião de entrevista, pacote de património.
- `examples/madeira-v0.md` — teste com a Madeira.
- `evals/trigger-queries.json` — frases que devem e não devem ativar a skill.

## Estado
Versão 0.8.0 (26 dez 2026). Nenhum dado de pessoas ou famílias neste repositório.

## Ligação a outra skill
Para genealogia, usa `genealogia-portuguesa`.

## Testes
`python3 -m unittest discover -s tests` (só biblioteca padrão).

## Alterações
- **0.8.0:** piloto de tradições e falares: `references/madeira-natal.md`, `madeira-falar.md`, `recolher-na-familia.md`, `alargar-portugal.md`, `portugal-mapa.md`, fontes por país, perguntas de casa e de origem, guia do animador, `evals/perguntas-europa.md`; 15 perguntas com resposta em `evals/perguntas-respostas.md`; testes que exigem grau e fonte.
- **0.7.0:** alargada a qualquer terra da Europa: `references/onde-procurar-europa.md` (UNESCO, mapa de inventários digitais, Europeana, inventários nacionais, receita de 15 minutos, fotos com licença); `references/madeira-historias.md` (levadas e «chavelha», cada afirmação com a fonte e o grau); tabela de referências no `SKILL.md`; 3 frases de disparo novas.
- **0.6.0:** regras renumeradas de 1 a 12 e limpas (restos de testes antigos fora); regra nova sobre partilhar entre culturas sem disputar donos; passo 7 do fluxo (entrevistar, comparar e legendar num intercâmbio); `references/pacote-erasmus.md` com modelos prontos em inglês para cada peça, comparação entre países e diário/Youthpass (8 competências-chave); referência nova `intercambio-entrevistas-e-legendas.md`; Turquia atualizada com a página da UNESCO (36 elementos, baklava, feltro, iogurte e transumância em dez 2026); script `scripts/verificar_pacote.py` com testes; tabela de comparação no modelo de pacote; 4 frases de disparo novas.
- **0.5.4:** consentimento da comunidade, riscos da transcrição por IA, nota legal (a confirmar), correção da Turquia e da OHA.
