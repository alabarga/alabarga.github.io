# Builds extra-es.html / extra-eu.html from extra-en.html. Publication titles stay in English (original language).
import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
en = (root / "extra-en.html").read_text()

T = [  # (en, es, eu)
("Información adicional · EN", "Información adicional · ES", "Información adicional · EU"),
(">Selected publications<", ">Publicaciones seleccionadas<", ">Argitalpen hautatuak<"),
(">Full list on <", ">Lista completa en <", ">Zerrenda osoa: <"),
("</a> and <a", "</a> y <a", "</a> eta <a"),
(">AI, LLM agents &amp; graph learning<", ">IA, agentes LLM y aprendizaje en grafos<", ">AA, LLM agenteak eta grafoen ikaskuntza<"),
(">Semantic web &amp; health data interoperability<", ">Web semántica e interoperabilidad de datos de salud<", ">Web semantikoa eta osasun-datuen elkarreragingarritasuna<"),
(">Multi-omics &amp; precision medicine<", ">Multi-ómica y medicina de precisión<", ">Multi-omika eta zehaztasun-medikuntza<"),
("(incl. Labarga A)", "(incl. Labarga A)", "(Labarga A barne)"),
("<strong>volume co-editor</strong>", "<strong>coeditor del volumen</strong>", "<strong>liburukiaren editorekidea</strong>"),
(">proceedings ↗<", ">actas ↗<", ">aktak ↗<"),
("> Tutorial, <em>", "> Tutorial, <em>", "> Tutoriala, <em>"),
(">materials ↗<", ">materiales ↗<", ">materialak ↗<"),
(">PhD thesis · UPNA 2024 · International Doctorate<", ">Tesis doctoral · UPNA 2024 · Mención Internacional<", ">Doktore-tesia · NUP 2024 · Nazioarteko Aipamena<"),
("Supervisor: Dr. Miguel Ángel Barajas Vélez. Research stay at the University of Cambridge (2022, Computational Biology Lab). The central contribution is <strong>BioMGNN</strong>, a multi-layer graph neural network over biomedical knowledge graphs for biomarker discovery, applied to stroke etiology and early Alzheimer's diagnosis. The thesis also contributes non-negative matrix factorization tooling for PyTorch.",
 "Director: Dr. Miguel Ángel Barajas Vélez. Estancia de investigación en la University of Cambridge (2022, Computational Biology Lab). La aportación central es <strong>BioMGNN</strong>, una red neuronal de grafos multicapa sobre grafos de conocimiento biomédico para el descubrimiento de biomarcadores, aplicada a la etiología del ictus y al diagnóstico precoz del Alzheimer. La tesis también aporta herramientas de factorización matricial no negativa para PyTorch.",
 "Zuzendaria: Miguel Ángel Barajas Vélez doktorea. Ikerketa-egonaldia University of Cambridge-n (2022, Computational Biology Lab). Ekarpen nagusia <strong>BioMGNN</strong> da: ezagutza-grafo biomedikoen gaineko geruza anitzeko grafo-sare neuronala, biomarkatzaileak aurkitzeko, iktusaren etiologian eta Alzheimerraren diagnostiko goiztiarrean aplikatua. Tesiak PyTorcherako matrize-faktorizazio ez-negatiboko tresnak ere eskaintzen ditu."),
(">Research projects<", ">Proyectos de investigación<", ">Ikerketa-proiektuak<"),
("Spanish Precision Medicine Infrastructure (ISCIII): OMOP-CDM and GA4GH Beacon v2", "Infraestructura de Medicina de Precisión (ISCIII): OMOP-CDM y GA4GH Beacon v2", "Zehaztasun-Medikuntzako Azpiegitura (ISCIII): OMOP-CDM eta GA4GH Beacon v2"),
("Population-based biomedical data in Catalonia, standardised to OMOP-CDM and analysed in a federated way", "Datos biomédicos poblacionales de Cataluña estandarizados a OMOP-CDM y con análisis federado", "Kataluniako populazio-datu biomedikoak, OMOP-CDMra estandarizatuak eta modu federatuan aztertuak"),
("Spanish ELIXIR node: synthetic data, Beacon, Galaxy → cBioPortal", "Nodo español de ELIXIR: datos sintéticos, Beacon, Galaxy → cBioPortal", "ELIXIRren Espainiako nodoa: datu sintetikoak, Beacon, Galaxy → cBioPortal"),
("Industrial Doctorate, Government of Navarre 2026: KG-guided diffusion models", "Doctorado Industrial, Gobierno de Navarra 2026: modelos de difusión guiados por grafos de conocimiento", "Doktorego Industriala, Nafarroako Gobernua 2026: ezagutza-grafoek gidatutako difusio-ereduak"),
("Rare-disease genomics and pharmacogenomics in Navarre, with 1,000+ whole genomes", "Genómica de enfermedades raras y farmacogenómica en Navarra, con más de 1.000 genomas completos", "Gaixotasun arraroen genomika eta farmakogenomika Nafarroan, 1.000 genoma oso baino gehiagorekin"),
("Multi-omics classification of stroke etiology", "Clasificación multi-ómica de la etiología del ictus", "Iktusaren etiologiaren sailkapen multi-omikoa"),
("Interreg Sudoe and POCTEFA networks for oncology and biomedical research", "Redes Interreg Sudoe y POCTEFA de oncología e investigación biomédica", "Interreg Sudoe eta POCTEFA sareak, onkologian eta ikerketa biomedikoan"),
("European Framework Programme projects in omics and systems biology", "Proyectos del Programa Marco europeo en ómicas y biología de sistemas", "Europako Esparru Programako proiektuak omiketan eta sistemen biologian"),
(">Service &amp; talks<", ">Servicio a la comunidad y charlas<", ">Komunitateari zerbitzua eta hitzaldiak<"),
("▸ Co-editor of the SWAT4HCLS 2025 proceedings and member of its programme committee", "▸ Coeditor de las actas de SWAT4HCLS 2025 y miembro de su comité de programa", "▸ SWAT4HCLS 2025 aktetako editorekidea eta programa-batzordeko kidea"),
("▸ Tutorials: LinkML for OMOP (SWAT4HCLS), PyData London 2023", "▸ Tutoriales: LinkML para OMOP (SWAT4HCLS), PyData London 2023", "▸ Tutorialak: LinkML OMOPerako (SWAT4HCLS), PyData London 2023"),
("▸ Talks at PyConES, PyDay BCN 2022/23 and the OHDSI community", "▸ Charlas en PyConES, PyDay BCN 2022/23 y la comunidad OHDSI", "▸ Hitzaldiak PyConESen, PyDay BCN 2022/23n eta OHDSI komunitatean"),
("▸ Scientific coordinator of genomics conferences and workshops", "▸ Coordinador científico de congresos y talleres de genómica", "▸ Genomikako kongresu eta tailerren koordinatzaile zientifikoa"),
("▸ DBCLS BioHackathons (2010, 2011, 2013) and BioHackathon Japan 2023", "▸ BioHackathons del DBCLS (2010, 2011, 2013) y BioHackathon Japan 2023", "▸ DBCLS BioHackathonak (2010, 2011, 2013) eta BioHackathon Japan 2023"),
(">Teaching<", ">Docencia<", ">Irakaskuntza<"),
("▸ Associate Professor, Dept. of Statistics, Computer Science &amp; Mathematics, UPNA", "▸ Profesor asociado, Dpto. de Estadística, Informática y Matemáticas, UPNA", "▸ Irakasle elkartua, Estatistika, Informatika eta Matematika Saila, NUP"),
("▸ MSc in Data Science, Universitat Oberta de Catalunya (since 2021)", "▸ Máster en Ciencia de Datos, Universitat Oberta de Catalunya (desde 2021)", "▸ Datu Zientziako Masterra, Universitat Oberta de Catalunya (2021etik)"),
("▸ Lead Teacher, Data Analytics Bootcamp, Ironhack (since 2019)", "▸ Profesor principal, Data Analytics Bootcamp, Ironhack (desde 2019)", "▸ Irakasle nagusia, Data Analytics Bootcamp, Ironhack (2019tik)"),
(">Open-source software<", ">Software libre<", ">Software librea<"),
(": LLM-assisted declarative OMOP mapping", ": mapeo declarativo a OMOP asistido por LLM", ": LLMek lagundutako OMOP mapaketa deklaratiboa"),
(": multi-omics GNN", ": GNN multi-ómica", ": GNN multi-omikoa"),
(": natural-language to SQL for clinicians", ": de lenguaje natural a SQL para clínicos", ": hizkuntza naturaletik SQLra, klinikarientzat"),
(": an LLM interface to knowledge graphs", ": interfaz LLM para grafos de conocimiento", ": ezagutza-grafoetarako LLM interfazea"),
(": maps clinical free text to SNOMED CT", ": mapea texto clínico libre a SNOMED CT", ": testu kliniko librea SNOMED CTra mapatzen du"),
]

for i, lang in ((1, "es"), (2, "eu")):
    out = en
    for row in T:
        assert row[0] in out, f"missing: {row[0][:60]}"
        out = out.replace(row[0], row[i])
    (root / f"extra-{lang}.html").write_text(out)
    print(lang, "ok")
