# Smart contract di studio

Questa cartella contiene due esempi Solidity creati per studiare concetti di base:

- `staking.sol` — deposito, calcolo semplificato di una ricompensa e prelievo;
- `governance.sol` — proposte, voti ed esecuzione dopo una soglia di voti.

## Avvertenza

**Questi contratti non sono stati sottoposti ad audit e non vanno distribuiti su una rete reale con fondi veri.**

Limiti noti:

- nello staking, le ricompense vengono pagate dal saldo del contratto senza una fonte di finanziamento definita;
- un nuovo deposito nello staking aggiorna l'orario di inizio e può far perdere il tempo già maturato;
- la governance non prevede scadenze, quorum proporzionale o azioni reali da eseguire;
- mancano test automatici e una revisione di sicurezza.

Vanno letti come materiale didattico e punto di partenza per esercizi, non come componenti pronti per un lancio.
