# Audit giro 65 — sintesi della risposta di ChatGPT

- **Conversazione:** https://chatgpt.com/c/6b124bbb-9db8-83ed-93af-a177828e9d3e (inviato il 4/12 alle 06:12; letta
  quando la lunghezza della pagina era stabile da 10 secondi). Risposta lunga (circa 120 000 caratteri, in gran parte
  l'esame dei 321 file); lette per intero le parti 1–3 e 11.
- **Commit esaminato:** d6e1314 (codice 297ef97, rev71).
- **Verdetto:** 8,5/10 (giro 64: 8,5); non ancora idoneo. 0 Critici, **1 Alto condizionato**, 0 Medi, 0 Bassi.

## Rilievo

| ID | Gravità | Sintesi | Verifica dell'autore |
|---|---|---|---|
| G65-01 | Alta (cond.) | Con un portachiavi composto, un salvataggio **riuscito** scrive la nuova chiave nel primo componente; una chiave precedente in un componente successivo resta salvata, senza avviso. Se il primo componente non ha più la chiave (rimossa, cambiato l'ordine dei portachiavi), torna in uso la vecchia. Il test protettivo del giro 64 non metteva una chiave precedente nel secondo componente | Confermato su `chiavi.py`, ramo riuscito di `imposta_chiave`: dopo `set_password` e la rilettura sull'aggregato si restituisce `persistente: True` senza guardare gli altri componenti. Nel giro 63 avevo esaminato la stessa forma e concluso «nessuna modifica»: la conclusione era sbagliata, perché guardava solo quale chiave è in uso e non che cosa resta salvato |

## Proposta del revisore

`_ripulisci_chiavi_diverse(kr, servizio, nuova)`: toglie dai componenti le chiavi diverse da quella appena salvata,
poi rilegge ogni componente; esito pulito, rimasta (avviso) o incerta (avviso). Rilettura finale della chiave in uso.
