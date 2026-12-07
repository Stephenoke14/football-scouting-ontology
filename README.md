# Football Scouting Ontology (FSO)

> **A Knowledge-Driven Football Scouting Ontology for Scout Decision Support**

[![OWL 2 DL](https://img.shields.io/badge/OWL-2%20DL-blue)](https://www.w3.org/TR/owl2-overview/)
[![Reasoner](https://img.shields.io/badge/Reasoner-HermiT%201.4.3%20%7C%20Pellet-green)](http://hermit-reasoner.com/)
[![Protégé](https://img.shields.io/badge/Built%20with-Prot%C3%A9g%C3%A9%205.6-orange)](https://protege.stanford.edu/)
[![Ontology licence](https://img.shields.io/badge/Ontology-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![Code licence](https://img.shields.io/badge/Code-MIT-yellow)](LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--4339--8193-brightgreen)](https://orcid.org/0009-0007-4339-8193)

---

## Overview

The **Football Scouting Ontology (FSO)** is an OWL 2 DL ontology that brings football scouting knowledge into one machine-readable framework. Clubs collect a lot of data on players, but it is scattered: match statistics in one place, contracts and transfers in another, and a scout's own judgement often locked in a free-text report. FSO links these together so that a reasoner or a query can work across all of them at once.

FSO covers:
- Player biographical and performance attributes
- Team structures and competition hierarchies
- Transfer histories and contract details
- Injury records and recovery timelines
- Scouting reports, attribute assessments and recommendation levels
- African football, including the Nigerian Super Eagles and AFCON 2025

The ontology has been checked for consistency with both the **HermiT 1.4.3** and **Pellet** reasoners, and scanned with the OOPS! pitfall scanner.

---

## Key Statistics

| Metric | Value |
|---|---|
| Classes | 175 |
| Object properties | 44 |
| Data properties | 63 |
| Total properties | 107 |
| Named individuals | 620 |
| Total axioms | 5,396 |
| Logical axioms | 3,614 |
| Declaration axioms | 913 |
| SubClassOf axioms | 150 |
| DisjointClasses axioms | 3 |
| Annotation properties | 11 |
| DL expressivity | ALCHOIQ(D) |
| Consistency (HermiT 1.4.3) | Verified, satisfiable |
| Consistency (Pellet) | Verified, satisfiable |
| OOPS! critical pitfalls (P10 to P13) | 0 |

These figures come from the Ontology metrics tab in Protégé 5.6 for the file in this repository.

---

## Repository Structure

```
football-scouting-ontology/
│
├── Knowledge_Driven_FSO.owl            # The ontology (RDF/XML, saved from Protégé 5.6)
│
├── queries/
│   ├── FSO_DL_Queries.txt              # DL queries (Manchester OWL Syntax) for the Protégé DL Query tab
│   └── FSO_SPARQL_Queries.txt          # SPARQL 1.1 queries for the Protégé SPARQL Query tab
│
├── scripts/
│   └── count_individuals_fixed.py      # Counts individuals per Table III category (expects 620)
│
├── LICENSE                             # MIT licence (code)
└── README.md
```

---

## Requirements

### To open and explore the ontology
- [Protégé 5.6](https://protege.stanford.edu/products.php) is recommended
- Java 8 or later (needed by Protégé)
- HermiT 1.4.3 (bundled with Protégé 5.6)
- Pellet (available as a Protégé plugin)

### To run the Python scripts
```
Python 3.8 or later
rdflib
```

```bash
pip install rdflib
```

---

## Quick Start

1. Open `Knowledge_Driven_FSO.owl` in Protégé 5.6.
2. From the **Reasoner** menu choose **HermiT 1.4.3** and click **Start reasoner**. Wait for it to finish.
3. Open the **DL Query** tab and try a query, for example:

   ```
   Player and ('plays For' value Arsenal)
   ```

   This returns the 21 Arsenal first-team players modelled for 2025/26.

4. Other quick checks:

   | Query | Expected result |
   |---|---|
   | `Player and ('has Nationality' value Nigeria)` | 38 players |
   | `'Club Team'` | 82 club teams |
   | `Match and ('part Of Competition' some Competition)` | 18 matches |

   Protégé shows names with spaces and requires single quotes, so `playsFor` is written `'plays For'` and `OutfieldPlayer` is written `'Outfield Player'`.

5. For SPARQL, open the **SPARQL Query** tab (no reasoner is needed) and start every query with:

   ```
   PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>
   PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
   ```

---

## Instance Data Coverage

FSO is populated with **620 named individuals** across 20 entity types, reflecting the 2025/26 football season.

| Entity type | Count | Notable examples |
|---|---|---|
| Players (outfield and goalkeeper) | 93 | Saka, Rice, Odegaard, Osimhen, Lookman, Gyokeres, Eze |
| Club teams | 82 | Arsenal, Galatasaray, Atletico Madrid, Enyimba FC |
| National teams | 19 | Nigeria Super Eagles, England, Brazil, Germany |
| Countries | 42 | Nigeria, England, Spain, Germany, Ghana |
| Cities | 31 | London, Lagos, Madrid, Munich, Rome |
| Stadiums | 29 | Emirates Stadium, Allianz Arena, Bernabeu |
| Continents | 6 | Europe, Africa, South America, North America |
| Leagues | 25 | Premier League, Serie A, La Liga, Bundesliga |
| Cup and continental competitions | 14 | AFCON 2025, UEFA Champions League 2025/26 |
| Seasons | 6 | 2022/23, 2023/24, 2024/25, 2025/26 |
| Governing bodies | 6 | FIFA, UEFA, CAF, NFF |
| Matches | 18 | Arsenal vs Tottenham, Algeria vs Nigeria (AFCON 2025 QF) |
| Match performances | 19 | Per-player goals, assists, xG, xA |
| Transfers | 27 | Rice to Arsenal (EUR 105M), Wirtz to Liverpool (EUR 117.5M) |
| Contracts | 35 | Wages, release clauses, expiry dates, status |
| Injuries | 20 | ACL and muscle injuries with recovery times |
| Scouting reports | 12 | Live, video and data-driven assessments |
| Attribute assessments | 25 | Technical, physical, psychological, tactical |
| Personnel | 36 | Scouts, managers, coaches and agents |
| Ancillary (positions, attribute types, styles) | 75 | Position definitions, playing style instances |
| **Total** | **620** | |

### Arsenal FC case study
21 first-team players for the 2025/26 season, including Bukayo Saka, Declan Rice, Martin Odegaard, William Saliba, Viktor Gyokeres, Eberechi Eze, Jurrien Timber, Riccardo Calafiori, Ben White, David Raya, Kai Havertz, Gabriel Martinelli, Gabriel Magalhaes, Martin Zubimendi, Christian Norgaard, Cristhian Mosquera, Noni Madueke, Kepa Arrizabalaga, Myles Lewis-Skelly, Gabriel Jesus and Leandro Trossard.

### Nigerian Super Eagles case study
38 players with Nigerian nationality. Twenty-nine of them are linked to the Nigeria national team, and the other nine are Nigerian players at clubs abroad. Together they play for 32 clubs in 18 leagues, including leagues in South Africa and Tanzania. Examples include Victor Osimhen (Galatasaray), Ademola Lookman (Atletico Madrid), Victor Boniface (Bayer Leverkusen), Raphael Onyedika (Club Brugge) and Fisayo Dele-Bashiru (Lazio). Enyimba FC (Aba) represents domestic Nigerian club football.

---

## Competency Questions

FSO was designed around four representative competency questions.

| CQ | Question | Result in FSO |
|---|---|---|
| CQ1 | Which Arsenal FC players have market values above EUR 50M and hold international caps for England? | Saka (EUR 160M, 48 caps), Rice (EUR 130M, 62 caps), Eze (EUR 70M, 10 caps) |
| CQ2 | Which Nigerian Super Eagles players in European leagues have a scouting recommendation of "Sign immediately"? | Osimhen (Galatasaray), Lookman (Atletico Madrid) |
| CQ3 | Which players have a recorded transfer fee above EUR 100M and an injury history? | Florian Wirtz (EUR 117.5M, Bayer Leverkusen to Liverpool, June 2025; ACL injury, March 2022) |
| CQ4 | What are the AFCON 2025 goals scored by Nigerian players, by club league? | Onyedika 2 (Belgian Pro League), Osimhen 1 (Süper Lig), Onuachu 1 (Süper Lig), Adams 1 (La Liga) |

CQ3 as a SPARQL query:

```sparql
PREFIX fso:  <http://www.semanticweb.org/ontologies/football-scouting#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>

SELECT ?PlayerName (STR(?fee) AS ?TransferFeeEuro)
       (STR(?date) AS ?TransferDate) (STR(?start) AS ?InjuryStart)
WHERE {
  ?p fso:hasTransfer ?t ;
     fso:hasInjuryHistory ?inj .
  ?t fso:transferFeeEuro ?fee ;
     fso:transferDate ?date .
  FILTER(?fee > 100000000)
  OPTIONAL { ?inj fso:injuryStartDate ?start }
  OPTIONAL { ?p rdfs:label ?pl }
  BIND(COALESCE(STR(?pl), REPLACE(STRAFTER(STR(?p),"#"),"_"," ")) AS ?PlayerName)
}
ORDER BY DESC(?fee)
```

---

## Methodology

FSO was developed with the **METHONTOLOGY** framework:

1. Domain analysis through literature review and stakeholder consultation
2. Competency question definition
3. Conceptual modelling
4. OWL 2 DL formalisation in Protégé 5.6
5. Population with verified real-world instance data using Python (rdflib)
6. Validation by reasoning (HermiT, Pellet) and by DL and SPARQL query evaluation

---

## Data Sources

Instance data were checked against the following sources before inclusion.

| Source | Data covered |
|---|---|
| [Transfermarkt](https://www.transfermarkt.com/) | Market values, transfer fees, contract data |
| [StatsBomb Open Data](https://github.com/statsbomb/open-data) | Performance statistics (xG, xA, pass completion) |
| [Arsenal FC official website](https://www.arsenal.com/first-team/players) | Squad lists, 2025/26 season |
| [Nigeria Football Federation](https://www.thenff.com/) | Super Eagles squad data |
| Galatasaray, Atletico Madrid, Club Brugge and Lazio official sites | Player club checks |
| Wikipedia season articles | Historical transfer and performance data |
| AllNigeriaSoccer.com | Nigerian player movements |
| CAF Online | AFCON 2025 match data and results |

Access to the raw Transfermarkt and StatsBomb data is subject to their own terms and conditions.

---

## Licence

- **Code** (the scripts in `scripts/`) is released under the MIT licence. See `LICENSE`.
- **Ontology and queries** (`Knowledge_Driven_FSO.owl` and `queries/`) are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Please credit the authors when you reuse them.

---

## Citation

The accompanying paper is under review. Until it is published, please cite the repository:

```bibtex
@misc{oke2026fso,
  author = {Oke, Stephen Eyitayo and Chowdhury, Niaz and Udoh, Ekereuke},
  title  = {A Knowledge-Driven Football Scouting Ontology for Scout Decision Support},
  year   = {2026},
  note   = {Manuscript under review at Data \& Knowledge Engineering},
  url    = {https://github.com/Stephenoke14/football-scouting-ontology}
}
```

---

## Acknowledgements

The authors thank Olowookere Busayo (sports journalist) and Adeodi Elijah Dapo (grassroots football coach) for reviewing the competency question outputs.

During the preparation of this work the authors used Claude (Anthropic) to support Python script development and manuscript revision. The authors reviewed and edited the output and take full responsibility for the content. All ontology design decisions, research questions and intellectual contributions are those of the authors.

---

## Authors

| Author | ORCID |
|---|---|
| **Stephen Eyitayo Oke** (corresponding author), Ulster University | [0009-0007-4339-8193](https://orcid.org/0009-0007-4339-8193) |
| **Niaz Chowdhury**, Ulster University | [0000-0003-2227-4187](https://orcid.org/0000-0003-2227-4187) |
| **Ekereuke Udoh**, Ulster University | [0000-0003-1655-8829](https://orcid.org/0000-0003-1655-8829) |

Faculty of Computing, Ulster University, Birmingham, UK, B3 3PL

- Email: stephenoke.uk@gmail.com
- GitHub: [Stephenoke14](https://github.com/Stephenoke14)
