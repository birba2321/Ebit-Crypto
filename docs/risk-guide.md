# Valutare i rischi prima di iniziare a minare

Ebit vuole aiutare chi si avvicina al mining a fare i conti completi prima di comprare hardware, sottoscrivere un contratto o credere a una promessa di rendimento.

> Questo materiale è educativo. Non prevede guadagni, non valuta un investimento specifico e non sostituisce il parere di un professionista qualificato.

## La domanda centrale

Non chiederti soltanto: **“Quanto posso guadagnare?”**

Chiediti anche:

- Quanto devo incassare ogni giorno solo per coprire elettricità e costi?
- In quanto tempo recupero il costo dell'hardware, se ci riesco?
- Che cosa succede se il prezzo della moneta scende del 30% o del 50%?
- Che cosa succede se la difficoltà aumenta e le ricompense calano?
- Quanto vale l'hardware tra un anno, quando potrebbe essere superato?
- Posso sostenere rumore, calore, guasti e tempi di inattività?
- Sto confrontando il mining con alternative più semplici e meno rischiose?

## Esempio: le ricompense non sono il profitto

Una macchina da 3.000 W accesa 24 ore consuma 72 kWh al giorno. Con elettricità a 0,30 €/kWh, il costo è:

```text
3 kW × 24 ore × 0,30 €/kWh = 21,60 € al giorno
```

Se le ricompense valgono 15 € al giorno, il risultato operativo è **-6,60 € al giorno**, prima ancora di contare acquisto, manutenzione e perdita di valore della macchina.

## Usare il calcolatore

L'interfaccia grafica in `wallet-app/ebit_app_advanced.py` e il modulo `wallet-app/risk_calculator.py` calcolano costo elettrico, ricompense nette, punto di pareggio operativo, tempo stimato di recupero dell'hardware e uno scenario di stress con ricompense ridotte del 30%.

Esempio:

```bash
python wallet-app/risk_calculator.py \
  --hardware-cost 3000 \
  --power-watts 3000 \
  --electricity-price 0.30 \
  --daily-reward-value 15
```

Puoi aggiungere commissioni della pool, percentuale di funzionamento, altri costi giornalieri, valore residuo dell'hardware e durata dello scenario. Controlla le opzioni con:

```bash
python wallet-app/risk_calculator.py --help
```

I dati inseriti determinano il risultato: usa il prezzo elettrico reale della tua bolletta, includendo le componenti che paghi davvero, e non fidarti di stime di ricompensa fornite da chi vuole venderti hardware o contratti.

## Scenari da provare sempre

1. **Scenario dichiarato dal venditore** — usa i suoi numeri, ma segnalali come ipotesi da verificare.
2. **Scenario prudente** — ricompense ridotte, elettricità più cara, qualche giorno di fermo.
3. **Scenario sfavorevole** — ricompense dimezzate, hardware rivendibile a molto meno, recupero mai raggiunto.
4. **Scenario di uscita** — che cosa resta se smetti dopo tre, sei o dodici mesi?

Se un progetto sembra conveniente solo nello scenario più ottimistico, il rischio è probabilmente più alto di quanto sembri.

## Segnali di allarme

- rendimenti “garantiti” o percentuali giornaliere fisse;
- pressione a decidere in fretta o bonus solo per poche ore;
- costi di manutenzione, elettricità o prelievo poco chiari;
- impossibilità di verificare hardware, indirizzi, contratti o identità del venditore;
- ricompense pagate soprattutto reclutando nuovi partecipanti;
- promesse basate sul prezzo futuro di una moneta poco liquida;
- contratti lunghi senza una via di uscita comprensibile;
- assistenza che evita le domande su rischi, tasse e regole applicabili.

## Checklist prima di spendere

- [ ] Ho calcolato il costo elettrico dalla mia bolletta reale.
- [ ] Ho incluso hardware, spedizione, accessori, manutenzione e valore residuo.
- [ ] Ho provato scenari con ricompense ridotte del 30% e del 50%.
- [ ] So in quanto tempo recupererei l'investimento e che cosa succede se non lo recupero.
- [ ] Ho verificato rumore, calore, spazio e sicurezza elettrica.
- [ ] Ho letto condizioni, costi nascosti e clausole di uscita.
- [ ] Ho considerato alternative e il costo-opportunità del denaro impegnato.
- [ ] Posso permettermi di perdere l'importo senza conseguenze importanti.
- [ ] Per questioni fiscali o legali, ho previsto di consultare un professionista.

Se diverse caselle restano vuote, la decisione non è ancora pronta.
