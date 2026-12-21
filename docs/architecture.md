# Architettura della build

Questo repository contiene la **build pubblicata** del gioco, non il sorgente
di lavoro. Il sorgente vive nello Space di sviluppo; da lì viene esportata la
pagina e generata questa build.

## Struttura

```
index.html   Boot loader: carica in ordine Three.js, decoder Meshopt e script principale
assets/      Asset del gioco
docs/        Questa documentazione
licenses/    Note licenze
tools/       Controllo integrità (check-build.py)
```

## Asset

- Gli asset binari (modelli GLB, immagini, audio) sono pubblicati come file
  `.b64` (base64) e ricostruiti nel browser; i file oltre 450.000 byte sono
  divisi in frammenti `.b64.1`, `.b64.2`, … con mappa dei frammenti in
  `index.html`.
- Le **icone PWA** fanno eccezione: sono PNG reali con nomi letterali
  (`apple-touch-icon-20261219.png`, `icon-192-20261219.png`,
  `icon-512-20261219.png`, `icon-maskable-512-20261219.png`,
  `favicon-64-20261219.png`) più `manifest.webmanifest`, perché iOS richiede
  file veri raggiungibili.
- I riferimenti agli asset in `index.html` devono restare **letterali**:
  percorsi costruiti dinamicamente hanno già rotto radar e icone su Pages/PWA.

## Cache

La cache interna si chiama `laser-snail-vAAAAMMGGx` e va incrementata a ogni
pubblicazione. La musica usa una cache stabile separata, indipendente dalla
versione.

## Tecnologia

Three.js (WebGL), audio WebAudio + elementi audio HTML per la musica,
salvataggi in localStorage (record, sbloccabili, statistiche, opzioni).
Controlli touch, tastiera, mouse e gamepad. Verticale e orizzontale alla pari.
