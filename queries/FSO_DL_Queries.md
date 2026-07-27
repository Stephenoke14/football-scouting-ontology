========================================================================

&#x20; **FOOTBALL SCOUTING ONTOLOGY (FSO)**

&#x20; **Description Logic (DL) Query Catalogue — Manchester OWL Syntax**

&#x20; **For use in Protégé 5.6 DL Query Tab**

========================================================================



SETUP INSTRUCTIONS:

&#x20; 1. Open Protégé 5.6 and load Knowledge\_Driven\_FSO\_final.owl

&#x20; 2. Click Reasoner menu → Select HermiT

&#x20; 3. Click Reasoner menu → Classify ontology

&#x20; 4. Wait for the green tick in the bottom status bar

&#x20; 5. Click the DL Query tab

&#x20; 6. Copy any query below into the input box and press Enter



NAMING RULE (important):

&#x20; Protégé splits camelCase names with spaces and requires single quotes.

&#x20; Example: playsFor → 'plays For'

&#x20;          hasPerformance → 'has Performance'

&#x20;          OutfieldPlayer → 'Outfield Player'

&#x20; Single-word names need no quotes: Player, Match, Arsenal, Goalkeeper



**========================================================================**

**DL QUERIES**

**========================================================================**



\------------------------------------------------------------------------

**DL-1** 

**NAME: All Arsenal FC Players**

\------------------------------------------------------------------------

Player and ('plays For' value Arsenal)



EXPECTED RESULT:

&#x20; Returns 21 Arsenal first-team populated player instances 



\------------------------------------------------------------------------

**DL-2 |**

**NAME: All Matches Linked to a Competition**

\------------------------------------------------------------------------

Match and ('part Of Competition' some Competition)



EXPECTED RESULT:

&#x20; Returns all 18 match instances including:

&#x20; Arsenal vs Spurs, Arsenal vs Liverpool, Arsenal vs Chelsea,

&#x20; Arsenal vs Manchester City, Arsenal vs PSG (UCL),

&#x20; Sporting CP vs Arsenal (UCL), Real Madrid vs Barcelona,

&#x20; Bayern Munich vs Borussia Dortmund, Liverpool vs Man City,

&#x20; Crystal Palace vs Arsenal, Man City vs Man United,

&#x20; Inter Milan vs AC Milan,

&#x20; Algeria vs Nigeria (AFCON 2025 QF),

&#x20; Uganda vs Nigeria (AFCON 2025 Group),

&#x20; Nigeria vs Morocco (AFCON 2025 SF),

&#x20; Nigeria vs Cameroon (AFCON 2023 R16),

&#x20; Atalanta vs Inter Milan (Serie A),

&#x20; Napoli vs Inter Milan (Serie A).



\------------------------------------------------------------------------

**DL-3 |**

**NAME: Players with Assists Recorded in a Performance**

\------------------------------------------------------------------------

Player and ('plays For' some

&#x20; ('Club Team' and

&#x20;   ('competes In' value 'UEFA Champions League')))



EXPECTED RESULT:

&#x20; Returns 33 player instances who belong to a team that competes in the 

&#x20; UEFA Champions League Tournament including Bukayo Saka,

&#x20; Declan Rice, Ademola Lookman, Gabriel Martinelli, Erling Haaland,

&#x20; Jude Bellingham, Lamine Yamal and others.

NOTE: Requires HermiT reasoner to be fully classified first.





\------------------------------------------------------------------------

**DL-4 |**

**NAME: Arsenal Players with Value > €50M and England International Caps**

\------------------------------------------------------------------------

Player and

&#x20; ('plays For' value Arsenal) and

&#x20; ('has Nationality' value England)



EXPECTED RESULT:

&#x20; Returns Bukayo Saka, Declan Rice, Ben White, etc

&#x20; (Market value and caps data verified in SPARQL-CQ1 below —

&#x20;  DL alone retrieves the players; SPARQL adds the numeric filter)

NOTE: For the full numeric-filtered version use SPARQL-CQ1.

&#x20;     DL handles class and property restrictions cleanly here.





\------------------------------------------------------------------------

**DL-5 |**

**NAME: Nigerian Players with a Sign Immediately Scouting Recommendation**

\------------------------------------------------------------------------

Player and

&#x20; ('has Nationality' value Nigeria) and

&#x20; ('has Scouting Report' some 'Scouting Report')



EXPECTED RESULT:

&#x20; Returns Nigerian players with formal scouting assessments on record.

&#x20; Victor Osimhen and Ademola Lookman have Sign immediately

&#x20; recommendations. For exact recommendation-level filtering use

&#x20; SPARQL-CQ2 which filters on the recommendationLevel string value.

NOTE: DL cannot filter on string data values directly —

&#x20;     SPARQL-CQ2 provides the complete answer for CQ2.





\------------------------------------------------------------------------

**DL-6 |**

**NAME: Players with Both a Transfer Record and an Injury Record**

\------------------------------------------------------------------------

Player and

&#x20; ('has Transfer' some Transfer) and

&#x20; ('has Injury' some Injury)



EXPECTED RESULT:

&#x20; Returns players with both a transfer instance and an injury instance

&#x20; linked — Declan Rice and Harry Kane expected (both have ACL/injury

&#x20; records and high-value transfer records).

NOTE: For fee threshold filtering (>€100M) use SPARQL-CQ3.





\------------------------------------------------------------------------

**DL-7 |**

**NAME: Nigerian Players with AFCON Performance Records**

\------------------------------------------------------------------------

Player and

&#x20; ('has Nationality' value Nigeria) and

&#x20; ('has Performance' some 'Match Performance')



EXPECTED RESULT:

&#x20; Returns Nigerian players who have at least one MatchPerformance

&#x20; instance in the ontology. Full goal aggregation per league requires

&#x20; SPARQL-CQ4 which is the definitive answer for CQ4.





\------------------------------------------------------------------------

**DL-8 |**

**NAME: All Goalkeepers**

\------------------------------------------------------------------------

Goalkeeper



EXPECTED RESULT:

&#x20; Returns 10 populated goalkeeper instances including David Raya, 

&#x20; Kepa Arrizabalaga, Alisson Becker, etc

&#x20; 



\------------------------------------------------------------------------

**DL-9 |**

**NAME: All National Teams**

\------------------------------------------------------------------------

'National Team'



EXPECTED RESULT:

&#x20; Returns all 19 national team instances including Nigeria\_NT,

&#x20; England, Brazil, Germany, France, Spain, Argentina, Italy,

&#x20; Netherlands, Portugal, Belgium, Ghana, Cameroon, Morocco,

&#x20; Algeria, Uganda, Guinea-Bissau, Senegal, Egypt.



\------------------------------------------------------------------------

**DL-10 |**

**NAME: All Club Teams**

\------------------------------------------------------------------------

'Club Team'



EXPECTED RESULT:

&#x20; Returns all 83 club team instances in the ontology spanning

&#x20; Premier League, La Liga, Serie A, Bundesliga, Ligue 1,

&#x20; Turkish Super Lig, Belgian Pro League, and African leagues.



\------------------------------------------------------------------------

**DL-11 |**

**NAME: All Nigerian Players**

\------------------------------------------------------------------------

Player and ('has Nationality' value Nigeria)



EXPECTED RESULT:

&#x20; Returns all 38 Nigerian-nationality players including Victor Osimhen,

&#x20; Ademola Lookman, Samuel Chukwueze, Raphael Onyedika, Alex Iwobi,

&#x20; Calvin Bassey, Taiwo Awoniyi, Ola Aina, Moses Simon, Wilfred Ndidi,

&#x20; Victor Boniface, Terem Moffi, Frank Onyeka, Fisayo Dele-Bashiru,

&#x20; and all other Nigerian players populated in the ontology.



\------------------------------------------------------------------------

**DL-12 |**

**NAME: All Outfield Players**

\------------------------------------------------------------------------

'Outfield Player'



EXPECTED RESULT:

&#x20; Returns all 83 populated outfield player instances (excludes goalkeepers).





\-------------|-----------------------------------------------------------

**DL-13**

**NAME: Players with a Scouting Report on Record**

\------------------------------------------------------------------------

Player and ('has Scouting Report' some 'Scouting Report')



EXPECTED RESULT:

&#x20; Returns 10 player instances with formal scouting assessments:

&#x20; Viktor Gyokeres, Eberechi Eze, Victor Osimhen, Ademola Lookman,

&#x20; Lamine Yamal, Florian Wirtz, Bukayo Saka, etc.





\------------------------------------------------------------------------

**DL-14|**

**NAME: Players with Both Match Performance and Scouting Report**

\------------------------------------------------------------------------

Player and

&#x20; ('has Performance' some 'Match Performance') and

&#x20; ('has Scouting Report' some 'Scouting Report')



EXPECTED RESULT:

&#x20; Returns players fully documented in both dimensions —

&#x20; those with match statistics AND formal scouting assessments.

&#x20; A smaller subset than either restriction alone.



\------------------------------------------------------------------------

**DL-15 |**

**NAME: Players with a Contract Record**

\------------------------------------------------------------------------

Player and ('has Contract' some Contract)



EXPECTED RESULT:

&#x20; Returns all players who have a contract instance linked —

&#x20; both active contracts and terminated/expired ones.





\------------------------------------------------------------------------

**DL-16 |**

**NAME: Players with a Transfer History**

\------------------------------------------------------------------------

Player and ('has Transfer' some Transfer)



EXPECTED RESULT:

&#x20; Returns players with at least one transfer record:

&#x20; Rice, Havertz, Osimhen, Palmer, Bellingham,

&#x20; Mbappe, Kane, Gyokeres, Lookman and others.





\------------------------------------------------------------------------

**DL-17 |**

**NAME: Players in Both Club and National Team Simultaneously**

\------------------------------------------------------------------------

Player and

&#x20; ('plays For' some 'Club Team') and

&#x20; ('plays For' some 'National Team')



EXPECTED RESULT:

&#x20; Returns all players who have both a club and a national team

&#x20; affiliation — effectively all international players in the ontology.





\------------------------------------------------------------------------

**DL-18 |**

**NAME: Teams that Compete in the Champions League**

\------------------------------------------------------------------------

'Club Team' and ('competes In' value 'UEFA Champions League')



EXPECTED RESULT:

&#x20; Returns Arsenal, Real Madrid, Inter Milan, Bayern Munich and

&#x20; other UCL-participating clubs represented in the ontology.



========================================================================

&#x20; END OF DL QUERY CATALOGUE

&#x20; Total queries: 18 

&#x20; Author: Stephen Eyitayo Oke | Ulster University | ORCID: 0009-0007-4339-8193

&#x20; Ontology IRI: http://www.semanticweb.org/ontologies/football-scouting#

========================================================================



