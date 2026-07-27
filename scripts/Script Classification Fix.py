from owlready2 import get_ontology
from collections import defaultdict

onto = get_ontology("Knowledge_Driven_FSO.owl").load()

category_map = {
    # Players
    "OutfieldPlayer": "Players",
    "Goalkeeper": "Players",
    # Teams
    "ClubTeam": "Club Teams",
    "NationalTeam": "National Teams",
    "YouthTeam": "Club Teams",
    # Location
    "Country": "Countries",
    "City": "Cities",
    "Stadium": "Stadiums",
    "Continent": "Continents",
    "GeographicRegion": "Countries",
    # Competitions
    "League": "Leagues",
    "DomesticCup": "Cup / Continental Competitions",
    "ContinentalCompetition": "Cup / Continental Competitions",
    "InternationalCompetition": "Cup / Continental Competitions",
    "WorldCup": "Cup / Continental Competitions",
    "AFCON": "Cup / Continental Competitions",
    # Matches
    "LeagueMatch": "Matches",
    "CupMatch": "Matches",
    "FriendlyMatch": "Matches",
    "InternationalMatch": "Matches",
    "Match": "Matches",
    # Performance
    "MatchPerformance": "Match Performances",
    "SeasonPerformance": "Match Performances",
    "GoalkeeperPerformance": "Match Performances",
    # Contracts & Transfers
    "Contract": "Contracts",
    "PermanentTransfer": "Transfers",
    "LoanTransfer": "Transfers",
    "Transfer": "Transfers",
    # Injuries
    "Injury": "Injuries",
    "ACLInjury": "Injuries",
    "MuscleInjury": "Injuries",
    "HamstringInjury": "Injuries",
    "AnkleInjury": "Injuries",
    "KneeInjury": "Injuries",
    # Scouting
    "ScoutingReport": "Scouting Reports",
    "LiveScoutingReport": "Scouting Reports",
    "VideoScoutingReport": "Scouting Reports",
    "DataScoutingReport": "Scouting Reports",
    # Attribute Assessments
    "AttributeAssessment": "Attribute Assessments",
    "TechnicalAssessment": "Attribute Assessments",
    "PhysicalAssessment": "Attribute Assessments",
    "TacticalAssessment": "Attribute Assessments",
    "PsychologicalAssessment": "Attribute Assessments",
    # Personnel
    "Scout": "Personnel",
    "Manager": "Personnel",
    "Coach": "Personnel",
    "Agent": "Personnel",
    "Referee": "Personnel",
    # Governing Bodies
    "GoverningBody": "Governing Bodies",
    # Seasons
    "Season": "Seasons",
    # Ancillary
    "PlayingStyle": "Ancillary",
    "Formation": "Ancillary",
    "GoalkeeperPosition": "Ancillary",
    "DefenderPosition": "Ancillary",
    "MidfielderPosition": "Ancillary",
    "ForwardPosition": "Ancillary",
    "CenterBack": "Ancillary",
    "LeftBack": "Ancillary",
    "RightBack": "Ancillary",
    "WingBack": "Ancillary",
    "CentralMidfielder": "Ancillary",
    "AttackingMidfielder": "Ancillary",
    "DefensiveMidfielder": "Ancillary",
    "WideMidfielder": "Ancillary",
    "Striker": "Ancillary",
    "CenterForward": "Ancillary",
    "LeftWinger": "Ancillary",
    "RightWinger": "Ancillary",
    "Position": "Ancillary",
    "TechnicalAttribute": "Ancillary",
    "PhysicalAttribute": "Ancillary",
    "TacticalAttribute": "Ancillary",
    "PsychologicalAttribute": "Ancillary",
    "AttributeType": "Ancillary",
    "InjuryType": "Ancillary",
    "PitchZone": "Ancillary",
    "PlayerRole": "Ancillary",
}

counts = defaultdict(set)
still_uncategorised = []

for ind in onto.individuals():
    matched = False
    for cls in ind.is_a:
        cname = cls.name if hasattr(cls, "name") else str(cls)
        if cname in category_map:
            counts[category_map[cname]].add(ind.name)
            matched = True
            break
    if not matched:
        # Show us what class it actually has
        classes = [c.name for c in ind.is_a if hasattr(c, "name")]
        still_uncategorised.append((ind.name, classes))

print("=== FINAL TABLE III COUNTS ===")
table_order = [
    "Players", "Club Teams", "National Teams", "Countries",
    "Cities", "Stadiums", "Continents", "Leagues",
    "Cup / Continental Competitions", "Seasons", "Governing Bodies",
    "Matches", "Match Performances", "Transfers", "Contracts",
    "Injuries", "Scouting Reports", "Attribute Assessments",
    "Personnel", "Ancillary",
]
grand_total = 0
for cat in table_order:
    n = len(counts.get(cat, set()))
    grand_total += n
    print(f"  {cat}: {n}")

print(f"\nGrand total: {grand_total}")

if still_uncategorised:
    print(f"\nStill uncategorised ({len(still_uncategorised)}) — add these class names to the map:")
    for name, classes in still_uncategorised[:20]:
        print(f"  {name} → classes: {classes}")