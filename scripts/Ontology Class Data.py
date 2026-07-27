from owlready2 import get_ontology, default_world
from collections import defaultdict

onto = get_ontology("Knowledge_Driven_FSO.owl").load()

# Map class names to your Table III categories
category_map = {
    "OutfieldPlayer": "Players",
    "Goalkeeper": "Players",
    "ClubTeam": "Club Teams",
    "NationalTeam": "National Teams",
    "YouthTeam": "Club Teams",  # adjust if separate
    "Country": "Countries",
    "City": "Cities",
    "Stadium": "Stadiums",
    "Continent": "Continents",
    "League": "Leagues",
    "DomesticCup": "Cup / Continental Competitions",
    "ContinentalCompetition": "Cup / Continental Competitions",
    "Season": "Seasons",
    "LeagueMatch": "Matches",
    "CupMatch": "Matches",
    "FriendlyMatch": "Matches",
    "InternationalMatch": "Matches",
    "MatchPerformance": "Match Performances",
    "SeasonPerformance": "Match Performances",
    "PermanentTransfer": "Transfers",
    "LoanTransfer": "Transfers",
    "Transfer": "Transfers",
    "Contract": "Contracts",
    "Injury": "Injuries",
    "ScoutingReport": "Scouting Reports",
    "AttributeAssessment": "Attribute Assessments",
    "Scout": "Personnel",
    "Manager": "Personnel",
    "Coach": "Personnel",
    "Agent": "Personnel",
    "GoverningBody": "Governing Bodies",
}

counts = defaultdict(set)
uncategorised = []

for ind in onto.individuals():
    matched = False
    for cls in ind.is_a:
        cname = cls.name if hasattr(cls, "name") else str(cls)
        if cname in category_map:
            counts[category_map[cname]].add(ind.name)
            matched = True
            break
    if not matched:
        uncategorised.append(ind.name)

print("=== TABLE III VERIFIED COUNTS ===")
grand_total = 0
for cat, members in sorted(counts.items()):
    print(f"{cat}: {len(members)}")
    grand_total += len(members)

print(f"\nGrand total (categorised): {grand_total}")
print(f"Uncategorised individuals ({len(uncategorised)}):")
for u in sorted(uncategorised)[:30]:
    print(f"  {u}")