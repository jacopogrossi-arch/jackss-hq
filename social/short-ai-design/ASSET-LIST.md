# Short «AI nel design»: lista asset
*01/12/2026. Short 9:16 ~50 s, teaser del video in uscita (nessuna data nel video: «nel video che sta uscendo mostro come si fa»). Struttura presa dal teardown `social/ispirazione/analisi-t1mline-30fps.md`. Gag del dock: sparisce Procreate, si clicca ChatGPT/Claude.*

## A. GLB da rifare con Tripo (specifici per il video)
Flusso e trappole: `social/assets-3d/PRONTO-GEMINI-TRIPO.md`. Esporta **senza compressione** (`meshopt` off), poi `prepare_prop.sh` li alleggerisce.

| # | Oggetto | Perché serve | Note |
|---|---|---|---|
| 1 | **Pantalone NEUTRO** (4 viste → Tripo multi-vista) | È l'eroe. Cambia colore sul posto (passo dei colori) e si assembla pezzo per pezzo | **Colore unico grigio-crema chiaro, nessuna cucitura dipinta**: pieghe, patta, bottone, passanti e tasche solo in rilievo. Se il colore è già verde oliva il tinting sporca |
| 2 | **Tablet generico + penna** | È lo schermo in cui facciamo lo zoom-through | Nessun logo, nessuna mela. Tablet sdraiato, penna accanto (se Tripo li fonde, va bene: la penna la separo io) |
| 3 | **Monitor/laptop** | Secondo schermo per l'uscita dal terminale | Già pronto (`laptop`). Rifare solo se non è più coerente con il resto |
| 4 | Manichino sartoriale | Opzionale: il pantalone finale lo indossa nel pull-out | Già pronto. Se vuoi il pantalone appeso/in piedi da solo, non serve |
| 5 | Narratore (pupazzo) | Opzionale: cameo nel pull-out e nella chiusura | `narratore-perf-smooth.glb` locale esiste. Senza di lui il Short è più semplice |

Il resto dell'atelier (tavolo da disegno, lampada, foglio, post-it, pareti, luce) lo costruisco io in codice nella palette Inverso, senza GLB.

### Prompt Gemini per il pantalone neutro (allega `pantalone/rif-4-viste.jpg` + `riferimenti-stile/narratore-intero.jpg`)
```
Redraw the real trousers shown in the first attached image in the toy style of the second attached image. Keep the design exactly: straight-leg trousers with a single front pleat, a fly with button, belt loops, small side buckle adjusters at the waist, back welt pockets, a clean plain hem. Output ONE image containing four views of the same trousers arranged in a 2x2 grid with thin even gaps: top-left front view, top-right back view, bottom-left left side view, bottom-right right side view. Every view straight-on, full length, same scale and same height, the trousers standing on their own with full 3D volume as if worn by an invisible body, no mannequin, no body, no hanger. The trousers are ONE uniform light warm-gray clay color (like unpainted clay), the same flat tone everywhere: no darker stitching, no painted buttons, no color variation. All details (pleat, fly, belt loops, buckles, pockets, seams, buttons) are shown only as sculpted relief and soft shadow. Stylized collectible-toy 3D look, like a chunky hand-sculpted vinyl and clay figurine: simplified rounded forms, slightly exaggerated proportions, soft matte surfaces, gentle baked shading. Match the surface finish, softness and level of simplification of the attached character reference. Not a photograph, not photorealistic, no fabric micro-weave, no film grain, no harsh specular highlights. Single object, centered, fully visible, plain even neutral mid-gray seamless background with no seam and no gradient, soft diffused studio light from the front-left, only a faint contact shadow, no text, no logos, no brand names, no people, no hands, no props.
```

### Prompt Gemini per tablet + penna (allega `narratore-intero.jpg`)
```
A slim generic tablet lying flat at a slight angle on a surface, with a plain dark blank screen, rounded corners and a thin cream-colored bezel, and a simple stylus pen resting next to it. No logos, no brand marks, no camera details. Three-quarter view from slightly above, fully visible. Stylized collectible-toy 3D look, like a chunky hand-sculpted vinyl and clay figurine: simplified rounded forms, slightly exaggerated proportions, soft matte surfaces, gentle baked shading. Warm muted palette of terracotta, cream, olive green, brass and deep brown. Match the surface finish, softness and level of simplification of the attached character reference. Not a photograph, not photorealistic, no harsh specular highlights. Single object, centered, fully visible, plain even neutral mid-gray seamless background with no seam and no gradient, soft diffused studio light from the front-left, only a faint contact shadow, no text, no logos, no people, no hands.
```

## B. File reali del tuo flusso (servono veri: sono il before/after del Short)
1. **Lo schizzo storto** del pantalone (foto o scansione, anche quello vero del video in uscita).
2. **Il flat pulito** uscito da ChatGPT.
3. **Il ricalco** (anche solo uno screenshot di come appare in Procreate).
4. **Il flat colorato** (o le versioni di colore che hai davvero provato). Il passo dei colori deve mostrare **colori reali del progetto**, non tre a caso: dimmi quali sono. Default se non indichi nulla: bosco `#2F3A2E`, sabbia `#B9AE98`, ruggine `#8A4B2D`.
5. **Screenshot del tuo Dock** (Mac) con Procreate, ChatGPT e Claude visibili: ricostruisco le icone e i tooltip dal vero.
6. **Il prompt che hai davvero scritto** a Claude per ottenere il 3D (anche abbreviato): finisce nel terminale.

## C. Identità e testi
- Logo Inverso: già in `inverso/logo/` (`inverso-logo-trasparente.svg`).
- **Handle/nome del canale** da mostrare nella chiusura (e il nome del canale va sempre in primo piano? Dimmi se compare il logo del canale o solo l'handle).
- Font: Instrument Serif (testi grandi) + IBM Plex Sans (card) + IBM Plex Mono (terminale). Li scarico io da Google Fonts nella build sul tuo PC.
- Palette: gesso `#EFE9DD`, inchiostro `#1E1B18`, bosco `#2F3A2E`, ruggine `#8A4B2D`, sabbia `#B9AE98`.

## D. Suono (tutto locale, fuori da git)
- **Voce:** clone ElevenLabs «Jacopo Prova», a paragrafi (~500 crediti circa, un take ciascuno), dopo l'ok al copione.
- **Musica:** Epidemic Sound, ~110–120 bpm, ritmica, da scegliere in tre proposte.
- **SFX (Epidemic):** whoosh sugli zoom-through, click del cursore, tasti digitati, poof dell'icona che sparisce, colpo del flash, «tic» per ogni pezzo del pantalone che si monta.

## E. Cosa produco io (nessun asset da te)
Tavolo da disegno e atelier in codice, UI del dock e del terminale, schermate del flat con transizioni, shader di assemblaggio e cambio colore del pantalone, testi a una parola per volta, end card.

## Prossimo passo
1. Tu: GLB del pantalone neutro (+ tablet) e i file della sezione B.
2. Io: `brief.md`, copione (con le tue parole reali), due direzioni a confronto.
