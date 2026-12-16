# Ebit — simulatore educativo di blockchain e mining

Ebit è un **prototipo sperimentale** nato per studiare, in modo semplice e visivo, come possono funzionare una blockchain elementare, la creazione di blocchi e l'assegnazione di ricompense simulate.

> **Stato del progetto:** Ebit non è una criptovaluta spendibile. Non esiste una rete pubblica, un token negoziabile, un wallet con chiavi crittografiche o un'app mobile pubblicata. I saldi mostrati dal prototipo sono numeri di una simulazione locale e non hanno valore economico.

## Che cosa contiene davvero questa repository

```text
Ebit-Crypto/
├── README.md
├── whitepaper.md
├── docs/
│   ├── install-guide.md
│   └── mining-guide.md
├── smart-contracts/
│   ├── README.md
│   ├── governance.sol
│   └── staking.sol
├── wallet-app/
│   └── ebit_app_advanced.py
├── .gitignore
└── LICENSE
```

- `wallet-app/ebit_app_advanced.py` è un prototipo desktop con interfaccia Kivy: crea blocchi in memoria, assegna una ricompensa simulata e mostra saldo, storico e grafico.
- `smart-contracts/` contiene due contratti Solidity di studio, uno per lo staking e uno per una governance semplificata. **Non sono stati sottoposti ad audit e non vanno distribuiti su una rete reale con fondi veri.**
- `whitepaper.md` descrive l'idea originale e distingue ciò che è stato realizzato da ciò che resta soltanto un concept.
- `docs/` contiene le guide per avviare e usare il simulatore.

## Che cosa non è ancora implementato

- consenso distribuito tra più nodi e algoritmo Proof of Efficiency;
- transazioni tra utenti, firme digitali e gestione sicura delle chiavi;
- persistenza di blocchi e saldi tra un avvio e l'altro;
- protezione contro bot, emulatori e account multipli;
- app Android/iOS, testnet, mainnet o quotazione su exchange.

Questi limiti sono parte del punto di partenza: il progetto serve a imparare e a mostrare un'idea, non a promettere guadagni.

## Avvio rapido del prototipo

Il prototipo richiede Python e le librerie Kivy e Matplotlib. Le dipendenze non sono ancora raccolte in un file di requisiti definitivo, quindi l'installazione può richiedere qualche aggiustamento a seconda del sistema operativo.

```bash
python wallet-app/ebit_app_advanced.py
```

Per i dettagli vedi la [guida di installazione](docs/install-guide.md) e la [guida al mining simulato](docs/mining-guide.md).

## Possibili prossimi passi

1. Rendere riproducibile l'installazione con requisiti e istruzioni verificate.
2. Separare la logica della blockchain dall'interfaccia e aggiungere test automatici.
3. Salvare blocchi e saldo in locale in modo trasparente.
4. Solo dopo aver validato l'interesse per il prototipo, valutare una versione a punti o su testnet, senza denaro vero.

## Licenza

Questo progetto è distribuito sotto licenza MIT. Vedi [LICENSE](LICENSE).
