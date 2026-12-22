# Com actualitzar els textos i les dades del web

Aquesta carpeta (`contingut`) conté els Excels amb els textos del web. Quan es puja una versió nova a GitHub, el web
s'actualitza sol al cap d'uns minuts. No cal instal·lar res ni saber programar.

## Què conté cada Excel

| Excel | Què hi ha |
|---|---|
| `textos_web.xlsx` | Bombolles (Mortalitat, Malalties, Factors de risc), paràgrafs d'introducció, números animats i la llista d'SVG |
| `objectius.xlsx` | Llistat dels objectius de salut i els seus indicadors (nom, font, unitat…) |
| `intervencions.xlsx` | Eixos estratègics, línies i intervencions (amb els gràfics i les fitxes) |

## Pas a pas

1. **Descarrega l'Excel.** A GitHub, entra a la carpeta `contingut`, clica l'arxiu i després el botó de descàrrega (la fletxa cap avall).
2. **Edita'l** amb Excel. Només cal canviar el text de les cel·les.
   - No canviïs els noms de les pestanyes ni la primera fila.
   - No canviïs el nom de l'arxiu.
   - Les columnes en gris (Icona, Color, Mida) no s'han de tocar.
3. **Puja'l.** A la carpeta `contingut` de GitHub: **Add file → Upload files**, arrossega l'Excel i clica **Commit changes**.
   Si ja hi ha un arxiu amb el mateix nom, es substitueix.
4. **Espera uns minuts** i comprova el web.

## Si alguna cosa falla

A GitHub, pestanya **Actions**: l'última execució sortirà amb una creu vermella si l'Excel té un error. Clica-la i obre el pas
*Genera els textos a partir dels Excels*: diu la pestanya i la fila que cal corregir. **Mentrestant el web no canvia**: es queda
com estava. Corregeix l'Excel i torna'l a pujar.

## Dades en CSV (gràfics d'indicadors)

Els CSV es pugen a `src/lib/data/Processed/<objectiu general>/`. El nom ha de començar pel número de l'indicador del glossari
(`41. Dolor.csv`; `18.1. …` i `18.2. …` si un número té dos indicadors). Si el nom no comença així, l'arxiu s'ignora.
Desa'ls com a **CSV UTF-8**.

## Què NO es pot canviar des dels Excels

Les il·lustracions en format **SVG** i els GIF no es poden automatitzar: la pestanya *SVG (no automatitzables)* de
`textos_web.xlsx` diu on és cada arxiu i a quina secció pertany. Per canviar-ne un cal substituir l'arxiu (mateix nom i ruta).
Els gràfics de **Datawrapper** s'actualitzen dins de Datawrapper.
