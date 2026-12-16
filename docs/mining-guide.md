# Guida al mining simulato di Ebit

Nel prototipo Ebit, “minare” significa chiedere al programma di creare un nuovo blocco locale e assegnare una ricompensa simulata. Non viene svolto un lavoro crittografico competitivo e non viene generato valore economico.

## Come funziona la simulazione

1. Avvia il prototipo seguendo la [guida di installazione](install-guide.md).
2. Premi **Avvia Mining**.
3. Ogni due secondi circa, il programma aggiunge un blocco alla catena in memoria.
4. Per ogni blocco assegna **0,01 Ebit simulati** al miner configurato nel codice.
5. Saldo, storico e grafico si aggiornano nella finestra.
6. Premi **Ferma Mining** per interrompere la creazione di nuovi blocchi.

## Limiti da conoscere

- La catena esiste solo mentre il programma è aperto.
- Non ci sono altri nodi con cui raggiungere un consenso.
- L'hash del blocco serve a mostrare il collegamento con il blocco precedente, ma il nonce casuale non implementa Proof of Work né Proof of Efficiency.
- Premere più volte **Avvia Mining** può avviare più timer: è un difetto noto da correggere nella fase di rifinitura del codice.
- Gli Ebit accumulati non sono trasferibili e non hanno valore.

## Perché simularlo

La simulazione permette di osservare in sicurezza concetti di base — blocchi, hash, ricompense e crescita del saldo — prima di affrontare problemi molto più complessi come identità, sicurezza, consenso distribuito e prevenzione degli abusi.


## Dalla simulazione alla valutazione dei rischi

Vedere le ricompense crescere non basta per decidere se minare conviene. Prima di comprare hardware o sottoscrivere un contratto, usa la [guida alla valutazione dei rischi](risk-guide.md) e il calcolatore in `wallet-app/risk_calculator.py` per confrontare ricompense, elettricità, hardware e scenari sfavorevoli.
