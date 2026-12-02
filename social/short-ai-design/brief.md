# Brief: Short «L'AI nel design» (16:9)
*02/12/2026. Gate polyghost: brief → concept → copione → design → storyboard → animatic → build. Stato: brief e copione scritti, in attesa del tuo ok.*

## Cosa è
Short che vende la trasformazione: da un figurino a linea a un render fotorealistico, fino a una giacca 3D che si prova in tre tessuti. Messaggio: **quello che costava ore di render, con l'AI si fa in minuti.** Porta al video lungo in uscita, che mostra come si fa. Nessuna data nel video: «nel video che sta uscendo ti mostro come si fa».

## Decisioni prese
- **Formato:** 16:9, 4K, come il reference (non verticale). ~45 s.
- **Capo:** Giacca 1 «Quasi-bomber utility» (progetto accademia Roue Libre). Mai «il mio brand»: è un progetto d'accademia.
- **AI nominata:** Claude (ha fatto il render). Il 3D della giacca arriva da Tripo: **non si attribuisce a Claude**, si mostra e basta.
- **Chiusura vuota:** niente logo, niente handle, niente end card. Il Short finisce sull'ultima immagine con una frase.
- **Voce:** clone ElevenLabs «Jacopo Prova», prima persona, umile («studente, niente da venderti»).
- **Gag del dock:** sparisce Procreate con tooltip «non per questo» (il disegno resta a mano), si clicca Claude.
- **Passo dei colori:** 3 tessuti sullo stesso taglio dalla tua cartella cromatica: Grigio Asfalto `#848789` (reale), Sabbia `#E6D7C7`, Verde Pino `#2C4A32`.
- **Device centrale:** la foto di ispirazione CAD | render con cursore a scorrimento.

## Regole di verità (non negoziabili)
1. Il prompt nel terminale dice ciò che Claude fa davvero: **un render**, non un modello 3D.
2. «Minuti» vale per il render, non per tutta la giacca (disegno, tessuti e 3D hanno tempi loro): il testo non promette «una giacca in 5 minuti».
3. I 3 tessuti sono quelli veri del progetto, non colori a caso.

## Struttura (dal reference T1MLINE)
Un solo oggetto, mondi dentro schermi: tavolo → tablet → dock → terminale → split CAD|render → giacca 3D → flash → testi a scatti → fermo. Parole una alla volta, flash di luce sui cambi di mondo, una pausa dopo ogni movimento. Curve: easeInExpo per i dive, SETTLE per gli assestamenti. Dettagli in `social/ispirazione/analisi-t1mline-30fps.md`.

## Asset
| Cosa | Stato |
|---|---|
| Giacca 3D, 98.000 triangoli | Pronta (`asset/giacca-100k.glb`, locale) |
| Tablet | In codice (`ui/tablet.mjs`) |
| Dock 16:9 con icone vere | Pronto (`ui/dock-scene.html`; icone con `fetch-icons.sh`) |
| Figurino a linea / colorato / flat | Tuoi, locali |
| Atelier, tavolo, luce, testi, shader di assemblaggio e cambio tessuto | Li costruisco io |
| Voce, musica, SFX | Dopo l'ok al copione |

## Tempi
Copione e design: oggi. Build della scena in HTML/three.js: 3-4 sessioni di lavoro. Render 4K sul tuo PC: ~20-40 min a bozza. Voce e suono: 1 sessione. Totale realistico: 2-3 giorni di lavoro distribuito.
