"""
Count the individuals in the Football Scouting Ontology.

Each individual is placed in one category, based on its asserted class and that
class's superclasses. Anything that does not match a rule is counted as Ancillary
(playing styles, formations, positions, attributes and foot preferences).

Usage (run from the repository root or the scripts folder):
    python scripts/count_individuals_fixed.py   (needs: pip install rdflib)
Expected grand total for the final ontology: 620
"""
from pathlib import Path
from collections import defaultdict
from rdflib import Graph, RDF, RDFS, OWL

# Find the ontology file
here = Path(__file__).resolve().parent
owl_path = next(p for p in (here / "Knowledge_Driven_FSO.owl",
                            here.parent / "Knowledge_Driven_FSO.owl",
                            Path("Knowledge_Driven_FSO.owl")) if p.exists())
g = Graph()
g.parse(str(owl_path), format="xml")


def local(uri):
    return str(uri).split("#")[-1]


def ancestors(cls, seen=None):
    """The class itself plus all of its superclasses."""
    seen = seen if seen is not None else set()
    if cls not in seen:
        seen.add(cls)
        for parent in g.objects(cls, RDFS.subClassOf):
            ancestors(parent, seen)
    return seen


# (category, class names that place an individual in it). The first match wins.
rules = [
    ("Players",                        {"Player"}),
    ("Club Teams",                     {"ClubTeam"}),
    ("National Teams",                 {"NationalTeam"}),
    ("Countries",                      {"Country"}),
    ("Cities",                         {"City"}),
    ("Stadiums",                       {"Stadium"}),
    ("Continents",                     {"Continent"}),
    ("Leagues",                        {"League"}),
    ("Cup / Continental Competitions", {"DomesticCup", "ContinentalCompetition", "InternationalCompetition"}),
    ("Seasons",                        {"Season"}),
    ("Governing Bodies",               {"GoverningBody"}),
    ("Matches",                        {"Match"}),
    ("Match Performances",             {"MatchPerformance"}),
    ("Transfers",                      {"Transfer"}),
    ("Contracts",                      {"Contract"}),
    ("Injuries",                       {"Injury", "InjuryType"}),
    ("Scouting Reports",               {"ScoutingReport"}),
    ("Attribute Assessments",          {"AttributeAssessment"}),
    ("Personnel",                      {"Person"}),   # Person who is not a Player
    ("Ancillary",                      set()),        # everything else
]

counts = defaultdict(set)
for ind in set(g.subjects(RDF.type, OWL.NamedIndividual)):
    names = set()
    for cls in g.objects(ind, RDF.type):
        if cls != OWL.NamedIndividual:
            names |= {local(c) for c in ancestors(cls)}
    for category, wanted in rules:
        if not wanted or names & wanted:
            counts[category].add(local(ind))
            break

print("=== TABLE III COUNTS ===")
grand_total = 0
for category, _ in rules:
    n = len(counts[category])
    grand_total += n
    print(f"  {category}: {n}")
print(f"\nGrand total: {grand_total}")
