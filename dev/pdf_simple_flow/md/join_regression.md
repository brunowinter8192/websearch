# Page join regression

Old code: `/tmp/psf/old`. New code: `/Users/brunowinter2000/Documents/ai/Meta/ClaudeCode/cli/websearch/.claude/worktrees/pdf-simple2`. Batches: `batches/`.
Each join: head page -> tail page (kind), the end of the head paragraph and the start of the tail paragraph.
Judgements come from the page images and are kept in `join_regression_judgements.json`.

| Batch | Joins old | Joins new | Removed | Added |
|---|---|---|---|---|
| ICD2_Literatur_AlvesLimaGasparIndustry50HumanCentredApproach_2023 | 25 | 5 | 20 | 0 |
| ICD2_Literatur_BrequeDeNulPetridisIndustry50HumanCentricResilient_2021 | 19 | 14 | 5 | 0 |
| ICD2_Literatur_EuropeanCommissionCop50FinalReport_2024 | 33 | 9 | 24 | 0 |
| ICD2_Literatur_EuropeanCommissionIndustry50IndicatorsFactsheets_2024 | 0 | 0 | 0 | 0 |
| LUEAG_Skript_HenningVorlesungAufsichtsratIVHV_2026 | 0 | 0 | 0 | 0 |
| rspo42_a | 0 | 0 | 0 | 0 |
| rspo42_b | 15 | 0 | 15 | 0 |
| rspo42_c | 4 | 0 | 4 | 0 |

## ICD2_Literatur_AlvesLimaGasparIndustry50HumanCentredApproach_2023

### Removed by the new code: 20

- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...tainability, and human-centricity perspectives. _Int. J. Prod. Res._ **2022** . [CrossRef]`
  - tail: `9. Liberati, A.; Altman, D.G.; Tetzlaff, J.; Mulrow, C.; Gøtzsche, P.C.; Ioannidis, J.P.A....`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...s: Explanation and Elaboration. _PLoS Med._ **2009** , _6_ , e1000100. [CrossRef] [PubMed]`
  - tail: `10. Snyder, H. Literature review as a research methodology: An overview and guidelines. _J...`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...odology: An overview and guidelines. _J. Bus. Res._ **2019** , _104_ , 333–339. [CrossRef]`
  - tail: `11. Van Eck, N.J.; Waltman, L. Software survey: VOSviewer, a computer program for bibliome...`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `... for bibliometric mapping. _Scientometrics_ **2010** , _84_ , 523–538. [CrossRef] [PubMed]`
  - tail: `12. Borchardt, M.; Pereira, G.M.; Milan, G.S.; Scavarda, A.R.; Nogueira, E.O.; Poltosi, L....`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...and Operations Management Literature. _Organizacija_ **2022** , _55_ , 305–321. [CrossRef]`
  - tail: `13. Di Nardo, M.; Yu, H. Special Issue “Industry 5.0: The Prelude to the Sixth Industrial ...`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `... to the Sixth Industrial Revolution”. _Appl. Syst. Innov._ **2021** , _4_ , 45. [CrossRef]`
  - tail: `14. Madsen, D.; Berg, T. An Exploratory Bibliometric Analysis of the Birth and Emergence o...`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `... Birth and Emergence of Industry 5.0. _Appl. Syst. Innov._ **2021** , _4_ , 87. [CrossRef]`
  - tail: `15. Maddikunta, P.K.R.; Pham, Q.-V.; Prabadevi, B.; Deepa, N.; Dev, K.; Gadekallu, T.R.; R...`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...es and potential applications. _J. Ind. Inf. Integr._ **2021** , _26_ , 100257. [CrossRef]`
  - tail: `16. Madhavan, M.; Wangtueai, S.; Sharafuddin, M.A.; Chaichana, T. The Precipitative Effect...`
- `12->13(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...nd Industry 5.0. _J. Open Innov. Technol. Mark. Complex._ **2022** , _8_ , 152. [CrossRef]`
  - tail: `17. Martins, Y.S.; Domingues, J.P.T.; Poltronieri, C.F.; Leite, L.R. The emergence of Indu...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...th, Safety and Digital Skills at the Workplace. _Metals_ **2021** , _11_ , 647. [CrossRef]`
  - tail: `36. Nourmohammadi, A.; Fathi, M.; Ng, A.H. Balancing and scheduling assembly lines with hu...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...uman-robot collaboration tasks. _Comput. Oper. Res._ **2021** , _140_ , 105674. [CrossRef]`
  - tail: `37. Montini, E.; Cutrona, V.; Bonomi, N.; Landolfi, G.; Bettoni, A.; Rocco, P.; Carpanzano...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `... Human-Aware Factory Digital Twins. _Procedia CIRP_ **2022** , _107_ , 661–667. [CrossRef]`
  - tail: `38. Eriksson, K.; Alsaleh, A.; Behzad Far, S.; Stjern, D. Applying Digital Twin Technology...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...utomation Line Case Study. _Adv. Transdiscipl. Eng._ **2022** , _21_ , 461–472. [CrossRef]`
  - tail: `39. Kaarlela, T.; Arnarson, H.; Pitkäaho, T.; Shu, B.; Solvang, B.; Pieskä, S. Common Educ...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...latform for Robotics Utilizing Digital Twins. _Machines_ **2022** , _10_ , 577. [CrossRef]`
  - tail: `40. Pozo, E.; Patel, N.; Schrödel, F. Collaborative Robotic Environment for Educational Tr...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `... 5.0 Using an Open Lab Approach. _IFAC-PapersOnLine_ **2022** , _55_ , 314–319. [CrossRef]`
  - tail: `41. Li, C.; Zheng, P.; Yin, Y.; Pang, Y.M.; Huo, S. An AR-assisted Deep Reinforcement Lear...`
- `13->14(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...safe human-robot interaction. _Robot. Comput. Manuf._ **2023** , _80_ , 102471. [CrossRef]`
  - tail: `42. Ciobanu, A.C.; Meșniță, G. AI Ethics for Industry 5.0—From Principles to Practice. In ...`
- `14->15(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...n a small dataset. _Int. J. Adv. Manuf. Technol._ **2022** , _120_ , 5225–5242. [CrossRef]`
  - tail: `63. Xia, C.; Pan, Z.; Li, Y.; Chen, J.; Li, H. Vision-based melt pool monitoring for wire-...`
- `14->15(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `...eep learning method. _Int. J. Adv. Manuf. Technol._ **2022** , _120_ , 551–562. [CrossRef]`
  - tail: `64. Romero, D.; Stahre, J. Towards the Resilient Operator 5.0: The Future of Work in Smart...`
- `14->15(body)` — removed, was wrong: page images 12 to 15 show separate numbered references
  - head: `... Resilient Manufacturing Systems. _Procedia CIRP_ **2021** , _104_ , 1089–1094. [CrossRef]`
  - tail: `65. Battini, D.; Berti, N.; Finco, S.; Zennaro, I.; Das, A. Towards industry 5.0: A multi-...`
- `14->15(body)` — removed, was wrong: page image 15 shows the Disclaimer as its own block after the reference list
  - head: `...el for an inclusive workforce. _Int. J. Prod. Econ._ **2022** , _250_ , 108619. [CrossRef]`
  - tail: `**Disclaimer/Publisher’s Note:** The statements, opinions and data contained in all public...`

### Added by the new code: 0


### Unchanged: 5

- `1->2(body)`
  - head: `...ls, i.e., in addition to job creation and resilient development, industrial sustainability`
  - tail: `needs to be ensured by respecting the limits of our planet and the well-being of industria...`
- `2->3(body)`
  - head: `...ber 2022, and three electronic databases were used for the bibliographic research, namely,`
  - tail: `Science Direct, Scopus, and Web of Science. For the database search, pre-determined keywor...`
- `4->5(body)`
  - head: `...allows bibliometric maps to be examined in detail through various functionalities, such as`
  - tail: `zooming, scrolling, and searching [11]. In the case of this review article, a VOSviewer Ma...`
- `5->6(body)`
  - head: `...are interconnected and linked to another, such as human-centric manufacturing, human-robot`
  - tail: `collaboration, ethics, human-cyber-physical systems, society 5.0, human factors, resilient...`
- `8->9(body)`
  - head: `...nd control processes [48]; and in product and process design [49]. The application of lean`
  - tail: `management tools to put humans at the centre of production processes has also been studied...`

## ICD2_Literatur_BrequeDeNulPetridisIndustry50HumanCentricResilient_2021

### Removed by the new code: 5

- `1->2(body)` — removed, was wrong: page 1 is the cover, page 2 image shows the colophon lines (Industry 5.0, European Commission ..., Contact, Email) as separate lines
  - head: `...R&I PAPER SERIES POLICY BRIEF`
  - tail: `**Industry 5.0**...`
- `1->2(body)` — removed, was wrong: page 1 is the cover, page 2 image shows the colophon lines (Industry 5.0, European Commission ..., Contact, Email) as separate lines
  - head: `...R&I PAPER SERIES POLICY BRIEF **Industry 5.0**`
  - tail: `European Commission Directorate-General for Research and Innovation Directorate F — Prospe...`
- `1->2(body)` — removed, was wrong: page 1 is the cover, page 2 image shows the colophon lines (Industry 5.0, European Commission ..., Contact, Email) as separate lines
  - head: `...ate-General for Research and Innovation Directorate F — Prosperity Unit F.5 — Industry 5.0`
  - tail: `Contact  Jose Cotta, Head of Unit F.5...`
- `1->2(body)` — removed, was wrong: page 1 is the cover, page 2 image shows the colophon lines (Industry 5.0, European Commission ..., Contact, Email) as separate lines
  - head: `...n Directorate F — Prosperity Unit F.5 — Industry 5.0 Contact  Jose Cotta, Head of Unit F.5`
  - tail: `Maija Breque, Lars De Nul, Athanasios Petridis...`
- `1->2(body)` — removed, was wrong: page 1 is the cover, page 2 image shows the colophon lines (Industry 5.0, European Commission ..., Contact, Email) as separate lines
  - head: `...y 5.0 Contact  Jose Cotta, Head of Unit F.5 Maija Breque, Lars De Nul, Athanasios Petridis`
  - tail: `Email <u>jose.cotta@ec.europa.eu maija.breque@ec.europa.eu, lars.de-nul@ec.europe.eu, atha...`

### Added by the new code: 0


### Unchanged: 14

- `5->6(body)`
  - head: `...by having research and innovation drive the transition to a sustainable, human-centric and`
  - tail: `resilient European industry. It moves focus from solely shareholder value to stakeholder v...`
- `7->8(body)`
  - head: `...iety. As European industry has vastly improved the lamentable situation of factory workers`
  - tail: `depicted in Chaplin's "Modern Times" over the course of the last century, it should steer ...`
- `8->9(body)`
  - head: `...ises aspects that will be deciding factors in placing industry in future European society;`
  - tail: `these factors are not just economic or technological in nature, but also have important en...`
- `12->13(body)`
  - head: `...s the current policy setting at European level, which aims to better frame and steer these`
  - tail: `ongoing evolutions, in an effort to maximise their benefits for European society, while mi...`
- `13->14(body)`
  - head: `...ine, and indicated how the EU can prepare for them, is of great value to anyone looking to`
  - tail: `identify relevant technologies for the future. The high-level seminar "Research and Innova...`
- `17->18(body)`
  - head: `...rator (operator + wearable tracker), the Smarter Operator (operator + intelligent personal`
  - tail: `assistant), the Collaborative Operator (operator + collaborative robot), the Social Operat...`
- `18->19(body)`
  - head: `...uous tasks of workers could be automated relatively easily, radically reducing the rate of`
  - tail: `workplace accidents, including those with a fatal outcome. The current number of workplace...`
- `24->25(body)`
  - head: `...r of new ultra-efficient ones. However, those wins could be limited in the near future and`
  - tail: `many cited forecasts suggest that the electricity demand from data centres will increase i...`
- `25->26(body)`
  - head: `...ioning of industry in the future. Innovative techniques, including more modular production`
  - tail: `lines, remotely operated factories, use of new materials, and real-time risk monitoring an...`
- `27->28(body)`
  - head: `...n Artificial Intelligence sets out the principles for eventual AI regulation that provides`
  - tail: `safeguards for the users of certain categories of AI technologies. While both of these pol...`
- `28->29(body)`
  - head: `...deliver on the 2030 Agenda for the 17 Sustainable Development Goals (SDGs), adopted by the`
  - tail: `UN General Assembly in 2015, as outlined in the reflection paper: ‘Towards a Sustainable E...`
- `32->33(body)`
  - head: `... distributed manufacturing, operation of zero defect processes & products, zero break down`
  - tail: `sustainable operations, agile customer-driven manufacturing value network management and h...`
- `33->34(body)`
  - head: `...onal food additives perfectly aligned with the food enterprises core business. DRALOD uses`
  - tail: `renewables only, to allow valorisation of plant-origin waste into highly valuable function...`
- `43->44(body)`
  - head: `...nomic, societal and ecologic effects, and its potential for sustainability as a systematic`
  - tail: `prevention of pollution and waste, focused on industrial upcycling[^xlv]. Environmental aw...`

## ICD2_Literatur_EuropeanCommissionCop50FinalReport_2024

### Removed by the new code: 24

- `12->13(body)` — removed, was wrong: page image shows the underlined 'More information' link closing a good-practice box; the next page starts a new paragraph
  - head: `... information: OPEN!NEXT – Transforming Collaborative Product Creation <u>(opennext.eu)</u>`
  - tail: `Continuing to support the growth of start-ups and companies that are by design tackling sy...`
- `14->15(body)` — removed, was wrong: page 15 image shows 'among others. (18)' closing the paragraph and 'Aside from ...' starting a new one
  - head: `...style of participation, social learning, teamwork and peer coaching, among others. ([^18])`
  - tail: `Aside from needed deep changes in the educational curricula and approaches will need to be...`
- `25->26(body)` — removed, was wrong: page image shows the underlined 'More information' link closing a good-practice box; the next page starts a new paragraph
  - head: `...u>ICCS.gr – Ερευνητικό Πανεπιστημιακό Ινστιτούτο Συστημάτων Επικοινωνιών & Υπολογιστών</u>`
  - tail: `**Resilience** is the ability not only to withstand and cope with challenges but also to u...`
- `33->34(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...8. Ability to handle increasing complexity of multiple requirements and simultaneous tasks`
  - tail: `9. Effective communication skills with humans, IT, and AI systems through different platfo...`
- `33->34(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...cation skills with humans, IT, and AI systems through different platforms and technologies`
  - tail: `10. Open-mindedness towards constant change, and transformation skills that constantly que...`
- `33->34(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...that constantly question the status quo and initiate knowledge transfer from other domains`
  - tail: `C) Common vision/purpose that motivates employees (purpose-driven company/organisation)...`
- `33->34(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...ns C) Common vision/purpose that motivates employees (purpose-driven company/organisation)`
  - tail: `D) Diversified and inclusive workforce...`
- `33->34(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...tes employees (purpose-driven company/organisation) D) Diversified and inclusive workforce`
  - tail: `1. Diversified workforce in terms of gender, age, nationality, ethnicity, impairments, soc...`
- `34->35(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...10. Experimentations and new ways of working`
  - tail: `11. System thinking (understand how different parts of the organisation interact and affec...`
- `34->35(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...inking (understand how different parts of the organisation interact and affect each other)`
  - tail: `- B. Workforce well-being...`
- `34->35(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...ifferent parts of the organisation interact and affect each other) B. Workforce well-being`
  - tail: `1. Variety of health and well-being programs for employees (health screenings, stress mana...`
- `35->36(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...D) Impactful customer and community relations`
  - tail: `1. Listening to customers’ experiences in an open way as part of the constant learning and...`
- `35->36(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...omers’ experiences in an open way as part of the constant learning and improvement process`
  - tail: `2. Engaging with customers via different channels (social media etc.) to intensify mutual ...`
- `35->36(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...erent channels (social media etc.) to intensify mutual relationships and foster engagement`
  - tail: `3. Supporting local neighbourhood/communities by participating in local events, sponsoring...`
- `36->37(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...- A. Environmental strategy`
  - tail: `1. Climate change mitigation actions in place to ensure that a company/organisation’s busi...`
- `36->37(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `... company/organisation’s business model is aligned with transition to a sustainable economy`
  - tail: `2. Environmental (EMS) and energy (EnMS) management system and compliance with respective ...`
- `36->37(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...) management system and compliance with respective ISO 14001 ([^27]) and ISO 50001 ([^28])`
  - tail: `3. Regulatory compliance with local, national and European climate/environmental regulatio...`
- `40->41(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...- B. Measures/policies to ensure financial and corporate resilience`
  - tail: `1. Financial indicators such as liquidity/solvency/profitability ratios and cash-flow patt...`
- `40->41(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...ects of a company/organisation financial health and to ensure absorption of market shocks;`
  - tail: `2. Re-investing in low-risk and/or sustainable financial products (such as green bonds);...`
- `40->41(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...; 2. Re-investing in low-risk and/or sustainable financial products (such as green bonds);`
  - tail: `3. Necessary financial reserves on preventive measures against anti-competitive behaviour ...`
- `41->42(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...- F. Investment in R&I and intellectual assets`
  - tail: `1. Resources for R&I and experimentation;...`
- `41->42(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...- F. Investment in R&I and intellectual assets 1. Resources for R&I and experimentation;`
  - tail: `2. Monitoring of trends on new technologies on the market;...`
- `41->42(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...es for R&I and experimentation; 2. Monitoring of trends on new technologies on the market;`
  - tail: `3. Development of new intellectual assets (copyrights, trademarks etc.);...`
- `41->42(body)` — removed, was wrong: page images 33 to 42 show separate numbered and lettered indicator items
  - head: `...es on the market; 3. Development of new intellectual assets (copyrights, trademarks etc.);`
  - tail: `4. Strategic partnerships with universities, start-ups, industries and other stakeholders ...`

### Added by the new code: 0


### Unchanged: 9

- `5->6(body)`
  - head: `...at the transformation of business models for industry, and the development of Industry 5.0`
  - tail: `metrics and indicators. The recommendations provided the backdrop for the high-level round...`
- `8->9(body)`
  - head: `...building the skills, organisational capabilities, information flows and operational models`
  - tail: `that go hand-in-hand with the technological transformation of industry, to achieve Industr...`
- `9->10(body)`
  - head: `...scarce resources (energy, materials) and international competition, climate adaptation and`
  - tail: `nature preservation, geopolitical pressures, ageing societies and changing societal values...`
- `13->14(body)`
  - head: `...s for a competitive industry. Moreover, as company structures are changing towards flatter`
  - tail: `organisations, growth opportunities for younger workers should be re-thought, orienting to...`
- `14->15(body)`
  - head: `...re, company-level learning ecosystems are increasingly centred on learners and enhanced by`
  - tail: `technology. They include tailoring learning to every learner’s different style of particip...`
- `19->20(body)` — kept, right: page images 19 and 20 show the bullet sentence '... elements. The' running on as 'Agenda would focus ...' (list item whose last sentence started inside the item)
  - head: `...ntric Research & Innovation[^20], and focus especially on the transformative elements. The`
  - tail: `Agenda would focus on the portfolio of actionsthat the European Commission could further t...`
- `23->24(body)`
  - head: `...ems, and work environments aimed at enhancing employee engagement, safety, well-being, and`
  - tail: `productivity, while strengthening the human role through technology integration. The objec...`
- `44->45(body)`
  - head: `...ological and psychological experts mutually develop human-centred participatory design and`
  - tail: `engineering methods and technologies for the flexible work scenarios to respond to the cha...`
- `45->46(body)`
  - head: `...Industries democratises scalable, lifelong learning opportunities for the factory floor by`
  - tail: `offering AI-generated microlearnings in the flow of work: Documents like operating procedu...`

## ICD2_Literatur_EuropeanCommissionIndustry50IndicatorsFactsheets_2024

### Removed by the new code: 0


### Added by the new code: 0


### Unchanged: 0


## LUEAG_Skript_HenningVorlesungAufsichtsratIVHV_2026

### Removed by the new code: 0


### Added by the new code: 0


### Unchanged: 0


## rspo42_a

### Removed by the new code: 0


### Added by the new code: 0


### Unchanged: 0


## rspo42_b

### Removed by the new code: 15

- `1->2(body)` — removed, was wrong: original page 13 ends the list with item E), page 14 image starts a new paragraph 'The 2024 RSPO P&C applies ...'
  - head: `... palm products of such operations, including palm kernels, by-products, and waste products`
  - tail: `The 2024 RSPO P&C applies to RSPO members involved in activities covered by the above scop...`
- `7->8(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...dards Standing Committee; approved by the Committee as a procedural update in June 2025. |`
  - tail: `| Section | Change | Summary of Change | Rationale of Change | / |---|---|---|---| / | Ann...`
- `7->9(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...lusion following adoption of Version 4-0<br>_Note: Annex 5 is classified as Informative_ |`
  - tail: `**Rationale of Change**...`
- `7->9(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...n of Version 4-0<br>_Note: Annex 5 is classified as Informative_ | **Rationale of Change**`
  - tail: `For clarity. The title of the document in Version 4-0 reflects an obsolete intention of In...`
- `15->16(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...ss and innovation in standards, operations and certification, improving prosperity for all`
  - tail: `**Criteria**...`
- `15->16(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...tion in standards, operations and certification, improving prosperity for all **Criteria**`
  - tail: `**Indicator**...`
- `15->17(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...rds, operations and certification, improving prosperity for all **Criteria** **Indicator**`
  - tail: `**Criteria**...`
- `18->19(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `... and innovation in standards, operations and certification, improving prosperity for all |`
  - tail: `**Criteria**...`
- `23->24(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...ss and innovation in standards, operations and certification, improving prosperity for all`
  - tail: `**Criteria**...`
- `23->24(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...tion in standards, operations and certification, improving prosperity for all **Criteria**`
  - tail: `**Indicator**...`
- `31->32(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...ovisioning options are considered. There is transparency of the land allocation process. |`
  - tail: `| Criteria | Indicator | / |---|---| / | **4.4 No new plantings are established on local p...`
- `32->33(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `... evidence of the participation of affected parties, and made publicly available to them. |`
  - tail: `**Criteria**...`
- `34->35(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...ss and innovation in standards, operations and certification, improving prosperity for all`
  - tail: `**Criteria**...`
- `35->36(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...lied;<br>D) Deductions (if any); and<br>E) Total price paid by the UoC for FFB supplied. |`
  - tail: `- **5.1 The Unit of Certification shall engage and trade with interested** **<u>smallholde...`
- `53->54(body)` — removed, was wrong: tail is the bold column label or table title at the top of the next page (original pages 28 and 29 viewed)
  - head: `...ss and innovation in standards, operations and certification, improving prosperity for all`
  - tail: `**Criteria**...`

### Added by the new code: 0


### Unchanged: 0


## rspo42_c

### Removed by the new code: 4

- `4->6(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...oples, 1989 (No. 169) | Indigenous and Tribal Populations Recommendation, 1957 (No. 104) |`
  - tail: `| RSPO Pillar | Covenants, conventions, and protocols | Declarations and guidelines | / | ...`
- `8->9(body)` — removed, was wrong: original page 110 image repeats the table title 'Examples of HRDD Tools/Methodologies*' above the next table; it is no continuation
  - head: `...**Examples of HRDD Tools/Methodologies**[^*]`
  - tail: `**Examples of HRDD Tools/Methodologies**[^*]...`
- `35->53(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `... name and number of the fund or account into which the amount of the deduction was paid. |`
  - tail: `| Principle | Criterion | Indicator | Guidance | / | --- | --- | --- | --- | / | 7 | 7.7 |...`
- `35->55(body)` — removed, was wrong: head is a pipe table written by a page worker; the tail page starts its own table or block (checked in area pdf_repair_flow 2026-11-27)
  - head: `...n of RaCP in November 2015, other documents may apply as evidence, e.g., HCV assessments |`
  - tail: `**Procedural Note on Metrics Template:** In P&C 2024, the indicator requiring UoCs to subm...`

### Added by the new code: 0


### Unchanged: 0


