# Design B «Studio tecnico» con lo stile Inverso (bloccato 02/12/2026)

**Idea:** il Short è già "il rovescio del capo" (significato n.1 del nome Inverso): il disegno tecnico è il *rovescio* (come è fatto), il render è il *dritto* (come appare). Il design lo dice senza spiegarlo.

## Palette (solo queste)
| Token | Hex | Uso |
|---|---|---|
| gesso | `#EFE9DD` | fondo principale, flash, testi su scuro |
| inchiostro | `#1E1B18` | testi su chiaro, fondo del terminale (niente nero puro) |
| bosco | `#2F3A2E` | ombre della scena, barra dello split, sfondo del 3D |
| ruggine | `#8A4B2D` | UNA parola chiave per scena, glow del prompt, il cursore dello split |
| sabbia | `#B9AE98` | griglia da cartamodello, linee sottili, pillole |

## Tipografia
Instrument Serif (parole grandi a schermo, etichette «dritto/rovescio») · IBM Plex Sans (card e tooltip) · IBM Plex Mono (terminale).

## Componenti che richiamano il brand
1. **La I romana del logo:** due linee sottili staccate, sopra e sotto, a inquadrare ogni parola o gruppo di testi (al posto di riquadri e sottolineature).
2. **Dritto / rovescio:** etichette piccole in Instrument Serif ai due lati dello split CAD | render; la giacca 3D mostra anche il retro mentre ruota.
3. **Griglia da cartamodello:** linee sabbia sottilissime sul fondo gesso, che scorrono lente.
4. **Un capo per volta:** una sola cosa in scena alla volta (una parola, una pillola, un oggetto), mai pannelli affollati.
5. **Tessuti come campioni:** le tre pillole dei tessuti hanno un cerchio colore preso dalla cartella cromatica.
6. **Chiusura vuota:** niente logo né handle; resta solo la I romana sottile come firma silenziosa, se serve.

## Movimento (dal reference)
easeInExpo per i dive (~0,6 s), SETTLE per gli assestamenti (overshoot 3–8% sugli oggetti), flash gesso sui cambi di mondo, mai due movimenti insieme.
