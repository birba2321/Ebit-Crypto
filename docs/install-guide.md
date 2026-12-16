# Guida di installazione del prototipo Ebit

Questa guida riguarda il **simulatore desktop** presente nella repository. Non esiste un'app Ebit pubblicata su App Store o Google Play, né un APK ufficiale da installare.

## Requisiti

- Python 3.10 o superiore;
- Kivy;
- Matplotlib e il relativo componente per Kivy usato dal prototipo;
- un ambiente desktop in grado di aprire una finestra grafica.

Le dipendenze non sono ancora raccolte in un file di requisiti definitivo: questa è una delle rifiniture previste. A seconda del sistema operativo, l'installazione di Kivy può richiedere passaggi specifici; fai riferimento alla documentazione ufficiale di Kivy per la tua piattaforma.

## Avvio

Dalla cartella principale della repository:

```bash
python wallet-app/ebit_app_advanced.py
```

Se il comando `python` non è disponibile, prova con `python3`.

## Che cosa aspettarsi

All'avvio si apre una finestra con saldo simulato, pulsanti per avviare e fermare il mining, storico dei blocchi e grafico delle ricompense.

Tieni presente che:

- blocchi e saldo vivono solo in memoria e si azzerano alla chiusura;
- non viene creato un wallet reale e non c'è una frase di recupero;
- le ricompense sono simulate e non hanno valore economico;
- il prototipo non si collega a una blockchain pubblica.

## Problemi comuni

- **Modulo mancante:** installa la libreria indicata dal messaggio di errore e riprova.
- **Finestra che non si apre:** verifica che Kivy sia installato per la stessa versione di Python usata per avviare lo script.
- **Grafico assente o errore Matplotlib:** il componente grafico è la parte più fragile del prototipo e potrebbe richiedere versioni compatibili di Kivy e Matplotlib.
