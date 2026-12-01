# Teardown a 30 fps: reel di riferimento T1MLINE (26,6 s)
*01/12/2026. 798 frame studiati uno per uno (fogli da 1 s) + `ref_analyze.py` di Polyghost. Solo stile, tempi e struttura: nessun footage, logo o testo del video originale va riusato.*

Formato 1080x608, 30 fps, 9 inquadrature, 8 tagli netti, 3 flash di luce (6,0 / 15,5 / 22,6 s), musica ~167 bpm, -13,6 LUFS.

## Sequenza frame per frame (secondi = frame / 30)
| Tempo | Cosa succede | Tecnica |
|---|---|---|
| 0,0–1,0 | Bosco sfocato. Icona social a 0,2 s, "Imagine…" sale con blur-in (0,3–0,7 s), handle a 0,6 s | testo che sale e si mette a fuoco, 1 parola sola |
| 1,0–1,6 | Il testo sale e sfuma mentre la camera si inclina in basso: dal basso sale una scrivania con monitor | tilt-down + elemento che entra dal basso, easeInExpo ~1,7 s |
| 1,5–3,0 | Parole una alla volta attorno al monitor: your · ✳ · could · build · scenes · like · **THIS** (rosso, grande, inclinato). Una ogni 0,13–0,27 s | parole in orbita, l'ultima più grande e a colore |
| 3,4–4,0 | Dive nel monitor con motion blur, arriva il dock | zoom-through, blur dip 0,29 |
| 4,0–5,9 | Dock macOS: il cursore passa sulle app con i tooltip (Notion, Zoom, Claude, Terminal, Blender). L'icona di Blender viene tirata fuori, tooltip "Remove", sparisce in uno sbuffo (5,2 s). Il cursore va su Claude, click, la camera ci entra | gag narrativa: "questo strumento non serve più" |
| 5,9–6,3 | Flash bianco, poi dissolve su fondo grigio scuro con righe di codice | light-burst, SFX in anticipo di 43 ms |
| 6,2–7,2 | Compare un campo prompt, si digita "/director a voxel world" (0,9 s), si illumina all'invio, si rimpicciolisce in un punto di luce | UI vera ricreata, cursore a blocco |
| 7,3–8,2 | Dal punto di luce nasce un cubo arancio, poi un'isola voxel si assembla a particelle | build progressivo |
| 9,0–11,0 | Sull'isola crescono tronco e chioma. La watermark si sposta in basso a sinistra per non coprire la scena | elemento che cresce, UI che si sposta |
| 11,2–11,6 | L'isola verde si trasforma in un cumulo bianco con la neve (morph con blur) | scena che muta sul posto |
| 11,6–12,4 | La camera esce: l'isola era sullo schermo di una stanza voxel calda (lampada, post-it) | pull-out, schermo dentro lo schermo |
| 12,4–13,8 | Stanza: push-in sul monitor, whip, primo piano sul divano arancio, 1,5 s di pausa | respiro dopo il movimento |
| 13,8–14,0 | La stanza diventa lo schermo di un iMac vero nel bosco | zoom-out, torna il mondo reale |
| 14,5–15,0 | Lo schermo si sgrana in codice | dissolve in testo |
| 15,2–15,5 | Il monitor ruota ~-47° con blur radiale e scala 1,6x | whip con rotazione |
| 15,5–16,0 | Flash bianco, il monitor diventa un telefono sfocato su fondo bianco | light-burst, cambio di mondo |
| 16,0–19,0 | Telefono con UI social. A sinistra, uno alla volta: "No studio." → "No team." → "Just one skill file." (**file.** in corallo). Sul telefono gira il video del bosco | testi a scatti ogni ~1 s |
| 19,3–21,0 | Si digita nei commenti: "Director" con autosuggest sulla tastiera | UI vera, credibilità |
| 22,0–22,6 | Risposta "It's yours." (**yours.** in corallo) con allegato SKILL.md | payoff |
| 22,6–26,6 | Overlay scuro, logo grande e handle, il logo si colora in gradiente (24 s), tenuto fino alla fine | end card di 4 s |

## Cosa ne ricavo (regole trasferibili)
1. **Un solo carrier, mondi dentro mondi.** Bosco → dock → terminale → isola → stanza voxel → iMac nel bosco → telefono. Ogni cambio avviene *entrando o uscendo da uno schermo*. Sul telefono gira il video d'apertura: la chiusura richiude il cerchio.
2. **Ritmo: movimento, poi pausa.** Transizioni di 0,3–0,6 s con motion blur; sulle scene dense si resta almeno 1–1,5 s (stanza voxel, dock, telefono). I tre flash cadono sui cambi di "mondo".
3. **Testo a una parola per volta**, sempre sfocato→nitido (blur-rise), parola chiave a colore e più grande. Mai frasi intere in blocco.
4. **UI ricreata con precisione** (dock, tooltip, tastiera con autosuggest, cursore): dà credibilità.
5. **Una gag narrativa**: l'icona dello strumento vecchio che sparisce (poof) e quella nuova che si clicca.
6. **La watermark si sposta** per ogni inquadratura per non coprire il contenuto.
7. **Il suono anticipa l'immagine** di ~40 ms (offset SFX misurato: -37/-43 ms).
8. **Chiusura lunga** (4 s) con identità del canale, non una chiamata all'azione parlata.

## Curve misurate (da usare nella ricostruzione)
- Tilt/entrata scrivania: `easeInExpo` ~1,7 s.
- Dive nel monitor: `easeInExpo` ~0,6 s, scala 1,19x.
- Assestamenti: `SETTLE` (overshoot 3–8% sugli oggetti), `easeOutQuint` 0,8–1,4 s per le scale.
- Whip/roto: `easeInCubic` ~0,33 s.
- Mappa libreria Polyghost: `light-burst-arrival`, `frame-tunnel-accelerating`, `pill-zoom-through-34x`, `polyghost-showcase-monitor-zoom-through` (approved), `opener-zoom-two-stage` (approved).
