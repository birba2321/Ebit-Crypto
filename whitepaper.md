# Ebit — concept e stato del prototipo

**Stato:** prototipo educativo  
**Ultimo aggiornamento:** dicembre 2026

## 1. Idea originale

Ebit nasceva dall'idea di rendere il mining di una moneta digitale più accessibile, anche da dispositivi mobili, con un consumo energetico contenuto. L'algoritmo immaginato era chiamato **Proof of Efficiency (PoE)**: piccoli compiti distribuiti, ricompense proporzionali a partecipazione e affidabilità, e un'attenzione particolare all'impatto ambientale.

Questa resta la visione di partenza, ma non va confusa con ciò che il codice fa oggi.

## 2. Che cosa esiste oggi

La repository contiene:

- un calcolatore educativo che confronta ricompense, elettricità, hardware, commissioni, fermi e scenari sfavorevoli;
- un prototipo desktop in Python/Kivy che crea una catena di blocchi in memoria;
- una ricompensa simulata di 0,01 Ebit per blocco;
- una dashboard con saldo, storico dei blocchi e grafico;
- due smart contract Solidity di studio per staking e governance semplificata;
- guide introduttive al prototipo.

Il prototipo è utile per osservare concetti come blocco precedente, hash, saldo e ricompensa, senza usare denaro vero.

## 3. Che cosa non esiste ancora

Non sono implementati:

- una rete di nodi che raggiungono un consenso;
- l'algoritmo Proof of Efficiency;
- wallet reali con chiavi pubbliche/private e firme;
- transazioni tra utenti;
- salvataggio permanente della catena;
- difese contro bot, emulatori e identità multiple;
- un token distribuito, una testnet o una mainnet;
- app Android o iOS.

Di conseguenza, **gli Ebit mostrati dal simulatore non hanno valore economico** e non rappresentano una promessa di guadagno futuro.

## 4. Perché non lanciarla come moneta reale

Una moneta con valore richiederebbe molto più di un'interfaccia e di due contratti di esempio: sicurezza crittografica, audit indipendenti, manutenzione continua, una comunità di utenti, liquidità, assistenza e conformità alle regole applicabili alle criptoattività. Inoltre, ricompense ottenibili da telefono sarebbero un bersaglio immediato per bot ed emulatori.

Per questo il progetto viene ricondotto al suo ambito più onesto e sostenibile: **aiutare chi valuta il mining a riconoscere costi, rischi e promesse irrealistiche prima di spendere soldi**.

## 5. Direzione possibile

Se il prototipo verrà ripreso, i passi sensati sono, in ordine:

1. integrare costi e scenari di stress nell'interfaccia, accanto alle ricompense simulate;
2. aggiungere esempi guidati e una checklist anti-truffa per principianti;
3. installazione riproducibile e documentazione verificata;
4. separazione tra logica della blockchain e interfaccia grafica, con test automatici;
5. persistenza locale trasparente delle simulazioni, senza dati finanziari reali.

Non sono previste date di lancio, quotazioni o rendimenti.

## 6. Smart contract

I contratti in `smart-contracts/` sono esempi di studio. Presentano limiti noti e non sono stati sottoposti ad audit. In particolare, lo staking non definisce una fonte sostenibile per le ricompense e un nuovo deposito può azzerare il tempo già maturato; la governance è una semplificazione senza scadenze e quorum realistici.

Non distribuirli su una rete reale con fondi veri.
