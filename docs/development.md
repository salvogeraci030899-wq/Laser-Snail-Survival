# Sviluppo

## Regole di lavoro

- Una modifica alla volta, provata sul dispositivo reale prima della successiva.
  Eccezione: giri tecnici esplicitamente commissionati come pacchetto.
- Prestazioni: una ottimizzazione sicura alla volta, senza perdita grafica,
  con prova su iPhone tra un passo e l'altro.
- Una cosa si fa bene e verificata, o si dichiara di non esserne in grado:
  niente rattoppi.
- Scala reale degli animali rispetto alla lumaca di 35 mm (formica 9 mm,
  bombardiere 15, vespa 25, ragno corpo 20/zampe 60, scarafaggio 38,
  rinoceronte 57, falena ali 76, ratto corpo 210 mm senza coda).
- Font del gioco per tutto il testo visibile, valori e tasti inclusi.
- Niente alone verde sotto la lumaca, niente particelle puntiformi economiche;
  fuoco, esplosioni e fumo restano.

## Verifiche prima di pubblicare

1. Ogni riferimento dinamico agli asset è mappato; nessun prefisso irrisolto.
2. Manifest e le 5 icone PNG reali rispondono 200 `image/png`.
3. Sintassi dello script principale valida (`node --check`).
4. Controllo integrità: `python3 tools/check-build.py`.
5. Dopo il deploy: hash di `index.html` e dei frammenti dello script
   principale uguali tra locale e live.
