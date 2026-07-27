from owlready2 import get_ontology
from collections import defaultdict

onto = get_ontology("Knowledge_Driven_FSO.owl").load()

already_mapped = {
    "OutfieldPlayer","Goalkeeper","ClubTeam","NationalTeam","YouthTeam",
    "Country","City","Stadium","Continent","League","DomesticCup",
    "ContinentalCompetition","Season","LeagueMatch","CupMatch",
    "FriendlyMatch","InternationalMatch","Match","MatchPerformance",
    "SeasonPerformance","GoalkeeperPerformance","Contract",
    "PermanentTransfer","LoanTransfer","Transfer","Injury",
    "ScoutingReport","AttributeAssessment","Scout","Manager",
    "Coach","Agent","Referee","GoverningBody","GeographicRegion",
}

class_buckets = defaultdict(list)

for ind in onto.individuals():
    matched = any(
        (cls.name if hasattr(cls,"name") else "") in already_mapped
        for cls in ind.is_a
    )
    if not matched:
        classes = [c.name for c in ind.is_a if hasattr(c, "name")]
        key = ", ".join(sorted(classes)) if classes else "NO CLASS"
        class_buckets[key].append(ind.name)

print("=== UNMAPPED INDIVIDUALS GROUPED BY CLASS NAME ===")
print(f"Total unmapped: {sum(len(v) for v in class_buckets.values())}\n")
for cls_name, members in sorted(class_buckets.items()):
    print(f"Class '{cls_name}' → {len(members)} individuals")
    for m in members[:3]:
        print(f"    e.g. {m}")
    if len(members) > 3:
        print(f"    ... and {len(members)-3} more")