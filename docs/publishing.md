# Pubblicazione su GitHub Pages

La pubblicazione avviene solo su richiesta esplicita del proprietario, completa
in un colpo solo, asset inclusi, senza tagli di qualità per dimensione.

## Procedura

1. Esportare lo Space di sviluppo e generare la build (`index.html` + `assets/`).
2. Incrementare la cache `laser-snail-vAAAAMMGGx`.
3. Salvare un backup locale della versione precedente.
4. Confrontare i file pubblicabili (`.b64`, `.b64.N`, `.webmanifest`, icone PNG
   reali) con la versione precedente e pubblicare solo le differenze,
   con `index.html` **per ultimo**.
5. Batch di push non oltre circa 3,5 MB ciascuno.
6. Verificare live: pagina `?v=N` 200, cache nuova, hash index e frammenti
   script uguali ai locali, manifest e icone 200.

## Trappole note

- I PNG binari non passano dal push testuale: le icone PWA reali vanno caricate
  come file binari veri in `assets/` e non vanno rinominate.
- Se un push sembra interrotto, controllare gli hash live prima di ripeterlo.
- Le vecchie chiavi cache della musica possono risultare "mancanti": sono solo
  chiavi di migrazione, innocue.
- I file asset obsoleti delle versioni precedenti vanno rimossi solo dopo
  verifica completa dei riferimenti della build corrente.
