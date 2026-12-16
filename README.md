# Ebit — simulatore educativo per valutare i rischi del mining

Ebit è un **prototipo sperimentale** per chi sta pensando di entrare nel mondo del mining e vuole capire, prima di spendere soldi, quali costi e rischi possono trasformare ricompense apparentemente attraenti in una perdita.

Il progetto combina una simulazione visiva di blocchi e ricompense con un calcolatore che mette in primo piano elettricità, hardware, commissioni, fermi, punto di pareggio e scenari sfavorevoli.

> **Stato del progetto:** Ebit non è una criptovaluta spendibile. Non esiste una rete pubblica, un token negoziabile, un wallet con chiavi crittografiche o un'app mobile pubblicata. I saldi mostrati dal prototipo sono numeri di una simulazione locale e non hanno valore economico. Il calcolatore è uno strumento educativo, non una previsione di guadagno né un consiglio finanziario.

## La domanda che Ebit aiuta a porsi

Non soltanto “quanto posso guadagnare?”, ma:

- quanto devo incassare ogni giorno per coprire elettricità e costi?
- in quanto tempo recupero il costo dell'hardware, se ci riesco?
- che cosa succede se le ricompense perdono il 30% o il 50% del loro valore?
- quali segnali indicano che una proposta di mining o cloud mining è troppo bella per essere vera?

La [guida alla valutazione dei rischi](docs/risk-guide.md) spiega il metodo e contiene una checklist da usare prima di spendere.

## Che cosa contiene davvero questa repository

```text
Ebit-Crypto/
├── README.md
├── whitepaper.md
├── docs/
│   ├── install-guide.md
│   ├── mining-guide.md
│   └── risk-guide.md
├── smart-contracts/
│   ├── README.md
│   ├── governance.sol
│   └── staking.sol
├── tests/
│   └── test_risk_calculator.py
├── wallet-app/
│   ├── ebit_app_advanced.py
│   └── risk_calculator.py
├── .gitignore
└── LICENSE
```

- `wallet-app/risk_calculator.py` calcola costo elettrico, ricompense nette, punto di pareggio operativo, recupero stimato dell'hardware e uno scenario di stress con ricompense ridotte del 30%.
- `wallet-app/ebit_app_advanced.py` è l'interfaccia grafica Kivy del calcolatore: raccoglie consumo, prezzo dell'elettricità, ricompense attese, costo hardware, commissioni e fermi, poi mostra costi, pareggio, recupero dell'hardware e scenario di stress.
- `smart-contracts/` contiene due contratti Solidity di studio, uno per lo staking e uno per una governance semplificata. **Non sono stati sottoposti ad audit e non vanno distribuiti su una rete reale con fondi veri.**
- `whitepaper.md` descrive l'idea originale, il cambio di direzione e ciò che resta soltanto un concept.
- `docs/` contiene le guide per installare il prototipo, capire la simulazione e valutare i rischi.

## Esempio rapido

Una macchina da 3.000 W, con elettricità a 0,30 €/kWh, costa 21,60 € al giorno solo di corrente. Se le ricompense valgono 15 € al giorno, il risultato operativo è già negativo prima di contare l'hardware.

```bash
python wallet-app/risk_calculator.py \
  --hardware-cost 3000 \
  --power-watts 3000 \
  --electricity-price 0.30 \
  --daily-reward-value 15
```

## Avvio del simulatore visivo

Il prototipo grafico richiede Python e Kivy. Le dipendenze non sono ancora raccolte in un file di requisiti definitivo, quindi l'installazione può richiedere qualche aggiustamento a seconda del sistema operativo. Il calcolatore da riga di comando usa invece solo la libreria standard di Python.

```bash
python wallet-app/ebit_app_advanced.py
```

Per i dettagli vedi la [guida di installazione](docs/install-guide.md) e la [guida al mining simulato](docs/mining-guide.md).

## Che cosa non è implementato

- consenso distribuito tra più nodi e algoritmo Proof of Efficiency;
- transazioni tra utenti, firme digitali e gestione sicura delle chiavi;
- persistenza di blocchi e saldi tra un avvio e l'altro;
- dati di mercato in tempo reale o previsioni di redditività;
- app Android/iOS, testnet, mainnet o quotazione su exchange.

## Possibili prossimi passi

1. Aggiungere scenari guidati per principianti e una checklist anti-truffa interattiva.
2. Rendere riproducibile l'installazione con requisiti e istruzioni verificate.
3. Ampliare i test automatici e verificare l'interfaccia su sistemi operativi diversi.

## Licenza

Questo progetto è distribuito sotto licenza MIT. Vedi [LICENSE](LICENSE).
