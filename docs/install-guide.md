# Guida di installazione del prototipo PrimaDiMinare

Questa guida riguarda il **simulatore desktop per valutare i rischi del mining** presente nella repository. Non esiste un'app PrimaDiMinare pubblicata su App Store o Google Play, né un APK ufficiale da installare.

## Requisiti

Per il calcolatore da riga di comando:

- Python 3.10 o superiore;
- nessuna libreria esterna.

Per l'interfaccia grafica:

- Python 3.10 o superiore;
- Kivy;
- un ambiente desktop in grado di aprire una finestra grafica.

Le dipendenze dell'interfaccia non sono ancora raccolte in un file di requisiti definitivo. A seconda del sistema operativo, l'installazione di Kivy può richiedere passaggi specifici; fai riferimento alla documentazione ufficiale di Kivy per la tua piattaforma.

## Avvio dell'interfaccia grafica

Dalla cartella principale della repository:

```bash
python app/prima_di_minare.py
```

Se il comando `python` non è disponibile, prova con `python3`.

La schermata si apre con un esempio già compilato: macchina da 3.000 W, elettricità a 0,30 €/kWh, ricompense attese da 15 € al giorno e hardware da 3.000 €. Il risultato mostra subito una perdita operativa, perché il solo costo elettrico è 21,60 € al giorno.

Puoi modificare:

- consumo della macchina;
- prezzo dell'elettricità;
- ricompense attese;
- costo dell'hardware;
- commissione della pool;
- giorni di fermo stimati in un anno.

I risultati si aggiornano mentre scrivi e includono costo elettrico, ricompense nette, risultato giornaliero, punto di pareggio, recupero dell'hardware e scenario con ricompense ridotte del 30%.

## Avvio da riga di comando

```bash
python app/risk_calculator.py \
  --hardware-cost 3000 \
  --power-watts 3000 \
  --electricity-price 0.30 \
  --daily-reward-value 15
```

## Che cosa aspettarsi

- Non viene creato un wallet reale e non c'è una frase di recupero.
- Il programma non si collega a una blockchain o a una mining pool.
- I dati inseriti restano nella finestra e non vengono salvati.
- I risultati dipendono interamente dalle ipotesi inserite: non sono previsioni di guadagno.

## Problemi comuni

- **Modulo Kivy mancante:** installa Kivy per la stessa versione di Python usata per avviare lo script, oppure usa il calcolatore da riga di comando.
- **Finestra che non si apre:** verifica che l'ambiente desktop e Kivy siano configurati correttamente.
- **Risultato inatteso:** controlla unità di misura e virgola decimale; il prezzo elettrico va inserito in euro per kWh, non per MWh.
