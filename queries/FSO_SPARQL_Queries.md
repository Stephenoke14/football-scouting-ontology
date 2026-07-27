========================================================================

&#x20; **FOOTBALL SCOUTING ONTOLOGY (FSO)**

&#x20; **SPARQL 1.1 Query Catalogue**

&#x20; **For use in Protégé 5.6 SPARQL Query Tab**

========================================================================



SETUP INSTRUCTIONS:

&#x20; 1. Open Protégé 5.6 and load Knowledge\_Driven\_FSO\_final.owl

&#x20; 2. Click the SPARQL Query tab

&#x20; 3. Copy the FULL query including PREFIX lines into the input box

&#x20; 4. Click Execute

&#x20; NOTE: SPARQL queries do NOT require the reasoner to be running.



MANDATORY PREFIX BLOCK (must appear at the top of every query):

&#x20; PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

&#x20; PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

&#x20; PREFIX xsd:  <http://www.w3.org/2001/XMLSchema#>



========================================================================

&#x20;**SARQL QUERIES**

========================================================================



\------------------------------------------------------------------------

**SPARQL-1 |**

**NAME: Distribution of Nigerian Super Eagles Players Across Leagues**

NOTE: Previously mislabelled in paper as "AFCON 2025 Total Goals" —

&#x20;     this query counts PLAYERS per league, not goals.

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?LeagueName (STR(COUNT(DISTINCT ?p)) AS ?PlayerCount)

WHERE {

&#x20; ?p fso:playsFor fso:Nigeria\_NT ;

&#x20;    fso:playsFor ?club .

&#x20; FILTER(?club != fso:Nigeria\_NT)

&#x20; ?club fso:belongsToLeague ?league .

&#x20; OPTIONAL { ?league rdfs:label ?lbl . }

&#x20; BIND(COALESCE(STR(?lbl),

&#x20;   REPLACE(STRAFTER(STR(?league),"#"),"\_"," ")) AS ?LeagueName)

}

GROUP BY ?LeagueName

ORDER BY DESC(COUNT(DISTINCT ?p)) ?LeagueName



EXPECTED RESULT:

&#x20; LeagueName                  | PlayerCount

&#x20; Premier League              | 4

&#x20; Super Lig		      | 4

&#x20; Belgian Pro League          | 3

&#x20; La Liga                     | 3

&#x20; Serie A                     | 2 

&#x20; Czech First League	      | 1                  





\------------------------------------------------------------------------

**SPARQL-2 |**

**NAME: AFCON 2025 Total Goals by Nigerian Players**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName (STR(SUM(?g)) AS ?TotalGoals)

WHERE {

&#x20; ?m fso:partOfCompetition fso:Africa\_Cup\_of\_Nations\_2025 .

&#x20; ?p fso:playsFor fso:Nigeria\_NT ;

&#x20;    fso:hasPerformance ?perf .

&#x20; ?perf fso:performedIn ?m ;

&#x20;       fso:goals ?g .

&#x20; OPTIONAL { ?p rdfs:label ?pLbl . }

&#x20; BIND(COALESCE(STR(?pLbl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

}

GROUP BY ?PlayerName

ORDER BY DESC(SUM(?g)) ?PlayerName



EXPECTED RESULT:

&#x20; PlayerName          | TotalGoals

&#x20; Raphael Onyedika    | 2

&#x20; Akor Adams          | 1

&#x20; Paul Onuachu        | 1

&#x20; Victor Osimhen      | 1





\------------------------------------------------------------------------

**SPARQL-3 |** 

**NAME: AFCON 2025 Match Results with Home and Away Scores**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT DISTINCT ?MatchName ?HomeTeam ?AwayTeam

&#x20; (STR(?hs) AS ?HomeScore)

&#x20; (STR(?as) AS ?AwayScore)

WHERE {

&#x20; ?m fso:partOfCompetition fso:Africa\_Cup\_of\_Nations\_2025 ;

&#x20;    fso:homeTeam ?ht ;

&#x20;    fso:awayTeam ?at ;

&#x20;    fso:homeScore ?hs ;

&#x20;    fso:awayScore ?as .

&#x20; OPTIONAL { ?m  rdfs:label ?mLbl  . }

&#x20; OPTIONAL { ?ht rdfs:label ?htLbl . }

&#x20; OPTIONAL { ?at rdfs:label ?atLbl . }

&#x20; BIND(COALESCE(STR(?mLbl),

&#x20;   REPLACE(STRAFTER(STR(?m),"#"),"\_"," "))   AS ?MatchName)

&#x20; BIND(COALESCE(STR(?htLbl),

&#x20;   REPLACE(STRAFTER(STR(?ht),"#"),"\_"," "))  AS ?HomeTeam)

&#x20; BIND(COALESCE(STR(?atLbl),

&#x20;   REPLACE(STRAFTER(STR(?at),"#"),"\_"," "))  AS ?AwayTeam)

}

ORDER BY ?MatchName



EXPECTED RESULT:

&#x20; MatchName                           | HomeTeam           | AwayTeam              | HomeScore | AwayScore

&#x20; Algeria vs Nigeria (AFCON 2025 QF)  | Algeria NT         | Nigeria National Team | 0         | 2

&#x20; Nigeria vs Morocco (AFCON SF)       | Nigeria NT         | Morocco NT            | 0         | 0

&#x20; Uganda vs Nigeria (AFCON 2025 Group)| Uganda NT          | Nigeria National Team | 1         | 3





\------------------------------------------------------------------------

**SPARQL-4 |**

**NAME: Arsenal players with market value >€50M and England caps**

CQ: "Which Arsenal FC players have market values exceeding €50 million

&#x20;    and hold international caps for England?"

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName

&#x20;      (STR(?val)  AS ?MarketValueEuro)

&#x20;      (STR(?caps) AS ?EnglandCaps)

WHERE {

&#x20; ?p fso:playsFor fso:Arsenal ;

&#x20;    fso:hasNationality fso:England ;

&#x20;    fso:marketValueEuro ?val ;

&#x20;    fso:internationalCaps ?caps .

&#x20; FILTER(?val > 50000000)

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

}

ORDER BY DESC(?val)



EXPECTED RESULT:

&#x20; PlayerName       | MarketValueEuro | EnglandCaps

&#x20; Bukayo Saka      | 160000000.0     | 48

&#x20; Declan Rice      | 130000000.0     | 62

&#x20; Eberechi Eze     | 70000000.0      | 10

CQ1 STATUS: SATISFIED



\------------------------------------------------------------------------

**SPARQL-5 |**

**NAME: Nigerian players in European leagues with Sign immediately rec.**

CQ: "Which Nigerian Super Eagles players active in European leagues

&#x20;    have scouting recommendations of 'Sign immediately'?"

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName ?ClubName ?LeagueName ?Recommendation WHERE {

&#x20; ?p fso:hasNationality fso:Nigeria ;

&#x20;    fso:playsFor fso:Nigeria\_NT ;

&#x20;    fso:playsFor ?club ;

&#x20;    fso:hasScoutingReport ?sr .

&#x20; FILTER(?club != fso:Nigeria\_NT)

&#x20; ?sr fso:recommendationLevel ?Recommendation .

&#x20; FILTER(STR(?Recommendation) = "Sign immediately")

&#x20; OPTIONAL { ?club fso:belongsToLeague ?league .

&#x20;            ?league rdfs:label ?ll }

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; OPTIONAL { ?club rdfs:label ?cl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," "))  AS ?PlayerName)

&#x20; BIND(COALESCE(STR(?cl),

&#x20;   REPLACE(STRAFTER(STR(?club),"#"),"\_"," ")) AS ?ClubName)

&#x20; BIND(COALESCE(STR(?ll),"Unknown League") AS ?LeagueName)

}

ORDER BY ?PlayerName



EXPECTED RESULT:

&#x20; PlayerName        | ClubName          | LeagueName        | Recommendation

&#x20; Ademola Lookman   | Atletico Madrid   | La Liga           | Sign immediately

&#x20; Victor Osimhen    | Galatasaray       | Turkish Super Lig | Sign immediately

CQ2 STATUS: SATISFIED



\------------------------------------------------------------------------

**SPARQL-6 |**

**NAME: Total AFCON 2025 goals by Nigerian players aggregated by club league**

CQ: "What are the total AFCON 2025 goals scored by Nigeria NT players

&#x20;    aggregated by club league?"

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?LeagueName

&#x20;      (COUNT(DISTINCT ?p) AS ?PlayerCount)

&#x20;      (SUM(?g)            AS ?TotalGoals)

WHERE {

&#x20; ?m fso:partOfCompetition fso:Africa\_Cup\_of\_Nations\_2025 .

&#x20; ?p fso:playsFor fso:Nigeria\_NT ;

&#x20;    fso:playsFor ?club ;

&#x20;    fso:hasPerformance ?perf .

&#x20; FILTER(?club != fso:Nigeria\_NT)

&#x20; ?perf fso:performedIn ?m ;

&#x20;       fso:goals ?g .

&#x20; OPTIONAL { ?club fso:belongsToLeague ?league .

&#x20;            ?league rdfs:label ?ll }

&#x20; BIND(COALESCE(STR(?ll),

&#x20;   REPLACE(STRAFTER(STR(?league),"#"),"\_"," "),

&#x20;   "Unknown League") AS ?LeagueName)

}

GROUP BY ?LeagueName

ORDER BY DESC(SUM(?g))



EXPECTED RESULT:

&#x20; LeagueName            | PlayerCount | TotalGoals

&#x20; Turkish Super Lig     | 2           | 2

&#x20; Belgian Pro League    | 1           | 2

&#x20; La Liga               | 1           | 1

CQ4 STATUS: SATISFIED





\------------------------------------------------------------------------

**SPARQL-7 | Technique: SUM, COUNT, HAVING**

**NAME: Total transfer spend per receiving club (clubs spending >€30M)**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?ClubName

&#x20;      (COUNT(DISTINCT ?t) AS ?NumberOfTransfers)

&#x20;      (SUM(?fee)          AS ?TotalSpendEuro)

WHERE {

&#x20; ?t a ?ttype .

&#x20; FILTER(?ttype IN (fso:PermanentTransfer, fso:FreeTransfer))

&#x20; ?t fso:toTeam ?club ;

&#x20;    fso:transferFeeEuro ?fee .

&#x20; FILTER(?fee > 0)

&#x20; OPTIONAL { ?club rdfs:label ?cl }

&#x20; BIND(COALESCE(STR(?cl),

&#x20;   REPLACE(STRAFTER(STR(?club),"#"),"\_"," ")) AS ?ClubName)

}

GROUP BY ?ClubName

HAVING (SUM(?fee) > 30000000)

ORDER BY DESC(SUM(?fee))



EXPECTED RESULT:

&#x20; Arsenal (highest — multiple signings > €30M each),

&#x20; Real Madrid, Bayern Munich, Galatasaray, Atletico Madrid

&#x20; shown with their total verified transfer expenditure.



\------------------------------------------------------------------------

**SPARQL-8 | Technique: SUM, COALESCE for nulls**

**NAME: Top scorers — goals and assists across all competitions**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName

&#x20;      (SUM(?g)                       AS ?TotalGoals)

&#x20;      (SUM(COALESCE(?a, 0))          AS ?TotalAssists)

&#x20;      (SUM(?g + COALESCE(?a, 0))     AS ?GoalContributions)

WHERE {

&#x20; ?p a ?ptype .

&#x20; FILTER(?ptype IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20; ?p fso:hasPerformance ?perf .

&#x20; ?perf fso:goals ?g .

&#x20; OPTIONAL { ?perf fso:assists ?a }

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

}

GROUP BY ?PlayerName

ORDER BY DESC(SUM(?g + COALESCE(?a, 0)))



EXPECTED RESULT:

&#x20; Players ranked by total goal contributions (goals + assists).

&#x20; Top results from performance data in the ontology.



\------------------------------------------------------------------------

**SPARQL-9 | Technique: FILTER NOT EXISTS**

**NAME: Scouted players with no match performance data (gap analysis)**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName ?ClubName ?Recommendation WHERE {

&#x20; ?p a ?ptype .

&#x20; FILTER(?ptype IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20; ?p fso:hasScoutingReport ?sr ;

&#x20;    fso:playsFor ?club .

&#x20; ?sr fso:recommendationLevel ?Recommendation .

&#x20; FILTER NOT EXISTS { ?p fso:hasPerformance ?perf }

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; OPTIONAL { ?club rdfs:label ?cl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

&#x20; BIND(COALESCE(STR(?cl),

&#x20;   REPLACE(STRAFTER(STR(?club),"#"),"\_"," ")) AS ?ClubName)

}

ORDER BY ?Recommendation ?PlayerName



USE CASE:

&#x20; Identifies data coverage gaps — scouted players without match

&#x20; statistics. Useful for prioritising data population tasks.



\------------------------------------------------------------------------

**SPARQL-10 | Technique: SUM, AVG, COUNT by group**

**NAME: Total squad market value grouped by nationality**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?Nationality

&#x20;      (COUNT(DISTINCT ?p) AS ?PlayerCount)

&#x20;      (SUM(?val)          AS ?TotalValueEuro)

&#x20;      (AVG(?val)          AS ?AvgValueEuro)

WHERE {

&#x20; ?p a ?ptype .

&#x20; FILTER(?ptype IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20; ?p fso:hasNationality ?nat ;

&#x20;    fso:marketValueEuro ?val .

&#x20; OPTIONAL { ?nat rdfs:label ?nl }

&#x20; BIND(COALESCE(STR(?nl),

&#x20;   REPLACE(STRAFTER(STR(?nat),"#"),"\_"," ")) AS ?Nationality)

}

GROUP BY ?Nationality

ORDER BY DESC(SUM(?val))



EXPECTED RESULT:

&#x20; England (Saka €160M + Rice €130M + White + others = highest total),

&#x20; Nigeria (Osimhen €75M + Lookman €70M + 36 others),

&#x20; Spain, Brazil, Germany shown with aggregated values.



\------------------------------------------------------------------------

**SPARQL-11 | Technique: Nested subquery, live AVG computation**

**NAME: Above-average-value players with their scouting recommendation**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName ?ClubName

&#x20;      (STR(?val) AS ?MarketValueEuro)

&#x20;      ?Recommendation

WHERE {

&#x20; ?p a ?ptype .

&#x20; FILTER(?ptype IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20; ?p fso:marketValueEuro ?val ;

&#x20;    fso:playsFor ?club ;

&#x20;    fso:hasScoutingReport ?sr .

&#x20; ?sr fso:recommendationLevel ?Recommendation .

&#x20; {

&#x20;   SELECT (AVG(?v) AS ?avgVal) WHERE {

&#x20;     ?px a ?t .

&#x20;     FILTER(?t IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20;     ?px fso:marketValueEuro ?v .

&#x20;   }

&#x20; }

&#x20; FILTER(?val > ?avgVal)

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; OPTIONAL { ?club rdfs:label ?cl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

&#x20; BIND(COALESCE(STR(?cl),

&#x20;   REPLACE(STRAFTER(STR(?club),"#"),"\_"," ")) AS ?ClubName)

}

ORDER BY DESC(?val)



NOTE: Uses a nested subquery to compute the live average market value

&#x20;     across all players. No hardcoded threshold — adapts to data.

&#x20;     Requires full SPARQL 1.1 support. Works in Protege 5.6.



\------------------------------------------------------------------------

**SPARQL-12 | Technique: 5-entity join, nested OPTIONAL**

**NAME: Full match report — fixtures with scorers and competition context**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT DISTINCT ?Competition ?MatchName

&#x20;      ?HomeTeam (STR(?hs) AS ?HomeScore)

&#x20;      ?AwayTeam (STR(?as) AS ?AwayScore)

&#x20;      ?GoalScorer (STR(?g) AS ?Goals)

WHERE {

&#x20; ?m fso:partOfCompetition ?comp ;

&#x20;    fso:homeTeam ?ht ;

&#x20;    fso:awayTeam ?at ;

&#x20;    fso:homeScore ?hs ;

&#x20;    fso:awayScore ?as .

&#x20; OPTIONAL {

&#x20;   ?p fso:hasPerformance ?perf .

&#x20;   ?perf fso:performedIn ?m ;

&#x20;         fso:goals ?g .

&#x20;   FILTER(?g > 0)

&#x20;   OPTIONAL { ?p rdfs:label ?pl }

&#x20;   BIND(COALESCE(STR(?pl),

&#x20;     REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?GoalScorer)

&#x20; }

&#x20; OPTIONAL { ?m    rdfs:label ?ml  }

&#x20; OPTIONAL { ?ht   rdfs:label ?htl }

&#x20; OPTIONAL { ?at   rdfs:label ?atl }

&#x20; OPTIONAL { ?comp rdfs:label ?cl  }

&#x20; BIND(COALESCE(STR(?cl),

&#x20;   REPLACE(STRAFTER(STR(?comp),"#"),"\_"," ")) AS ?Competition)

&#x20; BIND(COALESCE(STR(?ml),

&#x20;   REPLACE(STRAFTER(STR(?m),"#"),"\_"," "))   AS ?MatchName)

&#x20; BIND(COALESCE(STR(?htl),

&#x20;   REPLACE(STRAFTER(STR(?ht),"#"),"\_"," "))  AS ?HomeTeam)

&#x20; BIND(COALESCE(STR(?atl),

&#x20;   REPLACE(STRAFTER(STR(?at),"#"),"\_"," "))  AS ?AwayTeam)

}

ORDER BY ?Competition ?MatchName DESC(?g)



EXPECTED RESULT:

&#x20; Every match in the ontology with its score, competition,

&#x20; and the names of players who scored. Matches without

&#x20; performance data still appear (OPTIONAL ensures inclusion).



\------------------------------------------------------------------------

**SPARQL-13 | Technique: Multi-property join, full profile**

**NAME: All players — complete profile (club, nationality, value, caps)**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName ?ClubName ?Nationality

&#x20;      (STR(?val)  AS ?MarketValueEuro)

&#x20;      (STR(?caps) AS ?InternationalCaps)

WHERE {

&#x20; ?p a ?ptype .

&#x20; FILTER(?ptype IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20; ?p fso:playsFor ?club ;

&#x20;    fso:hasNationality ?nat .

&#x20; FILTER NOT EXISTS { ?club a fso:NationalTeam }

&#x20; OPTIONAL { ?p fso:marketValueEuro ?val }

&#x20; OPTIONAL { ?p fso:internationalCaps ?caps }

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; OPTIONAL { ?club rdfs:label ?cl }

&#x20; OPTIONAL { ?nat rdfs:label ?nl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

&#x20; BIND(COALESCE(STR(?cl),

&#x20;   REPLACE(STRAFTER(STR(?club),"#"),"\_"," ")) AS ?ClubName)

&#x20; BIND(COALESCE(STR(?nl),

&#x20;   REPLACE(STRAFTER(STR(?nat),"#"),"\_"," ")) AS ?Nationality)

}

ORDER BY DESC(?val)



EXPECTED RESULT:

&#x20; All 93 players with their current club, nationality, market

&#x20; value and caps. Ordered by market value descending.

&#x20; Top: Lamine Yamal €250M, Vinicius Junior €200M,

&#x20;      Jude Bellingham €200M, Erling Haaland €200M...



\------------------------------------------------------------------------

**SPARQL-14 | Technique: Contract status filter**

**NAME: All active contracts with expiry dates and weekly wages**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName ?ContractEnd

&#x20;      (STR(?wage) AS ?WeeklyWageEuro)

&#x20;      ?Status

WHERE {

&#x20; ?p a ?ptype .

&#x20; FILTER(?ptype IN (fso:OutfieldPlayer, fso:Goalkeeper))

&#x20; ?p fso:hasContract ?con .

&#x20; ?con fso:contractEnd ?ContractEnd .

&#x20; OPTIONAL { ?con fso:weeklyWageEuro ?wage }

&#x20; OPTIONAL { ?con fso:contractStatus ?Status }

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

}

ORDER BY ?ContractEnd



EXPECTED RESULT:

&#x20; All players with contract records showing expiry date, wage

&#x20; and status. Terminated contracts show "Terminated" status.

&#x20; Loan contracts show "Active — on loan at \[club]" status.

&#x20; Active contracts show expiry dates between 2026-2028.



\------------------------------------------------------------------------

**SPARQL-15 | Technique: Scouting report full detail**

**NAME: Complete scouting report data — rating, recommendation, scout**

\------------------------------------------------------------------------

PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>

PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>



SELECT ?PlayerName ?ReportType

&#x20;      (STR(?rating)    AS ?OverallRating)

&#x20;      (STR(?potential) AS ?PotentialRating)

&#x20;      ?Recommendation

&#x20;      ?ScoutName

WHERE {

&#x20; ?p fso:hasScoutingReport ?sr .

&#x20; ?sr a ?rtype .

&#x20; OPTIONAL { ?sr fso:overallRating    ?rating }

&#x20; OPTIONAL { ?sr fso:potentialRating  ?potential }

&#x20; OPTIONAL { ?sr fso:recommendationLevel ?Recommendation }

&#x20; OPTIONAL { ?sr fso:createdBy ?scout .

&#x20;            ?scout rdfs:label ?sl }

&#x20; OPTIONAL { ?p rdfs:label ?pl }

&#x20; BIND(COALESCE(STR(?pl),

&#x20;   REPLACE(STRAFTER(STR(?p),"#"),"\_"," ")) AS ?PlayerName)

&#x20; BIND(REPLACE(STRAFTER(STR(?rtype),"#"),"\_"," ") AS ?ReportType)

&#x20; BIND(COALESCE(STR(?sl),"Unknown Scout") AS ?ScoutName)

}

ORDER BY DESC(?rating)



EXPECTED RESULT:

&#x20; 12 rows showing all scouting report instances with their

&#x20; player, type, ratings, recommendation and authoring scout.

&#x20; Ordered by overall rating descending.



========================================================================

&#x20; END OF SPARQL QUERY CATALOGUE

&#x20; Total queries: 15

&#x20; Author: Stephen Eyitayo Oke | Ulster University | ORCID: 0009-0007-4339-8193

&#x20; Ontology IRI: http://www.semanticweb.org/ontologies/football-scouting#

========================================================================



