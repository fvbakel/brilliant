# Advent teaser 2026, sint letters

Zie puzzel op: https://gathering.tweakers.net/forum/list_messages/2348714

Pre-AoC uitdaging 1: Chocoladeletters

## Voorbeeld
Bijvoorbeeld, als de instructies alleen de getallen 3, -2, 0, 4 zijn, dan pakt de Kerstman de letters "DBCI" op. Stap voor stap:

    v              Begin bij A
    ABCDEFGHI..

    ---v           Instructie 3: doe 3 stappen naar rechts
    ABCDEFGHI..    Pak letter D

     v--           Instructie -2: doe 2 stappen naar links
    ABCEFGHIJ..    Pak letter B

     v             Instructie 0: niet verplaatsen
    ACEFGHIJK..    Pak letter C

     ----v         Instructie 4: doe 4 stappen naar rechts
    AEFGHIJKL..    Pak letter I

         v         Klaar
    AEFGHJKLM..


## Deel 1

Download het invoerbestand hier: https://pastebin.com/raw/deFTDxru

Voer de eerste 32 instructies uit. Wat zijn de eerste 32 letters die de Kerstman oppakt?

SHA-256 checksum van het antwoord (alleen de 32 letters, geen regeleinde):

4bb9ffe8928b3cfa913336b238fd210e824fde681c205d73e94a301f01f9bc80

## Deel 2
Probeer nu het hele bestand te verwerken (1240 instructies in totaal). Wat is de volledige tekst die verschijnt?

SHA-256 checksum van het antwoord (alleen de 1240 letters, geen regeleinde):

d93801e79cfa9bd23f0402a6cb475cecc7a5a2c3d8b256daf8227bff465fae26

## Bonus
Als je je oplossing wil benchmarken staat hier nog een grotere invoer:
https://drive.google.com/file/d/1OlSidy4EH3b8NxB_hlzmZHk83-YG37JI/view

SHA-256 hash van de uitvoer van challenge-2.txt (alleen de letters):

78dd4357d2a9bf009290c5c318ce51217b25220cc50f2922ce6357358c1e727d
