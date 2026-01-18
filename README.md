Causal Breach Simulator
Causal Breach Simulator is een experimenteel Python-project dat causale tijdlijnen simuleert met ondersteuning voor afhankelijkheden, paradoxdetectie en alternatieve tijdlijnen (branches). Het project is bedoeld als conceptuele en technische verkenning van causale consistentie: wat gebeurt er als je gebeurtenissen toevoegt, verwijdert of herschrijft in het verleden?

Kernconcepten
Event
Een Event stelt een historische gebeurtenis voor.

Eigenschappen:

id: unieke identifier

year: jaartal waarop het event plaatsvindt

requires: lijst van event-IDs die causaal vereist zijn

exists: of het event bestaat in de uiteindelijke tijdlijn

paradox: beschrijving van een gedetecteerde paradox (indien van toepassing)

Een event bestaat alleen als alle vereiste events bestaan én eerder plaatsvinden.

Action
Een Action beschrijft een wijziging aan de tijdlijn:

add: voeg een event toe

remove: verwijder een event causaal

Actions worden sequentieel toegepast binnen een branch.

Timeline
De Timeline reconstrueert de causale geschiedenis door alle events opnieuw af te spelen (replay):

Tijdens replay worden automatisch gedetecteerd:

Tijdparadoxen (event vereist een gebeurtenis uit de toekomst)

Causale lussen (circulaire afhankelijkheden)

Causale collapses (events die niet kunnen bestaan doordat requirements ontbreken)

Verwijderde events worden definitief uitgesloten en kunnen niet opnieuw ontstaan tijdens replay.

Branches
Een Branch is een alternatieve tijdlijn die voortbouwt op een bestaande set actions.

Elke branch bevat zijn eigen actiegeschiedenis

Branches zijn onafhankelijk te simuleren

Ideaal voor alternate-history scenario’s

CLI-gebruik
Start de simulator:

python cli.py
Beschikbare commando’s:

add <id> <year> [requires...]
remove <id>
show
branch <name>
switch <name>
export
quit
Voorbeeldscenario
add fire 1000
add metallurgy 1200 fire
branch alt_history
switch alt_history
remove fire
show
Resultaat:

--- Branch: alt_history ---
✖ fire (1000)
✖ metallurgy (1200)
Omdat fire causaal verwijderd is, kan metallurgy niet bestaan.

JSON-export
Met export wordt de huidige branch geëxporteerd naar timeline.json:

[
  {
    "id": "fire",
    "year": 1000,
    "requires": [],
    "exists": false
  }
]
Architectuur
core/
 ├── action.py      # Beschrijft mutaties (add/remove)
 ├── event.py       # Datamodel voor events
 ├── timeline.py    # Causale replay & paradoxdetectie
 ├── branch.py      # Alternatieve tijdlijnen
 └── simulator.py   # Hoog-niveau interface
cli.py              # Command-line interface
Doel en status
Dit project is conceptueel compleet en bedoeld als:

experimentele simulatie van causale systemen

basis voor verdere uitbreiding (visualisatie, AI-agents, game mechanics)

leerproject rond dependency graphs en replay-logica

Geen externe dependencies vereist (Python ≥ 3.10).

Mogelijke uitbreidingen (optioneel)
Causale verklaringen per event

Probabilistische events

Visualisatie van causal graphs

Persistente branches

Unit tests en scenario runner

Licentie
Vrij te gebruiken voor educatieve en experimentele doeleinden.
