# Guida alla simulazione dei rischi del mining

PrimaDiMinare non mina davvero e non assegna ricompense reali. La sua schermata principale serve a confrontare le ricompense attese con i costi che spesso vengono dimenticati: elettricità, hardware, commissioni e fermi.

## Come usare la schermata

1. Avvia il prototipo seguendo la [guida di installazione](install-guide.md).
2. Inserisci il consumo reale della macchina in watt.
3. Inserisci il prezzo dell'elettricità che paghi davvero, in euro per kWh.
4. Inserisci il valore giornaliero delle ricompense che ti aspetti, senza darlo per garantito.
5. Aggiungi costo dell'hardware, commissione della pool e giorni di fermo stimati.
6. Leggi il risultato operativo e il punto di pareggio prima di guardare a eventuali guadagni.

## Come leggere i risultati

- **Costo elettrico giornaliero:** quanto spendi solo per tenere accesa la macchina.
- **Ricompense nette giornaliere:** ricompense attese dopo commissione della pool e fermi stimati.
- **Risultato operativo giornaliero:** ricompense nette meno elettricità. Se è negativo, lo scenario perde denaro ogni giorno.
- **Pareggio operativo:** valore lordo minimo delle ricompense per coprire i costi operativi considerati.
- **Recupero dell'hardware:** tempo stimato per ripagare la macchina con il risultato operativo; se il risultato è negativo, l'hardware non viene recuperato.
- **Scenario di stress:** risultato se le ricompense perdono il 30% del loro valore, per esempio per calo di prezzo o aumento di difficoltà.

## Esempio

Con una macchina da 3.000 W, elettricità a 0,30 €/kWh e ricompense attese da 15 € al giorno:

- elettricità: **21,60 € al giorno**;
- risultato operativo: **-6,60 € al giorno**;
- pareggio: servono ricompense lorde di almeno **21,60 € al giorno**;
- con ricompense ridotte del 30%, la perdita operativa sale a **11,10 € al giorno**.

In questo scenario comprare la macchina non ha senso economico, anche prima di contare manutenzione, guasti e perdita di valore dell'hardware.

## Limiti da conoscere

- I dati di partenza sono ipotesi dell'utente, non dati di mercato in tempo reale.
- Prezzo delle monete, difficoltà, commissioni e costi elettrici possono cambiare.
- Il calcolatore semplifica fermi e commissioni e non include tasse o consulenza legale.
- Un risultato positivo in uno scenario ottimistico non significa che il mining sia conveniente o sicuro.

Per il metodo completo e la checklist prima di spendere, leggi la [guida alla valutazione dei rischi](risk-guide.md).
