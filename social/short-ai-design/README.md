# Short «L'AI nel design» (16:9 e 9:16, 29,28 s)
*Aggiornato il 02/12/2026. Teaser del video lungo su come usare l'AI per velocizzare il design e fare render. Protagonista: Giacca 1 «Quasi-bomber utility» (progetto accademia, non il brand). Chiusura vuota: niente logo, handle o scheda.*

## Stato
**v2 pronta** (1920×1080, 30 fps) e versione **9:16 con barre inchiostro** (1080×1920). Titolo, descrizione e hashtag proposti il 02/12 (non ancora pubblicato).
File (solo locali, ignorati da git perché contengono il figurino): `edit/short-ai-design-v2-1080p.mp4`, `edit/short-ai-design-v2-9x16.mp4`; blocchi e v1 nella stessa cartella.

## Regole di stile
SF Pro (nei render cloud Inter al suo posto), palette Inverso, Verde Pino come unico accento del testo (su fondo scuro: riquadro Verde Pino con testo gesso). Scene alternate chiare/scure (la 4, 6 e 7 scure), vignettatura e grana, scritte a scatti con blur-rise, swipe con motion blur ai tagli. Dettagli: `design-B.md`, `brief.md`, `script.md`.

## Come si rigenera (cloud, Playwright + three.js)
- Pagine in movimento: `storyboard/motion-s12.html` (scene 1-2), `ui/dock-scene.html` (3-4, funzione `setT`), `storyboard/motion-s56.html` (5-6), `storyboard/motion-s78.html` (7-8). Render: `node storyboard/render-motion.js <pagina> <cartella> <t0> <t1> [fps] [funzione]`.
- Swipe: `storyboard/compose-swipes.py` (richiede i frame di estensione `x1 x2 x4 x6` e `b0a-b0d`, vedi lo script).
- Audio: `edit/audio-cue-sheet.md`. Mix e animatic in locale sotto `videos/short-ai-design/`.

## Da fare
- Scaricare dal tuo account Epidemic musica e SFX (id nella cue sheet) e rifare il mix con i file veri (il connettore non può scaricare).
- Ascoltare e confermare bilanciamento voce/musica.
- Se serve il 4K o SF Pro vero: render sul PC.
- Pubblicare (titolo e descrizione proposti), poi aggiungere il link al video lungo nel commento fissato.
