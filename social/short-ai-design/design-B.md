# Design B «Studio tecnico» con lo stile Inverso (bloccato 02/12/2026)

**Idea:** il Short mostra una trasformazione che si capisce da sola: a sinistra il disegno, a destra il render. Le etichette erano «rovescio/dritto», un gioco sul nome Inverso: tolte il 02/12/2026 perché chi non conosce Jacopo non le capisce (regola 9 del `taste.md`).

## Palette (solo queste, nient'altro)
Sfondi, HDRI, luci, vetri e testi usano **solo** questi colori (l'HDRI è tinto sabbia, nessun bianco puro: la carta è gesso). Fanno eccezione gli elementi che non si possono ricolorare: le icone vere del dock e le tinte della pelle del figurino.
| Token | Hex | Uso |
|---|---|---|
| gesso | `#EFE9DD` | fondo principale, flash, testi su scuro |
| inchiostro | `#1E1B18` | testi su chiaro, fondo del terminale (niente nero puro) |
| bosco | `#2F3A2E` | ombre della scena, barra dello split, sfondo del 3D |
| ruggine | `#8A4B2D` | Solo oggetti 3D (matita, bordo del tablet), mai sui testi |
| **Verde Pino** (accento) | `#2C4A32` | UNA parola chiave per scena, il pulsante dello split. Sul terminale scuro la sua tinta chiara `#7FB08A` (glow del prompt). Dalla cartella cromatica di Roue Libre; scelto il 02/12/2026 al posto della ruggine |
| sabbia | `#B9AE98` | griglia da cartamodello, linee sottili, pillole |

## Tipografia
**SF Pro** come font principale (testi grandi Semibold con spaziatura stretta, card, pillole, etichette «disegno/render»). IBM Plex Mono solo nel terminale. Sul Mac di Jacopo si usa il carattere di sistema (`-apple-system`); nei render di anteprima su Linux Inter fa da sostituto.

## Componenti che richiamano il brand
1. **Niente barre o sottolineature sulle parole** (tolte il 02/12/2026): il testo sta da solo, la gerarchia la fanno dimensione e peso.
2. **Disegno / render:** etichette in SF Pro Medium ai due lati dello split CAD | render; la giacca 3D mostra anche il retro mentre ruota.
3. **Griglia da cartamodello:** linee sabbia sottilissime sul fondo gesso, che scorrono lente.
4. **Un capo per volta:** una sola cosa in scena alla volta (una parola, una pillola, un oggetto), mai pannelli affollati.
5. **Tessuti come campioni:** le tre pillole dei tessuti hanno un cerchio colore preso dalla cartella cromatica.
6. **Chiusura vuota:** niente logo né handle; nessuna firma.

## Movimento (dal reference)
easeInExpo per i dive (~0,6 s), SETTLE per gli assestamenti (overshoot 3–8% sugli oggetti), flash gesso sui cambi di mondo, mai due movimenti insieme.
