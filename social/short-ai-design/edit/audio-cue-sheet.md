# Audio: voce, musica, SFX (v2, 02/12/2026, 29,28 s)
*Ritmo dei reel di riferimento: voci una dopo l'altra, tagli sui battiti a 128 bpm.*

## Voce: clone «Jacopo Prova» (ElevenLabs, `eleven_v4`, voice_id `0CeJTHP08UsLHht7KIni`)
8 take, 1 ciascuno, ~390 crediti in tutto (l'ottavo, S02, aggiunto per riempire il buco tra S01 e S03). Flow: https://elevenlabs.io/app/flows/pjMBZeCB4bhIlJlG86mW

| Scena | Inizio nel video | Durata | Testo |
|---|---|---|---|
| S01 | 0,15 s | 2,5 s | Immagina di avere un'idea per una giacca. |
| S02 | 3,08 s | 2,3 s | Il tuo disegno può diventare così. |
| S03 | 5,86 s | 4,1 s | Faccio uno schizzo, e Claude me lo trasforma in un capo da vedere. |
| S04 | 10,65 s | 2,9 s | Gli passo il mio flat, e gli dico cosa voglio. |
| S05 | 14,00 s | 3,6 s | In pochi minuti, una linea è un capo che sembra vero. |
| S06 | 17,85 s | 3,7 s | E lo provo in tre tessuti, senza comprare un metro di stoffa. |
| S07 | 22,17 s | 3,6 s | Niente studio. Niente team. Solo un'idea. |
| S08 | 26,00 s | 2,7 s | Nel video che sta uscendo, ti mostro come si fa. |

## Musica (Epidemic Sound): «From East to West», scelta il 02/12 (v2)
**«From East to West»**, El Flaco Collective (Andreas Unge), **125 bpm**, afro-funk energico, senza voce, id `081d72c1-f469-4b52-85ab-b07c7b53a3a0`. Nel video parte da 9,035 s del brano: intro quieta per 2,5 battute, poi l'attacco forte (battuta 8) cade su «COSÌ» a 4,80 s. Griglia dei tagli invariata (0,48 s a battito). Livello musica 0,5 con sidechain sotto la voce.
Sostituisce «Hotel Lalo» (Harry Edvino, dark jazz, id `a6d57ec3-cb02-405d-af2a-14931d1555aa`), usata nella v1. Candidate non scelte: «Konton» (jazz-funk liscio, 125 bpm), «Art Heist» (bebop, 125 bpm). Scelta fatta sui dati del brano, non ascoltata: da confermare a orecchio.

## SFX (Epidemic Sound)
| Suono | id | Dove |
|---|---|---|
| tic (pops di vetro) | `9da883ac-6b03-4df0-b8e6-cd85c7c926a5` | parole a schermo: 0,25 · 4,45–6,25 · 32,0 · 34,5 · 37,6–40,0 |
| colpo morbido | `e6ba185b-70c0-434f-919b-e05e8a578a1c` | COSÌ 6,55 · flash 14,9 · flash 36,9 |
| whoosh largo | `72d49db7-34bc-4f3c-b73d-00db66e7ce08` | 8,0 · 20,6 · 28,7 |
| whoosh leggero | `c52cf22f-9ad0-4e26-b841-f5951a4f7526` | 13,4 · 23,0 · 25,6 · 41,8 |
| click | `d637e4e8-6846-496b-84f9-19f3f7b59539` | 9,9 · 11,0 · 13,0 · 17,4 |
| tasti | `a14f6372-1910-4692-846e-ae447162e8b9` | 15,9 (1,4 s) |
| poof | `a5a3d70f-6d32-47b5-9de2-1283c35d29c0` | 11,5 |

**Tempi degli effetti:** ricalcolati sulla griglia a 128 bpm (vedi `mix2.py` nel lavoro locale). **Limite:** il connettore Epidemic non permette il download dei file (permesso negato), quindi nell'animatic ci sono le anteprime a bassa qualità. Per il montaggio finale vanno scaricati dal tuo account Epidemic con questi id.

**Swipe (v2):** quattro swipe con motion blur ai tagli 13,93 · 17,77 · 22,10 · 25,93 s. Su ognuno una whoosh larga 0,38 s prima del taglio (vol .85) e un tic leggero 0,10 s dopo. Le vecchie whoosh dopo i 13 s sono state tolte.

## Mix
Voci normalizzate a -16 LUFS ciascuna, musica sotto la voce con sidechain, limitatore. Master: **-14,0 LUFS, picco -1,5 dBTP**, 29,28 s (v2: `mix_v7_14.wav`, locale in `videos/short-ai-design/audio/`).
