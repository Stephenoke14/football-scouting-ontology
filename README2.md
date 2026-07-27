# Football Scouting Ontology (FSO)

> **A Knowledge-Driven Football Scouting Ontology for Scout Decision Support**

[![OWL 2 DL](https://img.shields.io/badge/OWL-2%20DL-blue)](https://www.w3.org/TR/owl2-overview/)
[![Reasoner](https://img.shields.io/badge/Reasoner-HermiT%201.4.3%20%7C%20Pellet-green)](http://hermit-reasoner.com/)
[![Protégé](https://img.shields.io/badge/Built%20with-Prot%C3%A9g%C3%A9%205.6-orange)](https://protege.stanford.edu/)
[![License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--4339--8193-brightgreen)](https://orcid.org/0009-0007-4339-8193)

---

## Overview

The **Football Scouting Ontology (FSO)** is a comprehensive OWL 2 DL ontology designed to formalise the football scouting domain and enable intelligent decision support for talent identification and recruitment. FSO addresses a critical gap in sports knowledge engineering by providing a semantically rich, machine-readable representation that bridges statistical data, subjective scouting assessments, and contextual football information.

FSO integrates diverse knowledge types including:
- Player biographical and performance attributes
- Team structures and competition hierarchies
- Transfer histories and contractual details
- Injury records and recovery timelines
- Subjective scouting assessments and recommendation levels
- African football representation (Nigerian Super Eagles, AFCON 2025)

The ontology has been validated under both **HermiT 1.4.3** reasoner.

---

## Key Statistics

| Metric | Value |
|---|---|
| Total Classes | 175 |
| Object Properties | 44 |
| Data Properties | 63 |
| Total Properties | 107 |
| Named Individuals | 623 |
| Total Axiom Count | 5,424 |
| Logical Axioms | 3,625 |
| DL Expressivity | ALCHOIQ(D) |
| Annotation Properties | 13 |
| Reasoner Consistency (HermiT 1.4.3) | Verified — satisfiable |
| Reasoner Consistency (Pellet) | Verified — satisfiable |
| OOPS! Critical Pitfalls (P10–P13) | 0 |

---

## Repository Structure

```
football-scouting-ontology/
│
├── Knowledge_Driven_FSO.owl          # Main OWL 2 DL ontology file
│
├── scripts/
│   ├── populate_fso.py               # Python population script (owlready2)
│   ├── diagnose_classes.py           # Diagnostic script for class verification
│   └── verify_individuals.py         # Individual count verification script
│
├── queries/
│   ├── FSO_DL_Queries.md
│   └── FSO_SPARQL_Queries.md
│
├── docs/
│   └── FSO_IEEE_May_2026.pdf         # Research paper (submitted to IEEE Access)
│
└── README.md
```

---

## Requirements

### To open and explore the ontology
- [Protégé 5.6](https://protege.stanford.edu/products.php) — recommended
- Java 8 or later (required by Protégé)
- HermiT 1.4.3 reasoner (bundled with Protégé 5.6)
- Pellet reasoner (available as a Protégé plugin)

### To run the Python scripts
```
Python 3.8+
owlready2
```

Install dependencies:
```bash
pip install owlready2
```


## Instance Data Coverage

FSO has been populated with **623 verified named individuals** across 20 entity types reflecting the 2025/26 football season.

| Entity Type | Count | Notable Examples |
|---|---|---|
| Players (Outfield + Goalkeeper) | 93 | Saka, Rice, Odegaard, Osimhen, Lookman, Gyokeres, Eze |
| Club Teams | 82 | Arsenal, Galatasaray, Atletico Madrid, Enyimba FC |
| National Teams | 19 | Nigeria Super Eagles, England, Brazil, Germany |
| Countries | 41 | Nigeria, England, Spain, Germany, Ghana |
| Cities | 31 | London, Lagos, Madrid, Munich, Rome |
| Stadiums | 29 | Emirates Stadium, Allianz Arena, Bernabeu |
| Continents | 6 | Europe, Africa, South America, North America |
| Leagues | 26 | Premier League, Serie A, La Liga, Bundesliga |
| Cup / Continental Competitions | 14 | AFCON 2025, UEFA Champions League 2025/26 |
| Seasons | 6 | 2022/23, 2023/24, 2024/25, 2025/26 |
| Governing Bodies | 6 | FIFA, UEFA, CAF, NFF |
| Matches | 18 | Arsenal vs Spurs (PL), Nigeria vs Algeria (AFCON QF) |
| Match Performances | 19 | Per-player stats: goals, assists, xG, xA |
| Transfers | 27 | Rice to Arsenal EUR 105M; Osimhen to Galatasaray EUR 75M |
| Contracts | 35 | With wages, release clauses, expiry dates and status |
| Injuries | 20 | ACL and muscle injuries with recovery timelines |
| Scouting Reports | 12 | Live, video, and data-driven assessments |
| Attribute Assessments | 25 | Technical, physical, psychological, tactical |
| Personnel | 36 | Francis Cagigao, Steve Rowley, Mikel Arteta |
| Ancillary (positions, attr. types, styles) | 78 | Position definitions, playing style instances |
| **Total** | **623** | |

### Arsenal FC Case Study
21 confirmed first-team players for the 2025/26 season including Bukayo Saka, Declan Rice, Martin Odegaard, William Saliba, Viktor Gyokeres, Eberechi Eze, Jurrien Timber, Riccardo Calafiori, Ben White, David Raya, Kai Havertz, Gabriel Martinelli, Gabriel Magalhães, Martin Zubimendi, Christian Nørgaard, Cristhian Mosquera, Noni Madueke, Kepa Arrizabalaga, Myles Lewis-Skelly, Gabriel Jesus, and Leandro Trossard.

### Nigerian Super Eagles Case Study
38 Nigerian-nationality players spanning the senior Super Eagles squad, European-based players, and domestic Nigerian league representatives — including Victor Osimhen (Galatasaray), Ademola Lookman (Atletico Madrid), Victor Boniface (Bayer Leverkusen), Raphael Onyedika (Club Brugge), and Fisayo Dele-Bashiru (Lazio).

---

## Competency Questions

FSO was designed around four representative competency questions (CQs):

| CQ | Question | Answered By |
|---|---|---|
| CQ1 | Which Arsenal FC players have market values exceeding EUR 50M and hold international caps for England? | SPARQL-3 |
| CQ2 | Which Nigerian Super Eagles players in European leagues have scouting recommendations of "Sign immediately"? | SPARQL-4 |
| CQ3 | Which players transferred for fees above EUR 100M in 2023 and have subsequent injury histories? | DL-5 + SPARQL |
| CQ4 | What are total AFCON 2025 goals scored by Nigerian NT players aggregated by club league? | SPARQL-2 |

All four CQs were successfully answered in evaluation.

---

## Methodology

FSO development followed the **METHONTOLOGY** framework and canonical ontology development guidelines. The iterative process comprised:

1. Domain analysis through literature review and stakeholder consultation
2. Competency question definition
3. Conceptual modelling
4. OWL 2 DL formalisation in Protégé 5.6
5. Population with real-world verified instance data via Python owlready2
6. Validation through reasoning (HermiT, Pellet) and query evaluation (DL + SPARQL)

---

## Data Sources

All instance data were verified against primary sources prior to inclusion:

| Source | Data Covered |
|---|---|
| [Transfermarkt](https://www.transfermarkt.com/) | Market values, transfer fees, contract data |
| [StatsBomb Open Data](https://github.com/statsbomb/open-data) | Performance statistics (xG, xA, pass completion) |
| [Arsenal FC Official Website](https://www.arsenal.com/first-team/players) | Squad compositions, 2025/26 season |
| [Nigeria Football Federation (NFF)](https://www.thenff.com/) | Super Eagles squad data |
| Galatasaray / Atletico Madrid / Club Brugge / Lazio official sites | Player club verification |
| Wikipedia season articles | Historical transfer and performance data |
| AllNigeriaSoccer.com | Nigerian player movements |
| CAF Online | AFCON 2025 match data and results |

Access to Transfermarkt and StatsBomb raw data is subject to their respective terms and conditions.

---


---

## Citation

If you use FSO in your research, please cite:

```bibtex
@article{oke2026fso,
  author    = {Oke, Stephen Eyitayo},
  title     = {A Knowledge-Driven Football Scouting Ontology for Scout Decision Support},
  journal   = {IEEE Access},
  year      = {2026},
  note      = {Submitted},
  url       = {https://github.com/Stephenoke14/football-scouting-ontology},
  orcid     = {0009-0007-4339-8193}
}
```

---

## Acknowledgements

The author acknowledges the use of Claude (Anthropic, claude.ai), an AI-based large language model assistant, in supporting aspects of this research including Python script development for ontology population and manuscript revision. All ontological design decisions, research questions, and intellectual contributions are those of the author. The AI tool was used as a verification and editing aid under the author's direction and supervision throughout.

---

## Author

**Stephen Eyitayo Oke**
M.Sc. Computer Science and Technology
Faculty of Computing, Ulster University, Birmingham, UK. B3 3PL

- Email: stephenoke.uk@gmail.com
- ORCID: [0009-0007-4339-8193](https://orcid.org/0009-0007-4339-8193)
- GitHub: [Stephenoke14](https://github.com/Stephenoke14)

---