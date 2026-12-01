# Short «AI nel design»: lista asset (v2, protagonista = la giacca)
*01/12/2026. Short 9:16 ~50 s. Struttura dal teardown `social/ispirazione/analisi-t1mline-30fps.md`. Gag del dock: sparisce Procreate (tooltip «non per questo»), si clicca ChatGPT/Claude.*

**Il capo:** Giacca 1 «Quasi-bomber utility» del progetto accademia Roue Libre (canvas cerato Grigio Asfalto `#848789` con stampa tono su tono «asfalto crepato», costine Carbone `#3A3A3C`, snap in ottone). Dettagli da rispettare: collo alto con linguetta a due snap, zip centrale, raglan, due tasche a patta con snap sul petto, due tasche a filo verticali, maniche a palloncino, fondo e polsi a costina, lunghezza corta, sprone dietro con arricciature in vita.
**Le immagini (locali, NON nel repo: progetto accademia, repo pubblico):** figurino linea (fronte), figurino colorato (fronte e retro), flat colorato (retro).

## A. GLB da rifare con Tripo
Flusso e trappole: `social/assets-3d/PRONTO-GEMINI-TRIPO.md`. Esporta **senza compressione** (`meshopt` off). Poi `prepare_prop.sh`.

| # | Oggetto | Note |
|---|---|---|
| 1 | **Giacca** (4 viste → Tripo multi-vista) | Eroe. Una sola mesh. Il cambio tessuto lo faccio per luminanza (tinta sulla stampa grigia), quindi la stampa va **morbida e a basso contrasto**: se è troppo forte, resta visibile in tutti i colori |
| 2 | **Tablet generico + penna** | Senza logo. È lo schermo dello zoom-through |
| 3 | Laptop / manichino / narratore | Solo se non sono più coerenti. Opzionali |

Le 4 viste devono essere: **fronte, retro, sinistra, destra**, senza corpo né manichino. Le costine in carbone restano più scure del corpo (le tengo come costante del design).

### Prompt Gemini giacca (allega figurino colorato fronte + retro + `riferimenti-stile/narratore-intero.jpg`)
```
Redraw the jacket worn by the figure in the first two attached images (front and back) in the toy style of the third attached image. Keep the design exactly: a cropped quasi-bomber with a tall stand collar with a double-snap tab, a center front zip, raglan sleeves, two large flap chest pockets with snap closures, two vertical welt pockets at the sides, voluminous balloon sleeves, a ribbed hem and ribbed cuffs in dark charcoal, a back yoke seam with soft gathers at the waist. The body of the jacket is slate gray with a very soft, low-contrast tonal cracked-asphalt pattern. Output ONE image containing four views of the jacket alone arranged in a 2x2 grid with thin even gaps: top-left front view, top-right back view, bottom-left left side view, bottom-right right side view. Every view straight-on, same scale and same height, the jacket standing on its own with full 3D volume as if worn by an invisible body, sleeves hanging slightly away from the torso, no mannequin, no body, no hanger, no hands, no head. Stylized collectible-toy 3D look, like a chunky hand-sculpted vinyl and clay figurine: simplified rounded forms, slightly exaggerated proportions, soft matte surfaces, gentle baked shading, painted-on surface detail only where it helps (stitching, snaps, seams). Match the surface finish, softness and level of simplification of the attached character reference. Not a photograph, not photorealistic, no fabric micro-weave, no film grain, no harsh specular highlights. Single object, centered, fully visible, plain even neutral mid-gray seamless background with no seam and no gradient, soft diffused studio light from the front-left, only a faint contact shadow, no text, no logos, no brand names, no people.
```

### Prompt Gemini tablet + penna (allega `narratore-intero.jpg`)
```
A slim generic tablet lying flat at a slight angle on a surface, with a plain dark blank screen, rounded corners and a thin cream-colored bezel, and a simple stylus pen resting next to it. No logos, no brand marks. Three-quarter view from slightly above, fully visible. Stylized collectible-toy 3D look, like a chunky hand-sculpted vinyl and clay figurine: simplified rounded forms, slightly exaggerated proportions, soft matte surfaces, gentle baked shading. Warm muted palette of terracotta, cream, olive green, brass and deep brown. Match the surface finish of the attached character reference. Not photorealistic, no harsh specular highlights. Single object, centered, fully visible, plain even neutral mid-gray seamless background, soft diffused studio light from the front-left, only a faint contact shadow, no text, no logos, no people, no hands.
```

## B. Le tue immagini, nell'ordine in cui le uso (before → after)
1. **Figurino a linea** (fronte, corpo nudo, giacca bianca) = «l'idea». Entra sul tablet.
2. **Figurino colorato** (fronte) = «dopo il colore». La giacca si colora sul posto.
3. **Figurino colorato** (retro) e **flat** (retro) = prova che il capo è completo, in rotazione.
4. **Screenshot del tuo Dock** con Procreate, ChatGPT e Claude visibili.
5. **Il prompt reale** dato a Claude per il 3D (anche abbreviato).
6. **Se esiste, lo schizzo grezzo iniziale** (prima del figurino a linea). Serve solo se vogliamo un «prima» ancora più basso.

**Passo dei colori (3 tessuti, stesso taglio), dalla tua cartella cromatica:** Grigio Asfalto `#848789` (reale, giacca 1) · Sabbia `#E6D7C7` · Verde Pino `#2C4A32`. Da confermare.

## C. Identità e testi
- Logo Inverso (`inverso/logo/`) **solo se il capo è davvero di Inverso**: questa giacca viene dall'accademia. Va deciso con te cosa scriviamo in chiusura.
- **Handle/nome del canale** per la chiusura.
- Font: Instrument Serif · IBM Plex Sans · IBM Plex Mono (terminale). Palette: gesso `#EFE9DD`, inchiostro `#1E1B18`, bosco `#2F3A2E`, ruggine `#8A4B2D`, sabbia `#B9AE98`.

## D. Suono (tutto locale)
Voce clone ElevenLabs «Jacopo Prova» (~500 crediti circa, dopo l'ok al copione). Musica Epidemic ~110–120 bpm (tre proposte). SFX: whoosh sugli zoom-through, click del cursore, tasti, poof dell'icona, colpo del flash, «tic» per ogni pezzo montato.

## E. Cosa produco io
Tavolo/atelier in codice, UI del dock e del terminale, transizioni tra le immagini 2D, shader di assemblaggio e cambio tessuto della giacca, testi a una parola per volta, end card.
