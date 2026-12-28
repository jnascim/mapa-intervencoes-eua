# 120 intervenções militares dos EUA no século XXI

Mapa-múndi animado, em português, das incursões, bombardeios e participações em operações conjuntas dos Estados Unidos, de janeiro de 2001 a 28 de dezembro de 2026.

O número 120 é a contagem de registros deste mapa, não um total oficial. Guerras aéreas longas aparecem como campanhas, com destaque para episódios marcantes.

![Mapa-múndi das intervenções militares dos EUA, com linha do tempo e painel lateral, em dezembro de 2026](mapa-intervencoes-16x9.png)

## Arquivos

- `mapa/index.html`: página, estilos e código da animação, sem bibliotecas externas
- `mapa/16x9.html`: versão em tela única, no formato 16:9, para apresentações
- `mapa-intervencoes-16x9.png`: imagem da versão 16:9 em 4K (3840 × 2160)
- `mapa/eventos.js`: os registros, com datas, coordenadas, tipo, parceiros, descrição e fonte
- `mapa/mundo.json`: contornos dos países, já projetados
- `scripts/gerar_mundo.py`: gera `mundo.json` a partir do world-atlas

## Ver no computador

```bash
python3 -m http.server 8347 --directory mapa
```

Depois, abra http://localhost:8347 para o mapa completo ou http://localhost:8347/16x9.html para a versão 16:9. Nela, clique no mapa ou use a barra de espaço para pausar, e acrescente `#fim` ao endereço para abrir parada na última data. Abrir os arquivos direto do disco não funciona, porque o navegador bloqueia a leitura de `mundo.json`.

## Refazer o mapa-base

```bash
curl -LO https://cdn.jsdelivr.net/npm/world-atlas@2.0.2/countries-50m.json
```

```bash
python3 scripts/gerar_mundo.py countries-50m.json mapa/mundo.json
```

## Fontes e limites

Cada registro traz o link da sua fonte, em sua maioria a Wikipédia em inglês, além de comunicados militares e imprensa. Nem todos os detalhes dos registros antigos foram conferidos individualmente. As posições são aproximadas. Mapa-base: Natural Earth, via world-atlas.

## Licença

Uso livre sob a [licença MIT](LICENSE), inclusive comercial, desde que o aviso de autoria seja mantido. As páginas citadas como fonte seguem as próprias licenças. Os contornos dos países vêm do Natural Earth, em domínio público, por meio do pacote world-atlas, de licença ISC.
