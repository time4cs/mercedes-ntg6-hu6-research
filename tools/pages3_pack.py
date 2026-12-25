# -*- coding: utf-8 -*-
# How-it-works / security-research / status pages, translated into all languages,
# merged into gen_i18n.py. One string per line, in the order of PAGES3_KEYS.
PAGES3_KEYS = """how_title how_desc how_kw how_eyebrow how_h1 how_lede how_plain_q how_plain_link
how_layerA_h how_layerA_d how_layerA_link how_layerB_h how_layerB_d
how_method_h how_step1_t how_step1_d how_step2_t how_step2_d how_step3_t how_step3_d how_step4_t how_step4_d
how_tools_h how_tools_d how_tool1_t how_tool1_d how_tool2_t how_tool2_d how_tool3_d how_tool4_d how_tool5_d how_tool6_t how_tool6_d
open_link how_research_h how_research_d how_exclude_label how_exclude_d resp_disclosure
r1_t r1_d r2_t r2_d r3_t r3_d r4_t r4_d r5_t r5_d r6_t r6_d r7_t r7_d
r8_t r8_d r9_t r9_d r10_t r10_d r11_t r11_d r12_t r12_d r13_t r13_d r14_t r14_d
sec_title sec_desc sec_kw sec_crumb sec_eyebrow sec_h1 sec_lede
sec_plain_h sec_plain_d1 sec_plain_d2 sec_disclosed_h
sec_kasp_h sec_kasp_d sec_kasp_link sec_keen_h sec_keen_d sec_keen_link
sec_two_h sec_cve1_d sec_cve2_d sec_cve_link sec_13_h
sec_layerA_h sec_layerA_d1 sec_layerA_d2 sec_refs_all
sec_closing_label sec_closing_d1 sec_closing_d2 sec_closing_d3
status_title status_desc status_kw status_h1 status_loading status_lastupdated_prefix
status_progress_h status_have_h status_missing_h status_unblock_h status_unblock_d
status_submit_cta status_test_cta status_details_q status_research_link
sd_headline sd_phase1 sd_phase2 sd_phase3 sd_phase4 sd_phase5 sd_phase6 sd_phase7 sd_phase8
sd_have1 sd_have2 sd_have3 sd_have4 sd_have5 sd_have6 sd_have7
sd_missing1 sd_missing2 sd_missing3 sd_missing4
st_done st_prog st_open""".split()

_Q = {}
_Q["en"] = """
How Fullscreen CarPlay & Android Auto Could Be Enabled on NTG6 — And The Tools It Needs
How native fullscreen projection on Mercedes NTG6 / HU6 could work: the two layers (access and the fullscreen change), the reversible config-only test, the offline binary diff, and the exact open-source tools required.
how to fullscreen CarPlay NTG6, Android Auto fullscreen tools, RemoteUI, binary diff, config-only test, MBUX HU6 method, open source
Method · reference level
How it could be done — and what tools it needs
Fullscreen on NTG6 / HU6 has two separate layers. Keeping them apart is what makes an open, legal, reproducible path possible.
Prefer plain language?
Read this instead
Layer A — Access
Write access to the projection config on the head unit. Rests on already-published vulnerabilities and may be closed on newer builds. Documented at reference level only — no exploit, payload or access method.
What researchers have published
Layer B — The fullscreen change
The actual change: projection config values and, on some builds, a small binary patch to the UI rendering component. This is the part worth documenting openly.
The method, step by step
Confirm your head unit
Read the API level / software build and panel size. Fullscreen depends on the build.
Config-only test (reversible)
On a unit you own, change the projection config (width 1280→1920, density, aspect) and look.
If needed, locate the binary change
Diff the original vs modified UI rendering component from the same build offline to find exactly what changed.
Report a redacted result
Publish the build id, the config values, and a redacted diff summary — never the binary, exploit or access method.
Tools required
Deliberately minimal. The open-source tools are offline and analytical — they describe a change, they do not perform access or flash anything.
A Mercedes with NTG6 / HU6 you own
The only hardware requirement.
A way to read/edit the projection config on your own unit
So the reversible config-only test can be tried. This site does not provide access methods.
Generates and checks the projection values for any panel size.
Computes projection coverage / letterboxing.
Offline diff to locate the change; emits a redacted summary.
Prior public research
Disclosed MBUX security research and CVEs, plus exploit-free projection projects.
Open
Read the research
Every note is public in the repository. Reports are labelled as reports until a second car confirms them.
What this does not include.
No exploit code, injection strings, ports, access methods, vendor or tool names, or third-party firmware. Potential new vulnerabilities go through
responsible disclosure
HU6 compatibility matrix
Reported builds and screens, and what was measured on each.
Two-phase architecture
Why access and the fullscreen change are two separate problems.
USB architecture
What is known, and still open, about the USB connection.
Public projects compared
Open BMW and projection projects, and where the comparison stops.
Research roadmap
The order of work, from baseline measurements to replication.
RemoteUI and configuration
Where the projection layout appears to be controlled.
Finding the fullscreen change
The config-only test and the offline comparison method.
Measuring projection
How to measure coverage, and the reported lack of a coding switch.
Display architecture
Phone image, reserved area and physical panel, kept apart.
Fullscreen state analysis
What a “fullscreen” status can and cannot tell us.
Persistence and recovery
What to record about restarts and restoring the factory state.
Comparing two static reviews
Where two independent offline reviews agree and differ.
Firmware image observations
What an offline header review showed.
Embedded resources
Why two large resources cannot be tied to a fullscreen patch.
Published MBUX Security Research: Kaspersky, Keen Lab and the 13 CVEs
What Kaspersky and Keen Security Lab publicly disclosed about the first-generation Mercedes-Benz MBUX head unit, and how it relates to fullscreen CarPlay and Android Auto on NTG6 / HU6. Citations only, no exploit code.
MBUX security research, Kaspersky Mercedes head unit, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Published security research
Citations only · no exploit code
What security researchers have published
Two well-known research teams studied this generation of Mercedes screens and published their findings. This page explains what they said and why it matters here.
In plain language
Kaspersky and Keen Security Lab looked for weak points in the first-generation MBUX system, the family NTG6 belongs to. They found some, told Mercedes-Benz, and then published reports. Kaspersky’s report thanks Mercedes-Benz for its prompt handling of everything it found.
Those reports explain why the car’s screen settings can be reached at all. They do not explain how to make CarPlay or Android Auto full screen. That is a separate question, and it is the one this project works on.
What was disclosed
Kaspersky, 2025
Describes the head unit’s boards, its Linux system, internal network, diagnostics, messaging between services and USB data import and export. The team tested on a real car and on its own test bench, and assigned 13 CVE IDs.
Read the report on Securelist
Keen Security Lab (Tencent)
Earlier research on the same platform. Kaspersky recommends it as the starting point for understanding the architecture of MBUX.
Read the whitepaper (PDF)
The two entries that matter here
A command-injection weakness in a monitoring service on the head unit. Contributor reports name it as the way in to the screen’s Linux system.
A widely known flaw in Polkit, a standard Linux component. Kaspersky reports that the head unit used an outdated version, which could let an ordinary account gain administrator rights. It is older than, and separate from, the 13 IDs below.
Public CVE entry
The 13 CVE IDs in Kaspersky’s report
Why this is only “Layer A”
Layer A is access: being able to reach the settings. Layer B is the fullscreen change itself: what has to be different for the picture to fill the screen. The published research covers Layer A only. Knowing it does not produce a wider picture.
Access may also be closed on newer software. Reports should always name the exact build, and nobody should assume a weakness is still present.
All references
What this project does with it.
It cites public CVE IDs and the original reports.
It does not publish exploit code or access steps, and it will not.
If you find something new, use
Live Status — Open-Source Fullscreen CarPlay & Android Auto on NTG6 / HU6
Live status of the open-source effort to enable native fullscreen Apple CarPlay and Android Auto on Mercedes NTG6 / HU6: what is done, what is missing, and the single result the project is waiting on.
NTG6 fullscreen status, HU6 CarPlay progress, Android Auto fullscreen open source status, roadmap, what is missing
Where the research is now
Loading current status…
Last updated
Progress by track
What we have
What's missing
The one thing that unblocks everything
A single facts-only measurement from a real NTG6 car — does a reversible config change widen the projection on your build? That answer turns an open question into an open solution.
Submit a measurement
How to test
Want the details?
Read the research notes
Mechanism documented. Waiting on a verified config-only result from a real car.
Map the projection configuration fields
Document the two-phase architecture (access vs change)
Publish offline analysis tools
Cite prior public security research & CVEs
Confirmed config-only fullscreen on a known build
Redacted binary diff of the fullscreen change
CarPlay projection fields confirmed
Openly licensed, reproducible method both platforms
First measured baseline: factory CarPlay window 1280×708 on a 1920×720 panel (build 081, 12.3″), one report
Reported Android Auto values (width 1280→1920, density 360→240, actualDensity 300→200, aspect 1.5→1.0)
Two-phase model: access (Layer A) vs the fullscreen change (Layer B)
Offline tools: fullscreen_config.py, viewport.py, remoteui_diff.py
Prior research cited: Kaspersky/Securelist, Keen Lab, 13 CVEs incl. CVE-2023-34404 + Polkit CVE-2021-4034
Exploit-free alternative route documented (external projection device)
Structured measurement report form for community data
A confirmed config-only result on a named build (does config alone widen it?)
A redacted binary-diff summary showing exactly what the fullscreen patch changes
Confirmation of the CarPlay config fields and resolutions
Per-build compatibility data (which builds accept the change)
Done
In progress
Open
"""
_Q["de"] = """
Wie Vollbild-CarPlay & -Android-Auto auf NTG6 ermöglicht werden könnte — und welche Tools es braucht
Wie native Vollbild-Projektion auf Mercedes NTG6 / HU6 funktionieren könnte: die zwei Schichten (Zugriff und die Vollbild-Änderung), der umkehrbare Nur-Konfig-Test, der Offline-Binärvergleich und die genauen Open-Source-Tools, die dafür nötig sind.
Vollbild CarPlay NTG6 wie geht das, Android Auto Vollbild Tools, RemoteUI, Binärvergleich, Nur-Konfig-Test, MBUX HU6 Methode, Open Source
Methode · Referenzebene
Wie es gehen könnte — und welche Tools es braucht
Vollbild auf NTG6 / HU6 hat zwei getrennte Schichten. Sie auseinanderzuhalten macht einen offenen, legalen, reproduzierbaren Weg erst möglich.
Lieber einfache Sprache?
Hier stattdessen lesen
Schicht A — Zugriff
Schreibzugriff auf die Projektionskonfiguration der Head-Unit. Beruht auf bereits veröffentlichten Schwachstellen und kann bei neueren Builds geschlossen sein. Nur auf Referenzebene dokumentiert — kein Exploit, keine Payload, keine Zugriffsmethode.
Was Forscher veröffentlicht haben
Schicht B — Die Vollbild-Änderung
Die eigentliche Änderung: Projektionskonfigurationswerte und, bei manchen Builds, ein kleiner Binär-Patch an der UI-Rendering-Komponente. Das ist der Teil, der es wert ist, offen dokumentiert zu werden.
Die Methode, Schritt für Schritt
Ihre Head-Unit bestätigen
API-Level / Software-Build und Displaygröße auslesen. Vollbild hängt vom Build ab.
Nur-Konfig-Test (umkehrbar)
Auf einer eigenen Einheit die Projektionskonfiguration ändern (Breite 1280→1920, Dichte, Seitenverhältnis) und beobachten.
Falls nötig, die Binäränderung lokalisieren
Original und geänderte UI-Rendering-Komponente desselben Builds offline vergleichen, um genau herauszufinden, was sich geändert hat.
Ein redigiertes Ergebnis melden
Build-ID, Konfigurationswerte und eine redigierte Diff-Zusammenfassung veröffentlichen — nie das Binary, den Exploit oder die Zugriffsmethode.
Benötigte Tools
Bewusst minimal. Die Open-Source-Tools sind offline und analytisch — sie beschreiben eine Änderung, sie führen keinen Zugriff aus und flashen nichts.
Ein eigener Mercedes mit NTG6 / HU6
Die einzige Hardware-Voraussetzung.
Eine Möglichkeit, die Projektionskonfiguration auf der eigenen Einheit zu lesen/zu bearbeiten
Damit der umkehrbare Nur-Konfig-Test ausprobiert werden kann. Diese Seite stellt keine Zugriffsmethoden bereit.
Erzeugt und prüft die Projektionswerte für jede Displaygröße.
Berechnet Projektionsabdeckung / Letterboxing.
Offline-Diff zur Lokalisierung der Änderung; liefert eine redigierte Zusammenfassung.
Frühere öffentliche Forschung
Veröffentlichte MBUX-Sicherheitsforschung und CVEs, plus exploit-freie Projektionsprojekte.
Öffnen
Forschung lesen
Jede Notiz ist öffentlich im Repository. Berichte gelten als Berichte, bis ein zweites Fahrzeug sie bestätigt.
Was hier nicht enthalten ist.
Kein Exploit-Code, keine Injection-Strings, keine Ports, keine Zugriffsmethoden, keine Hersteller- oder Tool-Namen, keine Fremd-Firmware. Mögliche neue Schwachstellen laufen über
Responsible Disclosure
HU6-Kompatibilitätsmatrix
Gemeldete Builds und Displays, und was auf jedem gemessen wurde.
Zweiphasige Architektur
Warum Zugriff und die Vollbild-Änderung zwei getrennte Probleme sind.
USB-Architektur
Was über die USB-Verbindung bekannt ist, und was noch offen ist.
Öffentliche Projekte im Vergleich
Offene BMW- und Projektionsprojekte, und wo der Vergleich endet.
Forschungs-Roadmap
Die Reihenfolge der Arbeit, von Baseline-Messungen bis zur Replikation.
RemoteUI und Konfiguration
Wo das Projektionslayout offenbar gesteuert wird.
Die Vollbild-Änderung finden
Der Nur-Konfig-Test und die Offline-Vergleichsmethode.
Projektion messen
Wie man die Abdeckung misst, und das gemeldete Fehlen eines Codierschalters.
Display-Architektur
Telefonbild, reservierter Bereich und physisches Display, getrennt gehalten.
Analyse des Vollbild-Status
Was ein „Vollbild“-Status aussagen kann und was nicht.
Persistenz und Wiederherstellung
Was man zu Neustarts und zur Wiederherstellung des Werkszustands festhalten sollte.
Vergleich zweier statischer Analysen
Wo zwei unabhängige Offline-Analysen übereinstimmen und wo nicht.
Beobachtungen am Firmware-Image
Was eine Offline-Header-Analyse zeigte.
Eingebettete Ressourcen
Warum zwei große Ressourcen nicht mit einem Vollbild-Patch in Verbindung gebracht werden können.
Veröffentlichte MBUX-Sicherheitsforschung: Kaspersky, Keen Lab und die 13 CVEs
Was Kaspersky und Keen Security Lab öffentlich über die erste Generation der Mercedes-Benz-MBUX-Head-Unit offengelegt haben, und wie das mit Vollbild-CarPlay und -Android-Auto auf NTG6 / HU6 zusammenhängt. Nur Zitate, kein Exploit-Code.
MBUX Sicherheitsforschung, Kaspersky Mercedes Head-Unit, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Veröffentlichte Sicherheitsforschung
Nur Zitate · kein Exploit-Code
Was Sicherheitsforscher veröffentlicht haben
Zwei bekannte Forschungsteams haben diese Generation von Mercedes-Displays untersucht und ihre Ergebnisse veröffentlicht. Diese Seite erklärt, was sie gesagt haben und warum es hier wichtig ist.
In einfacher Sprache
Kaspersky und Keen Security Lab suchten nach Schwachstellen im MBUX-System der ersten Generation, zu der auch NTG6 gehört. Sie fanden einige, meldeten sie Mercedes-Benz und veröffentlichten danach Berichte. Kasperskys Bericht dankt Mercedes-Benz für den zügigen Umgang mit allem, was gefunden wurde.
Diese Berichte erklären, warum die Bildschirmeinstellungen des Autos überhaupt erreichbar sind. Sie erklären nicht, wie man CarPlay oder Android Auto auf Vollbild bringt. Das ist eine separate Frage, und genau daran arbeitet dieses Projekt.
Was offengelegt wurde
Kaspersky, 2025
Beschreibt die Platinen der Head-Unit, ihr Linux-System, das interne Netzwerk, Diagnosefunktionen, die Kommunikation zwischen Diensten sowie USB-Datenimport und -export. Das Team testete an einem echten Fahrzeug und am eigenen Testaufbau und vergab 13 CVE-IDs.
Bericht auf Securelist lesen
Keen Security Lab (Tencent)
Frühere Forschung zur selben Plattform. Kaspersky empfiehlt sie als Ausgangspunkt, um die Architektur von MBUX zu verstehen.
Whitepaper (PDF) lesen
Die zwei hier relevanten Einträge
Eine Command-Injection-Schwachstelle in einem Überwachungsdienst der Head-Unit. Community-Berichte nennen sie als Weg in das Linux-System des Displays.
Eine weithin bekannte Schwachstelle in Polkit, einer Standard-Linux-Komponente. Kaspersky berichtet, dass die Head-Unit eine veraltete Version nutzte, wodurch ein gewöhnliches Konto Administratorrechte erlangen könnte. Sie ist älter als die 13 IDs unten und von ihnen getrennt.
Öffentlicher CVE-Eintrag
Die 13 CVE-IDs in Kasperskys Bericht
Warum das nur „Schicht A“ ist
Schicht A ist der Zugriff: die Einstellungen überhaupt erreichen zu können. Schicht B ist die Vollbild-Änderung selbst: was sich ändern muss, damit das Bild den Bildschirm füllt. Die veröffentlichte Forschung deckt nur Schicht A ab. Sie zu kennen ergibt noch kein breiteres Bild.
Der Zugriff kann auch bei neuerer Software geschlossen sein. Berichte sollten immer den genauen Build nennen, und niemand sollte annehmen, dass eine Schwachstelle noch vorhanden ist.
Alle Referenzen
Was dieses Projekt damit macht.
Es zitiert öffentliche CVE-IDs und die Originalberichte.
Es veröffentlicht keinen Exploit-Code und keine Zugriffsschritte, und wird das auch nicht tun.
Wenn Sie etwas Neues finden, nutzen Sie
Live-Status — Open-Source-Vollbild-CarPlay & -Android-Auto auf NTG6 / HU6
Live-Status der Open-Source-Bemühungen, natives Vollbild für Apple CarPlay und Android Auto auf Mercedes NTG6 / HU6 zu ermöglichen: was erledigt ist, was fehlt, und das eine Ergebnis, auf das das Projekt wartet.
NTG6 Vollbild Status, HU6 CarPlay Fortschritt, Android Auto Vollbild Open-Source-Status, Roadmap, was fehlt
Wo die Forschung gerade steht
Aktueller Status wird geladen…
Zuletzt aktualisiert
Fortschritt nach Bereich
Was wir haben
Was fehlt
Das eine, was alles entblockt
Eine einzige, rein faktische Messung von einem echten NTG6-Fahrzeug — verbreitert eine umkehrbare Konfigänderung die Projektion auf Ihrem Build? Diese Antwort macht aus einer offenen Frage eine offene Lösung.
Eine Messung einreichen
Wie man testet
Details gewünscht?
Die Forschungsnotizen lesen
Mechanismus dokumentiert. Wartet auf ein verifiziertes Nur-Konfig-Ergebnis von einem echten Fahrzeug.
Die Projektionskonfigurationsfelder abbilden
Die zweiphasige Architektur dokumentieren (Zugriff vs. Änderung)
Offline-Analysetools veröffentlichen
Frühere öffentliche Sicherheitsforschung & CVEs zitieren
Bestätigtes Nur-Konfig-Vollbild auf einem bekannten Build
Redigierter Binärvergleich der Vollbild-Änderung
CarPlay-Projektionsfelder bestätigt
Offen lizenzierte, reproduzierbare Methode für beide Plattformen
Erste gemessene Baseline: werkseitiges CarPlay-Fenster 1280×708 auf einem 1920×720-Display (Build 081, 12,3″), ein Bericht
Gemeldete Android-Auto-Werte (Breite 1280→1920, Dichte 360→240, actualDensity 300→200, Seitenverhältnis 1.5→1.0)
Zweiphasenmodell: Zugriff (Schicht A) vs. die Vollbild-Änderung (Schicht B)
Offline-Tools: fullscreen_config.py, viewport.py, remoteui_diff.py
Frühere Forschung zitiert: Kaspersky/Securelist, Keen Lab, 13 CVEs inkl. CVE-2023-34404 + Polkit-CVE-2021-4034
Exploit-freie Alternativroute dokumentiert (externes Projektionsgerät)
Strukturiertes Messbericht-Formular für Community-Daten
Ein bestätigtes Nur-Konfig-Ergebnis auf einem benannten Build (verbreitert Konfig allein es?)
Eine redigierte Binärvergleich-Zusammenfassung, die genau zeigt, was der Vollbild-Patch ändert
Bestätigung der CarPlay-Konfigurationsfelder und -Auflösungen
Daten zur Kompatibilität pro Build (welche Builds die Änderung akzeptieren)
Erledigt
In Arbeit
Offen
"""
_Q["fr"] = """
Comment le plein écran CarPlay et Android Auto pourrait être activé sur NTG6 — et les outils qu'il faut
Comment la projection plein écran native sur Mercedes NTG6 / HU6 pourrait fonctionner : les deux couches (accès et le changement plein écran), le test réversible config seule, le diff binaire hors ligne, et les outils open-source exacts nécessaires.
comment passer CarPlay NTG6 en plein écran, outils Android Auto plein écran, RemoteUI, diff binaire, test config seule, méthode MBUX HU6, open source
Méthode · niveau référence
Comment cela pourrait se faire — et les outils qu'il faut
Le plein écran sur NTG6 / HU6 comporte deux couches distinctes. Les garder séparées est ce qui rend possible une voie ouverte, légale et reproductible.
Vous préférez un langage simple ?
Lire ceci à la place
Couche A — Accès
Accès en écriture à la configuration de projection sur l'unité. Repose sur des vulnérabilités déjà publiées et peut être fermé sur des builds plus récents. Documenté au niveau référence uniquement — aucun exploit, charge utile ni méthode d'accès.
Ce que les chercheurs ont publié
Couche B — Le changement plein écran
Le changement proprement dit : les valeurs de configuration de projection et, sur certains builds, un petit correctif binaire au composant de rendu de l'UI. C'est la partie qu'il vaut la peine de documenter ouvertement.
La méthode, étape par étape
Confirmez votre unité
Lisez le niveau d'API / le build logiciel et la taille de l'écran. Le plein écran dépend du build.
Test config seule (réversible)
Sur une unité vous appartenant, changez la configuration de projection (largeur 1280→1920, densité, ratio) et observez.
Si nécessaire, localisez le changement binaire
Comparez hors ligne le composant de rendu de l'UI original et modifié du même build pour trouver exactement ce qui a changé.
Signalez un résultat caviardé
Publiez l'identifiant du build, les valeurs de configuration et un résumé de diff caviardé — jamais le binaire, l'exploit ou la méthode d'accès.
Outils nécessaires
Délibérément minimal. Les outils open-source sont hors ligne et analytiques — ils décrivent un changement, ils n'effectuent aucun accès et ne flashent rien.
Une Mercedes avec NTG6 / HU6 vous appartenant
La seule exigence matérielle.
Un moyen de lire/modifier la configuration de projection sur votre propre unité
Pour pouvoir essayer le test réversible config seule. Ce site ne fournit pas de méthodes d'accès.
Génère et vérifie les valeurs de projection pour toute taille d'écran.
Calcule la couverture de projection / le letterboxing.
Diff hors ligne pour localiser le changement ; produit un résumé caviardé.
Recherches publiques antérieures
Recherches de sécurité MBUX et CVE déjà divulguées, plus des projets de projection sans exploit.
Ouvrir
Lire les recherches
Chaque note est publique dans le dépôt. Les signalements restent des signalements tant qu'une deuxième voiture ne les confirme pas.
Ce qui n'est pas inclus ici.
Aucun code d'exploitation, chaîne d'injection, port, méthode d'accès, nom de fournisseur ou d'outil, ni micrologiciel tiers. Les nouvelles vulnérabilités potentielles passent par la
divulgation responsable
Matrice de compatibilité HU6
Les builds et écrans signalés, et ce qui a été mesuré sur chacun.
Architecture en deux phases
Pourquoi l'accès et le changement plein écran sont deux problèmes distincts.
Architecture USB
Ce qui est connu, et ce qui reste ouvert, sur la connexion USB.
Comparaison avec des projets publics
Projets BMW et de projection ouverts, et où la comparaison s'arrête.
Feuille de route de recherche
L'ordre des travaux, des mesures de référence à la réplication.
RemoteUI et configuration
Où la disposition de la projection semble être contrôlée.
Trouver le changement plein écran
Le test config seule et la méthode de comparaison hors ligne.
Mesurer la projection
Comment mesurer la couverture, et l'absence signalée d'un interrupteur logiciel.
Architecture d'affichage
Image du téléphone, zone réservée et écran physique, gardés séparés.
Analyse de l'état plein écran
Ce qu'un statut « plein écran » peut et ne peut pas nous dire.
Persistance et récupération
Ce qu'il faut noter sur les redémarrages et la restauration de l'état d'usine.
Comparaison de deux analyses statiques
Où deux analyses hors ligne indépendantes concordent et divergent.
Observations sur l'image du micrologiciel
Ce qu'une analyse d'en-tête hors ligne a montré.
Ressources intégrées
Pourquoi deux grandes ressources ne peuvent pas être liées à un correctif plein écran.
Recherche de sécurité MBUX publiée : Kaspersky, Keen Lab et les 13 CVE
Ce que Kaspersky et Keen Security Lab ont publiquement divulgué sur l'unité MBUX Mercedes-Benz de première génération, et son rapport avec le plein écran CarPlay et Android Auto sur NTG6 / HU6. Citations uniquement, aucun code d'exploitation.
recherche de sécurité MBUX, unité Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Recherche de sécurité publiée
Citations uniquement · aucun code d'exploitation
Ce que les chercheurs en sécurité ont publié
Deux équipes de recherche reconnues ont étudié cette génération d'écrans Mercedes et publié leurs résultats. Cette page explique ce qu'elles ont dit et pourquoi cela compte ici.
En langage clair
Kaspersky et Keen Security Lab ont cherché des points faibles dans le système MBUX de première génération, dont NTG6 fait partie. Ils en ont trouvé, en ont informé Mercedes-Benz, puis ont publié des rapports. Le rapport de Kaspersky remercie Mercedes-Benz pour son traitement rapide de tout ce qui a été trouvé.
Ces rapports expliquent pourquoi les réglages d'écran de la voiture sont accessibles du tout. Ils n'expliquent pas comment mettre CarPlay ou Android Auto en plein écran. C'est une question distincte, et c'est celle sur laquelle ce projet travaille.
Ce qui a été divulgué
Kaspersky, 2025
Décrit les cartes de l'unité, son système Linux, son réseau interne, le diagnostic, la messagerie entre services et l'import/export de données USB. L'équipe a testé sur une vraie voiture et sur son propre banc d'essai, et a attribué 13 identifiants CVE.
Lire le rapport sur Securelist
Keen Security Lab (Tencent)
Recherche antérieure sur la même plateforme. Kaspersky la recommande comme point de départ pour comprendre l'architecture de MBUX.
Lire le livre blanc (PDF)
Les deux entrées qui comptent ici
Une faille d'injection de commande dans un service de surveillance de l'unité. Des signalements de contributeurs la désignent comme la voie d'entrée vers le système Linux de l'écran.
Une faille largement connue dans Polkit, un composant Linux standard. Kaspersky signale que l'unité utilisait une version obsolète, pouvant permettre à un compte ordinaire d'obtenir des droits d'administrateur. Elle est antérieure aux 13 identifiants ci-dessous, et distincte d'eux.
Entrée CVE publique
Les 13 identifiants CVE du rapport Kaspersky
Pourquoi ce n'est que la « couche A »
La couche A, c'est l'accès : pouvoir atteindre les réglages. La couche B, c'est le changement plein écran lui-même : ce qui doit différer pour que l'image remplisse l'écran. La recherche publiée ne couvre que la couche A. La connaître ne produit pas une image plus large.
L'accès peut aussi être fermé sur des logiciels plus récents. Les signalements devraient toujours préciser le build exact, et personne ne devrait supposer qu'une faille est encore présente.
Toutes les références
Ce que ce projet en fait.
Il cite des identifiants CVE publics et les rapports originaux.
Il ne publie pas de code d'exploitation ni d'étapes d'accès, et ne le fera pas.
Si vous trouvez quelque chose de nouveau, utilisez la
Statut en direct — Plein écran CarPlay & Android Auto open-source sur NTG6 / HU6
Statut en direct de l'effort open-source pour activer le plein écran natif d'Apple CarPlay et Android Auto sur Mercedes NTG6 / HU6 : ce qui est fait, ce qui manque, et le seul résultat que le projet attend.
statut plein écran NTG6, avancement CarPlay HU6, statut open source plein écran Android Auto, feuille de route, ce qui manque
Où en est la recherche
Chargement du statut actuel…
Dernière mise à jour
Avancement par axe
Ce que nous avons
Ce qui manque
La seule chose qui débloque tout
Une seule mesure factuelle venant d'une vraie voiture NTG6 — un changement de config réversible élargit-il la projection sur votre build ? Cette réponse transforme une question ouverte en solution ouverte.
Envoyer une mesure
Comment tester
Vous voulez les détails ?
Lire les notes de recherche
Mécanisme documenté. En attente d'un résultat config seule vérifié sur une vraie voiture.
Cartographier les champs de configuration de projection
Documenter l'architecture en deux phases (accès vs changement)
Publier des outils d'analyse hors ligne
Citer les recherches de sécurité et CVE antérieures publiques
Plein écran config seule confirmé sur un build connu
Diff binaire caviardé du changement plein écran
Champs de configuration CarPlay confirmés
Méthode reproductible et librement licenciée pour les deux plateformes
Première mesure de référence : fenêtre CarPlay d'usine 1280×708 sur un écran 1920×720 (build 081, 12,3″), un signalement
Valeurs Android Auto signalées (largeur 1280→1920, densité 360→240, actualDensity 300→200, ratio 1.5→1.0)
Modèle en deux phases : accès (couche A) vs le changement plein écran (couche B)
Outils hors ligne : fullscreen_config.py, viewport.py, remoteui_diff.py
Recherches antérieures citées : Kaspersky/Securelist, Keen Lab, 13 CVE dont CVE-2023-34404 + Polkit CVE-2021-4034
Voie alternative sans exploit documentée (appareil de projection externe)
Formulaire structuré de rapport de mesure pour les données communautaires
Un résultat config seule confirmé sur un build nommé (la config seule l'élargit-elle ?)
Un résumé de diff binaire caviardé montrant exactement ce que change le correctif plein écran
Confirmation des champs de configuration et des résolutions CarPlay
Données de compatibilité par build (quels builds acceptent le changement)
Terminé
En cours
Ouvert
"""
_Q["it"] = """
Come si potrebbe abilitare CarPlay e Android Auto a schermo intero su NTG6 — e gli strumenti necessari
Come potrebbe funzionare la proiezione nativa a schermo intero su Mercedes NTG6 / HU6: i due livelli (accesso e la modifica a schermo intero), il test reversibile solo-config, il diff binario offline e gli strumenti open-source esatti necessari.
come mettere CarPlay a schermo intero NTG6, strumenti Android Auto schermo intero, RemoteUI, diff binario, test solo-config, metodo MBUX HU6, open source
Metodo · livello di riferimento
Come si potrebbe fare — e quali strumenti servono
Lo schermo intero su NTG6 / HU6 ha due livelli separati. Tenerli distinti è ciò che rende possibile un percorso aperto, legale e riproducibile.
Preferisci un linguaggio semplice?
Leggi questo invece
Livello A — Accesso
Accesso in scrittura alla configurazione di proiezione sull'unità. Si basa su vulnerabilità già pubblicate e può essere chiuso su build più recenti. Documentato solo a livello di riferimento — nessun exploit, payload o metodo di accesso.
Cosa hanno pubblicato i ricercatori
Livello B — La modifica a schermo intero
La modifica vera e propria: i valori di configurazione di proiezione e, su alcuni build, una piccola patch binaria al componente di rendering dell'UI. Questa è la parte che vale la pena documentare apertamente.
Il metodo, passo per passo
Conferma la tua unità
Leggi il livello API / build software e la dimensione del display. Lo schermo intero dipende dal build.
Test solo-config (reversibile)
Su un'unità di tua proprietà, cambia la configurazione di proiezione (larghezza 1280→1920, densità, aspetto) e osserva.
Se serve, individua la modifica binaria
Confronta offline il componente di rendering dell'UI originale e modificato dello stesso build per trovare esattamente cosa è cambiato.
Segnala un risultato oscurato
Pubblica l'id del build, i valori di configurazione e un riassunto del diff oscurato — mai il binario, l'exploit o il metodo di accesso.
Strumenti necessari
Deliberatamente minimi. Gli strumenti open-source sono offline e analitici — descrivono una modifica, non eseguono accessi né flashano nulla.
Una Mercedes con NTG6 / HU6 di tua proprietà
L'unico requisito hardware.
Un modo per leggere/modificare la configurazione di proiezione sulla tua unità
Per poter provare il test reversibile solo-config. Questo sito non fornisce metodi di accesso.
Genera e verifica i valori di proiezione per qualsiasi dimensione di display.
Calcola la copertura della proiezione / il letterboxing.
Diff offline per individuare la modifica; produce un riassunto oscurato.
Ricerche pubbliche precedenti
Ricerche di sicurezza MBUX e CVE già divulgate, più progetti di proiezione senza exploit.
Apri
Leggi la ricerca
Ogni nota è pubblica nel repository. Le segnalazioni restano segnalazioni finché una seconda auto non le conferma.
Cosa non è incluso qui.
Nessun codice exploit, stringa di injection, porta, metodo di accesso, nome di fornitore o strumento, né firmware di terze parti. Eventuali nuove vulnerabilità passano dalla
divulgazione responsabile
Matrice di compatibilità HU6
Build e display segnalati, e cosa è stato misurato su ciascuno.
Architettura a due fasi
Perché l'accesso e la modifica a schermo intero sono due problemi separati.
Architettura USB
Cosa si sa, e cosa resta ancora aperto, sulla connessione USB.
Confronto con progetti pubblici
Progetti BMW e di proiezione aperti, e dove si ferma il confronto.
Roadmap di ricerca
L'ordine dei lavori, dalle misure di base alla replica.
RemoteUI e configurazione
Dove sembra essere controllato il layout di proiezione.
Trovare la modifica a schermo intero
Il test solo-config e il metodo di confronto offline.
Misurare la proiezione
Come misurare la copertura, e la segnalata assenza di un interruttore software.
Architettura del display
Immagine del telefono, area riservata e pannello fisico, tenuti separati.
Analisi dello stato schermo intero
Cosa può e non può dirci uno stato “schermo intero”.
Persistenza e ripristino
Cosa registrare su riavvii e ripristino dello stato di fabbrica.
Confronto tra due analisi statiche
Dove due analisi offline indipendenti concordano e dove divergono.
Osservazioni sull'immagine del firmware
Cosa ha mostrato un'analisi offline dell'header.
Risorse incorporate
Perché due grandi risorse non possono essere collegate a una patch per lo schermo intero.
Ricerca di sicurezza MBUX pubblicata: Kaspersky, Keen Lab e le 13 CVE
Cosa hanno divulgato pubblicamente Kaspersky e Keen Security Lab sull'unità MBUX Mercedes-Benz di prima generazione, e come si collega allo schermo intero di CarPlay e Android Auto su NTG6 / HU6. Solo citazioni, nessun codice exploit.
ricerca sicurezza MBUX, unità Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Ricerca di sicurezza pubblicata
Solo citazioni · nessun codice exploit
Cosa hanno pubblicato i ricercatori di sicurezza
Due team di ricerca noti hanno studiato questa generazione di display Mercedes e pubblicato i risultati. Questa pagina spiega cosa hanno detto e perché è rilevante qui.
In parole semplici
Kaspersky e Keen Security Lab hanno cercato punti deboli nel sistema MBUX di prima generazione, a cui appartiene NTG6. Ne hanno trovati alcuni, lo hanno comunicato a Mercedes-Benz, e poi hanno pubblicato i rapporti. Il rapporto di Kaspersky ringrazia Mercedes-Benz per la gestione tempestiva di tutto ciò che è stato trovato.
Quei rapporti spiegano perché le impostazioni dello schermo dell'auto siano raggiungibili. Non spiegano come mettere CarPlay o Android Auto a schermo intero. È una domanda separata, ed è quella su cui lavora questo progetto.
Cosa è stato divulgato
Kaspersky, 2025
Descrive le schede dell'unità, il suo sistema Linux, la rete interna, la diagnostica, la messaggistica tra servizi e l'importazione/esportazione dati via USB. Il team ha testato su un'auto vera e sul proprio banco di prova, assegnando 13 ID CVE.
Leggi il rapporto su Securelist
Keen Security Lab (Tencent)
Ricerca precedente sulla stessa piattaforma. Kaspersky la raccomanda come punto di partenza per capire l'architettura di MBUX.
Leggi il whitepaper (PDF)
Le due voci che contano qui
Una debolezza di command injection in un servizio di monitoraggio dell'unità. Le segnalazioni dei contributori la indicano come la via d'ingresso al sistema Linux del display.
Una falla ampiamente nota in Polkit, un componente Linux standard. Kaspersky riferisce che l'unità usava una versione obsoleta, che poteva permettere a un account comune di ottenere diritti di amministratore. È precedente e separata dai 13 ID sottostanti.
Voce CVE pubblica
I 13 ID CVE nel rapporto Kaspersky
Perché questo è solo il “Livello A”
Il livello A è l'accesso: poter raggiungere le impostazioni. Il livello B è la modifica a schermo intero stessa: cosa deve cambiare perché l'immagine riempia lo schermo. La ricerca pubblicata copre solo il livello A. Conoscerlo non produce un'immagine più larga.
L'accesso può anche essere chiuso su software più recenti. Le segnalazioni dovrebbero sempre indicare il build esatto, e nessuno dovrebbe presumere che una falla sia ancora presente.
Tutti i riferimenti
Cosa fa questo progetto con queste informazioni.
Cita ID CVE pubblici e i rapporti originali.
Non pubblica codice exploit né passaggi di accesso, e non lo farà.
Se trovi qualcosa di nuovo, usa la
Stato live — Schermo intero open-source CarPlay & Android Auto su NTG6 / HU6
Stato live dello sforzo open-source per abilitare lo schermo intero nativo di Apple CarPlay e Android Auto su Mercedes NTG6 / HU6: cosa è fatto, cosa manca, e l'unico risultato che il progetto sta aspettando.
stato schermo intero NTG6, avanzamento CarPlay HU6, stato open source schermo intero Android Auto, roadmap, cosa manca
Dove sta la ricerca adesso
Caricamento stato attuale…
Ultimo aggiornamento
Avanzamento per area
Cosa abbiamo
Cosa manca
L'unica cosa che sblocca tutto
Una singola misurazione basata solo sui fatti da un'auto NTG6 reale — una modifica di configurazione reversibile allarga la proiezione sul tuo build? Quella risposta trasforma una domanda aperta in una soluzione aperta.
Invia una misurazione
Come testare
Vuoi i dettagli?
Leggi le note di ricerca
Meccanismo documentato. In attesa di un risultato solo-config verificato da un'auto reale.
Mappare i campi di configurazione della proiezione
Documentare l'architettura a due fasi (accesso vs modifica)
Pubblicare strumenti di analisi offline
Citare ricerche di sicurezza e CVE pubbliche precedenti
Schermo intero solo-config confermato su un build noto
Diff binario oscurato della modifica a schermo intero
Campi di configurazione CarPlay confermati
Metodo riproducibile e con licenza aperta per entrambe le piattaforme
Prima misura di riferimento: finestra CarPlay di fabbrica 1280×708 su un pannello 1920×720 (build 081, 12,3″), una segnalazione
Valori Android Auto segnalati (larghezza 1280→1920, densità 360→240, actualDensity 300→200, aspetto 1.5→1.0)
Modello a due fasi: accesso (Livello A) vs la modifica a schermo intero (Livello B)
Strumenti offline: fullscreen_config.py, viewport.py, remoteui_diff.py
Ricerche precedenti citate: Kaspersky/Securelist, Keen Lab, 13 CVE incl. CVE-2023-34404 + Polkit CVE-2021-4034
Via alternativa senza exploit documentata (dispositivo di proiezione esterno)
Modulo strutturato per report di misurazione per i dati della community
Un risultato solo-config confermato su un build indicato (la sola config lo allarga?)
Un riassunto di diff binario oscurato che mostra esattamente cosa cambia la patch per lo schermo intero
Conferma dei campi di configurazione e delle risoluzioni CarPlay
Dati di compatibilità per build (quali build accettano la modifica)
Fatto
In corso
Aperto
"""
_Q["es"] = """
Cómo podría habilitarse CarPlay y Android Auto a pantalla completa en NTG6 — y las herramientas que hacen falta
Cómo podría funcionar la proyección nativa a pantalla completa en Mercedes NTG6 / HU6: las dos capas (acceso y el cambio a pantalla completa), la prueba reversible solo-config, el diff binario sin conexión, y las herramientas de código abierto exactas que se necesitan.
cómo poner CarPlay a pantalla completa NTG6, herramientas Android Auto pantalla completa, RemoteUI, diff binario, prueba solo-config, método MBUX HU6, código abierto
Método · nivel de referencia
Cómo podría hacerse — y qué herramientas hacen falta
La pantalla completa en NTG6 / HU6 tiene dos capas separadas. Mantenerlas separadas es lo que hace posible un camino abierto, legal y reproducible.
¿Prefieres un lenguaje sencillo?
Lee esto en su lugar
Capa A — Acceso
Acceso de escritura a la configuración de proyección en la unidad. Se apoya en vulnerabilidades ya publicadas y puede estar cerrado en builds más recientes. Documentado solo a nivel de referencia — sin exploit, carga útil ni método de acceso.
Lo que han publicado los investigadores
Capa B — El cambio a pantalla completa
El cambio en sí: los valores de configuración de proyección y, en algunos builds, un pequeño parche binario al componente de renderizado de la UI. Esta es la parte que vale la pena documentar abiertamente.
El método, paso a paso
Confirma tu unidad
Lee el nivel de API / build de software y el tamaño de la pantalla. La pantalla completa depende del build.
Prueba solo-config (reversible)
En una unidad de tu propiedad, cambia la configuración de proyección (ancho 1280→1920, densidad, relación) y observa.
Si hace falta, localiza el cambio binario
Compara sin conexión el componente de renderizado de la UI original y modificado del mismo build para encontrar exactamente qué cambió.
Informa un resultado redactado
Publica el id del build, los valores de configuración y un resumen de diff redactado — nunca el binario, el exploit ni el método de acceso.
Herramientas necesarias
Deliberadamente mínimas. Las herramientas de código abierto son sin conexión y analíticas — describen un cambio, no realizan acceso ni flashean nada.
Un Mercedes con NTG6 / HU6 de tu propiedad
El único requisito de hardware.
Una forma de leer/editar la configuración de proyección en tu propia unidad
Para poder probar la prueba reversible solo-config. Este sitio no proporciona métodos de acceso.
Genera y verifica los valores de proyección para cualquier tamaño de pantalla.
Calcula la cobertura de proyección / el letterboxing.
Diff sin conexión para localizar el cambio; produce un resumen redactado.
Investigación pública previa
Investigación de seguridad MBUX y CVEs ya divulgadas, más proyectos de proyección sin exploits.
Abrir
Leer la investigación
Cada nota es pública en el repositorio. Los informes siguen siendo informes hasta que un segundo coche los confirma.
Lo que esto no incluye.
Sin código de exploit, cadenas de inyección, puertos, métodos de acceso, nombres de proveedores o herramientas, ni firmware de terceros. Las posibles nuevas vulnerabilidades pasan por la
divulgación responsable
Matriz de compatibilidad HU6
Builds y pantallas reportados, y qué se midió en cada uno.
Arquitectura de dos fases
Por qué el acceso y el cambio a pantalla completa son dos problemas separados.
Arquitectura USB
Qué se sabe, y qué sigue abierto, sobre la conexión USB.
Comparación con proyectos públicos
Proyectos BMW y de proyección abiertos, y dónde termina la comparación.
Hoja de ruta de investigación
El orden del trabajo, desde mediciones de referencia hasta la replicación.
RemoteUI y configuración
Dónde parece controlarse el diseño de la proyección.
Encontrar el cambio a pantalla completa
La prueba solo-config y el método de comparación sin conexión.
Medir la proyección
Cómo medir la cobertura, y la reportada falta de un interruptor por software.
Arquitectura de la pantalla
Imagen del teléfono, área reservada y panel físico, mantenidos separados.
Análisis del estado de pantalla completa
Qué puede y qué no puede decirnos un estado de «pantalla completa».
Persistencia y recuperación
Qué registrar sobre reinicios y la restauración del estado de fábrica.
Comparación de dos análisis estáticos
Dónde coinciden y dónde difieren dos análisis sin conexión independientes.
Observaciones de la imagen del firmware
Qué mostró una revisión de cabecera sin conexión.
Recursos incrustados
Por qué dos recursos grandes no pueden vincularse a un parche de pantalla completa.
Investigación de seguridad MBUX publicada: Kaspersky, Keen Lab y los 13 CVE
Lo que Kaspersky y Keen Security Lab divulgaron públicamente sobre la unidad MBUX Mercedes-Benz de primera generación, y cómo se relaciona con la pantalla completa de CarPlay y Android Auto en NTG6 / HU6. Solo citas, sin código de exploit.
investigación de seguridad MBUX, unidad Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Investigación de seguridad publicada
Solo citas · sin código de exploit
Lo que han publicado los investigadores de seguridad
Dos equipos de investigación reconocidos estudiaron esta generación de pantallas Mercedes y publicaron sus hallazgos. Esta página explica qué dijeron y por qué importa aquí.
En lenguaje sencillo
Kaspersky y Keen Security Lab buscaron puntos débiles en el sistema MBUX de primera generación, al que pertenece NTG6. Encontraron algunos, se lo comunicaron a Mercedes-Benz, y luego publicaron informes. El informe de Kaspersky agradece a Mercedes-Benz su rápida gestión de todo lo encontrado.
Esos informes explican por qué los ajustes de pantalla del coche son accesibles en absoluto. No explican cómo poner CarPlay o Android Auto a pantalla completa. Esa es una pregunta aparte, y es la que trabaja este proyecto.
Qué se divulgó
Kaspersky, 2025
Describe las placas de la unidad, su sistema Linux, la red interna, el diagnóstico, la mensajería entre servicios y la importación/exportación de datos por USB. El equipo probó en un coche real y en su propio banco de pruebas, y asignó 13 ID CVE.
Leer el informe en Securelist
Keen Security Lab (Tencent)
Investigación previa sobre la misma plataforma. Kaspersky la recomienda como punto de partida para entender la arquitectura de MBUX.
Leer el whitepaper (PDF)
Las dos entradas que importan aquí
Una debilidad de inyección de comandos en un servicio de monitorización de la unidad. Los informes de colaboradores la señalan como la vía de entrada al sistema Linux de la pantalla.
Un fallo ampliamente conocido en Polkit, un componente estándar de Linux. Kaspersky informa de que la unidad usaba una versión obsoleta, que podría permitir que una cuenta ordinaria obtuviera derechos de administrador. Es anterior a los 13 ID siguientes, y está separada de ellos.
Entrada CVE pública
Los 13 ID CVE del informe de Kaspersky
Por qué esto es solo la «Capa A»
La capa A es el acceso: poder llegar a los ajustes. La capa B es el cambio a pantalla completa en sí: qué tiene que ser diferente para que la imagen llene la pantalla. La investigación publicada cubre solo la capa A. Conocerla no produce una imagen más ancha.
El acceso también puede estar cerrado en software más reciente. Los informes siempre deberían indicar el build exacto, y nadie debería asumir que un fallo sigue presente.
Todas las referencias
Lo que este proyecto hace con esto.
Cita ID CVE públicos y los informes originales.
No publica código de exploit ni pasos de acceso, y no lo hará.
Si encuentras algo nuevo, usa la
Estado en vivo — Pantalla completa de código abierto CarPlay y Android Auto en NTG6 / HU6
Estado en vivo del esfuerzo de código abierto para habilitar la pantalla completa nativa de Apple CarPlay y Android Auto en Mercedes NTG6 / HU6: qué está hecho, qué falta, y el único resultado que el proyecto está esperando.
estado pantalla completa NTG6, progreso CarPlay HU6, estado código abierto pantalla completa Android Auto, hoja de ruta, qué falta
Dónde está ahora la investigación
Cargando estado actual…
Última actualización
Progreso por área
Lo que tenemos
Lo que falta
Lo único que lo desbloquea todo
Una sola medición basada solo en hechos de un coche NTG6 real — ¿un cambio de configuración reversible ensancha la proyección en tu build? Esa respuesta convierte una pregunta abierta en una solución abierta.
Enviar una medición
Cómo probar
¿Quieres los detalles?
Lee las notas de investigación
Mecanismo documentado. Esperando un resultado solo-config verificado de un coche real.
Mapear los campos de configuración de proyección
Documentar la arquitectura de dos fases (acceso vs cambio)
Publicar herramientas de análisis sin conexión
Citar investigación de seguridad y CVE públicas previas
Pantalla completa solo-config confirmada en un build conocido
Diff binario redactado del cambio a pantalla completa
Campos de configuración de CarPlay confirmados
Método reproducible y con licencia abierta para ambas plataformas
Primera medición de referencia: ventana de CarPlay de fábrica 1280×708 en un panel de 1920×720 (build 081, 12,3″), un informe
Valores de Android Auto reportados (ancho 1280→1920, densidad 360→240, actualDensity 300→200, relación 1.5→1.0)
Modelo de dos fases: acceso (capa A) vs el cambio a pantalla completa (capa B)
Herramientas sin conexión: fullscreen_config.py, viewport.py, remoteui_diff.py
Investigación previa citada: Kaspersky/Securelist, Keen Lab, 13 CVE incl. CVE-2023-34404 + CVE-2021-4034 de Polkit
Ruta alternativa sin exploits documentada (dispositivo de proyección externo)
Formulario estructurado de informe de medición para datos de la comunidad
Un resultado solo-config confirmado en un build nombrado (¿la config por sí sola lo ensancha?)
Un resumen de diff binario redactado que muestra exactamente qué cambia el parche de pantalla completa
Confirmación de los campos de configuración y resoluciones de CarPlay
Datos de compatibilidad por build (qué builds aceptan el cambio)
Hecho
En curso
Abierto
"""
_Q["ro"] = """
Cum ar putea fi activat CarPlay și Android Auto pe tot ecranul pe NTG6 — și uneltele necesare
Cum ar putea funcționa proiecția nativă pe tot ecranul pe Mercedes NTG6 / HU6: cele două straturi (accesul și schimbarea de ecran complet), testul reversibil doar-config, diff-ul binar offline și uneltele open-source exacte de care e nevoie.
cum pui CarPlay pe tot ecranul pe NTG6, unelte Android Auto tot ecranul, RemoteUI, diff binar, test doar-config, metodă MBUX HU6, open source
Metodă · nivel de referință
Cum s-ar putea face — și ce unelte sunt necesare
Ecranul complet pe NTG6 / HU6 are două straturi separate. Ținerea lor separată e ceea ce face posibilă o cale deschisă, legală și reproductibilă.
Preferi limbaj simplu?
Citește asta în loc
Stratul A — Acces
Acces de scriere la configurația de proiecție pe unitate. Se bazează pe vulnerabilități deja publicate și poate fi închis pe build-uri mai noi. Documentat doar la nivel de referință — fără exploit, payload sau metodă de acces.
Ce au publicat cercetătorii
Stratul B — Schimbarea de ecran complet
Schimbarea propriu-zisă: valorile configurației de proiecție și, pe unele build-uri, un mic patch binar la componenta de randare a UI. Asta e partea care merită documentată deschis.
Metoda, pas cu pas
Confirmă-ți unitatea
Citește nivelul API / build-ul software și dimensiunea ecranului. Ecranul complet depinde de build.
Test doar-config (reversibil)
Pe o unitate pe care o deții, schimbă configurația de proiecție (lățime 1280→1920, densitate, aspect) și observă.
Dacă e nevoie, localizează schimbarea binară
Compară offline componenta de randare a UI originală și cea modificată din același build, ca să afli exact ce s-a schimbat.
Raportează un rezultat redactat
Publică id-ul build-ului, valorile de configurație și un rezumat de diff redactat — niciodată binarul, exploit-ul sau metoda de acces.
Unelte necesare
Deliberat minime. Uneltele open-source sunt offline și analitice — descriu o schimbare, nu fac acces și nu flashează nimic.
Un Mercedes cu NTG6 / HU6 pe care îl deții
Singura cerință hardware.
Un mod de a citi/edita configurația de proiecție pe propria unitate
Ca să poți încerca testul reversibil doar-config. Acest site nu oferă metode de acces.
Generează și verifică valorile de proiecție pentru orice dimensiune de ecran.
Calculează acoperirea proiecției / letterboxing-ul.
Diff offline pentru localizarea schimbării; produce un rezumat redactat.
Cercetări publice anterioare
Cercetări de securitate MBUX și CVE-uri deja publicate, plus proiecte de proiecție fără exploit.
Deschide
Citește cercetarea
Fiecare notă e publică în repository. Rapoartele rămân rapoarte până când o a doua mașină le confirmă.
Ce nu include aici.
Fără cod de exploit, șiruri de injectare, porturi, metode de acces, nume de furnizori sau unelte, ori firmware terț. Vulnerabilitățile noi posibile trec prin
dezvăluire responsabilă
Matricea de compatibilitate HU6
Build-urile și ecranele raportate, și ce s-a măsurat pe fiecare.
Arhitectura în două faze
De ce accesul și schimbarea de ecran complet sunt două probleme separate.
Arhitectura USB
Ce se știe, și ce rămâne încă deschis, despre conexiunea USB.
Proiecte publice comparate
Proiecte deschise BMW și de proiecție, și unde se oprește comparația.
Foaia de parcurs a cercetării
Ordinea lucrărilor, de la măsurătorile de bază până la replicare.
RemoteUI și configurație
Unde pare să fie controlat layout-ul proiecției.
Găsirea schimbării de ecran complet
Testul doar-config și metoda de comparație offline.
Măsurarea proiecției
Cum se măsoară acoperirea, și lipsa raportată a unui comutator din software.
Arhitectura ecranului
Imaginea telefonului, zona rezervată și panoul fizic, ținute separat.
Analiza stării de ecran complet
Ce poate și ce nu poate să ne spună un status „ecran complet”.
Persistență și recuperare
Ce trebuie notat despre repornire și restaurarea stării din fabrică.
Compararea a două analize statice
Unde sunt de acord și unde diferă două analize offline independente.
Observații asupra imaginii de firmware
Ce a arătat o analiză offline a header-ului.
Resurse încorporate
De ce două resurse mari nu pot fi legate de un patch de ecran complet.
Cercetare de securitate MBUX publicată: Kaspersky, Keen Lab și cele 13 CVE-uri
Ce au dezvăluit public Kaspersky și Keen Security Lab despre unitatea MBUX Mercedes-Benz de prima generație, și cum se leagă de ecranul complet pentru CarPlay și Android Auto pe NTG6 / HU6. Doar citări, fără cod de exploit.
cercetare de securitate MBUX, unitate Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Cercetare de securitate publicată
Doar citări · fără cod de exploit
Ce au publicat cercetătorii în securitate
Două echipe de cercetare cunoscute au studiat această generație de ecrane Mercedes și și-au publicat concluziile. Pagina asta explică ce au spus și de ce contează aici.
Pe înțelesul tuturor
Kaspersky și Keen Security Lab au căutat puncte slabe în sistemul MBUX de prima generație, din care face parte NTG6. Au găsit câteva, au anunțat Mercedes-Benz, apoi au publicat rapoarte. Raportul Kaspersky le mulțumește celor de la Mercedes-Benz pentru modul prompt în care au tratat tot ce s-a găsit.
Acele rapoarte explică de ce setările ecranului mașinii pot fi atinse deloc. Nu explică cum se pune CarPlay sau Android Auto pe tot ecranul. E o întrebare separată, și exact la ea lucrează acest proiect.
Ce s-a dezvăluit
Kaspersky, 2025
Descrie plăcile unității, sistemul său Linux, rețeaua internă, diagnosticarea, mesageria dintre servicii și importul/exportul de date prin USB. Echipa a testat pe o mașină reală și pe propriul banc de testare, și a atribuit 13 ID-uri CVE.
Citește raportul pe Securelist
Keen Security Lab (Tencent)
Cercetare anterioară pe aceeași platformă. Kaspersky o recomandă ca punct de plecare pentru înțelegerea arhitecturii MBUX.
Citește whitepaper-ul (PDF)
Cele două intrări care contează aici
O vulnerabilitate de injectare de comenzi într-un serviciu de monitorizare de pe unitate. Rapoarte ale contribuitorilor o descriu ca pe calea de intrare în sistemul Linux al ecranului.
O vulnerabilitate larg cunoscută în Polkit, o componentă Linux standard. Kaspersky raportează că unitatea folosea o versiune învechită, care ar fi putut permite unui cont obișnuit să obțină drepturi de administrator. E mai veche decât cele 13 ID-uri de mai jos, și separată de ele.
Intrare CVE publică
Cele 13 ID-uri CVE din raportul Kaspersky
De ce e doar „Stratul A”
Stratul A e accesul: a putea ajunge la setări. Stratul B e chiar schimbarea de ecran complet: ce trebuie să fie diferit ca imaginea să umple ecranul. Cercetarea publicată acoperă doar Stratul A. Cunoașterea lui nu produce o imagine mai largă.
Accesul poate fi de asemenea închis pe software mai nou. Rapoartele ar trebui să precizeze mereu build-ul exact, și nimeni nu ar trebui să presupună că o vulnerabilitate e încă prezentă.
Toate referințele
Ce face acest proiect cu asta.
Citează ID-uri CVE publice și rapoartele originale.
Nu publică cod de exploit sau pași de acces, și nu o va face niciodată.
Dacă găsești ceva nou, folosește
Status live — Ecran complet open-source CarPlay & Android Auto pe NTG6 / HU6
Status live al efortului open-source de a activa ecranul complet nativ pentru Apple CarPlay și Android Auto pe Mercedes NTG6 / HU6: ce e gata, ce lipsește, și singurul rezultat pe care îl așteaptă proiectul.
status ecran complet NTG6, progres CarPlay HU6, status open source ecran complet Android Auto, foaie de parcurs, ce lipsește
Unde a ajuns cercetarea acum
Se încarcă statusul curent…
Ultima actualizare
Progres pe domenii
Ce avem
Ce lipsește
Singurul lucru care deblochează totul
O singură măsurătoare bazată doar pe fapte, de pe o mașină NTG6 reală — o schimbare reversibilă doar-config lărgește proiecția pe build-ul tău? Răspunsul ăsta transformă o întrebare deschisă într-o soluție deschisă.
Trimite o măsurătoare
Cum testezi
Vrei detaliile?
Citește notele de cercetare
Mecanism documentat. Se așteaptă un rezultat doar-config verificat de pe o mașină reală.
Maparea câmpurilor de configurație a proiecției
Documentarea arhitecturii în două faze (acces vs schimbare)
Publicarea uneltelor de analiză offline
Citarea cercetării de securitate anterioare publice & a CVE-urilor
Ecran complet doar-config confirmat pe un build cunoscut
Diff binar redactat al schimbării de ecran complet
Câmpurile de configurație CarPlay confirmate
Metodă deschis licențiată și reproductibilă pentru ambele platforme
Prima măsurătoare de bază: fereastră CarPlay din fabrică 1280×708 pe un panou 1920×720 (build 081, 12,3″), un raport
Valori Android Auto raportate (lățime 1280→1920, densitate 360→240, actualDensity 300→200, aspect 1.5→1.0)
Model în două faze: acces (Stratul A) vs schimbarea de ecran complet (Stratul B)
Unelte offline: fullscreen_config.py, viewport.py, remoteui_diff.py
Cercetare anterioară citată: Kaspersky/Securelist, Keen Lab, 13 CVE-uri incl. CVE-2023-34404 + Polkit CVE-2021-4034
Rută alternativă fără exploit documentată (dispozitiv extern de proiecție)
Formular structurat de raport de măsurătoare pentru date comunitare
Un rezultat doar-config confirmat pe un build numit (doar configul singur îl lărgește?)
Un rezumat de diff binar redactat care arată exact ce schimbă patch-ul de ecran complet
Confirmarea câmpurilor de configurație CarPlay și a rezoluțiilor
Date de compatibilitate per build (care build-uri acceptă schimbarea)
Gata
În lucru
Deschis
"""
_Q["ru"] = """
Как можно включить CarPlay и Android Auto на весь экран на NTG6 — и какие для этого нужны инструменты
Как могла бы работать нативная проекция на весь экран на Mercedes NTG6 / HU6: два слоя (доступ и изменение для полного экрана), обратимый тест «только конфиг», офлайн-сравнение бинарников и точные открытые инструменты, которые для этого нужны.
как сделать CarPlay на весь экран NTG6, инструменты Android Auto на весь экран, RemoteUI, бинарный diff, тест только конфиг, метод MBUX HU6, открытый код
Метод · справочный уровень
Как это можно было бы сделать — и какие нужны инструменты
У полного экрана на NTG6 / HU6 два отдельных слоя. Именно их разделение делает возможным открытый, законный и воспроизводимый путь.
Предпочитаете простой язык?
Прочитать вместо этого
Слой A — Доступ
Доступ на запись к конфигурации проекции на головном устройстве. Опирается на уже опубликованные уязвимости и может быть закрыт на более новых сборках. Документировано только на справочном уровне — без эксплойта, полезной нагрузки или метода доступа.
Что опубликовали исследователи
Слой B — Изменение для полного экрана
Собственно изменение: значения конфигурации проекции и, на некоторых сборках, небольшой бинарный патч компонента отрисовки UI. Именно эту часть стоит открыто документировать.
Метод, шаг за шагом
Подтвердите своё устройство
Считайте уровень API / программную сборку и размер экрана. Полный экран зависит от сборки.
Тест только конфиг (обратимый)
На устройстве, которым вы владеете, измените конфигурацию проекции (ширина 1280→1920, плотность, соотношение) и посмотрите.
Если нужно, найдите бинарное изменение
Сравните офлайн исходный и изменённый компонент отрисовки UI той же сборки, чтобы точно найти, что изменилось.
Сообщите об отредактированном результате
Опубликуйте id сборки, значения конфигурации и отредактированную сводку diff — никогда не бинарник, эксплойт или метод доступа.
Необходимые инструменты
Намеренно минимальны. Открытые инструменты работают офлайн и только анализируют — они описывают изменение, но не выполняют доступ и ничего не прошивают.
Свой Mercedes с NTG6 / HU6
Единственное требование к оборудованию.
Способ читать/редактировать конфигурацию проекции на своём устройстве
Чтобы можно было попробовать обратимый тест только конфиг. Этот сайт не предоставляет методы доступа.
Генерирует и проверяет значения проекции для любого размера экрана.
Вычисляет покрытие проекции / леттербоксинг.
Офлайн-diff для поиска изменения; выдаёт отредактированную сводку.
Прежние публичные исследования
Раскрытые исследования безопасности MBUX и CVE, плюс проекты проекции без эксплойтов.
Открыть
Читать исследования
Каждая заметка публична в репозитории. Сообщения остаются сообщениями, пока их не подтвердит второй автомобиль.
Чего здесь нет.
Никакого кода эксплойта, строк инъекций, портов, методов доступа, названий производителей или инструментов, стороннего прошивки. Возможные новые уязвимости идут через
ответственное раскрытие
Матрица совместимости HU6
Сообщённые сборки и экраны, и что было измерено на каждом.
Двухфазная архитектура
Почему доступ и изменение для полного экрана — две отдельные проблемы.
USB-архитектура
Что известно, и что ещё остаётся открытым, об USB-соединении.
Сравнение с публичными проектами
Открытые проекты BMW и проекции, и где сравнение заканчивается.
Дорожная карта исследования
Порядок работ, от базовых измерений до повторения результата.
RemoteUI и конфигурация
Где, судя по всему, управляется раскладка проекции.
Поиск изменения для полного экрана
Тест только конфиг и метод офлайн-сравнения.
Измерение проекции
Как измерить покрытие, и сообщаемое отсутствие программного переключателя.
Архитектура экрана
Изображение телефона, зарезервированная область и физическая панель, разделённые.
Анализ состояния полного экрана
Что статус «полный экран» может и не может нам сказать.
Устойчивость и восстановление
Что фиксировать о перезапусках и восстановлении заводского состояния.
Сравнение двух статических анализов
Где два независимых офлайн-анализа совпадают, а где расходятся.
Наблюдения по образу прошивки
Что показал офлайн-разбор заголовков.
Встроенные ресурсы
Почему два больших ресурса нельзя связать с патчем полного экрана.
Опубликованные исследования безопасности MBUX: Kaspersky, Keen Lab и 13 CVE
Что Kaspersky и Keen Security Lab публично раскрыли о головном устройстве MBUX Mercedes-Benz первого поколения, и как это связано с полным экраном CarPlay и Android Auto на NTG6 / HU6. Только цитаты, без кода эксплойта.
исследование безопасности MBUX, головное устройство Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Опубликованные исследования безопасности
Только цитаты · без кода эксплойта
Что опубликовали исследователи безопасности
Две известные исследовательские команды изучили это поколение экранов Mercedes и опубликовали результаты. Эта страница объясняет, что они сказали и почему это важно здесь.
Простыми словами
Kaspersky и Keen Security Lab искали слабые места в системе MBUX первого поколения, к которому относится NTG6. Они нашли несколько, сообщили Mercedes-Benz, а затем опубликовали отчёты. Отчёт Kaspersky благодарит Mercedes-Benz за быструю реакцию на всё найденное.
Эти отчёты объясняют, почему настройки экрана автомобиля вообще доступны. Они не объясняют, как сделать CarPlay или Android Auto на весь экран. Это отдельный вопрос, и именно над ним работает этот проект.
Что было раскрыто
Kaspersky, 2025
Описывает платы головного устройства, его систему на Linux, внутреннюю сеть, диагностику, обмен сообщениями между службами и импорт/экспорт данных по USB. Команда тестировала на реальном автомобиле и на собственном стенде, присвоив 13 CVE-идентификаторов.
Читать отчёт на Securelist
Keen Security Lab (Tencent)
Более раннее исследование той же платформы. Kaspersky рекомендует его как отправную точку для понимания архитектуры MBUX.
Читать whitepaper (PDF)
Две записи, важные здесь
Уязвимость внедрения команд в службе мониторинга головного устройства. Сообщения участников называют её путём входа в Linux-систему экрана.
Широко известная уязвимость в Polkit, стандартном компоненте Linux. Kaspersky сообщает, что на головном устройстве использовалась устаревшая версия, что могло позволить обычной учётной записи получить права администратора. Она старше 13 идентификаторов ниже и отделена от них.
Публичная запись CVE
13 CVE-идентификаторов из отчёта Kaspersky
Почему это только «Слой A»
Слой A — это доступ: возможность добраться до настроек. Слой B — это само изменение для полного экрана: что должно измениться, чтобы изображение заполнило экран. Опубликованное исследование охватывает только Слой A. Знание о нём не даёт более широкой картинки.
Доступ также может быть закрыт на более новом ПО. В сообщениях всегда нужно указывать точную сборку, и никто не должен считать, что уязвимость всё ещё присутствует.
Все ссылки
Что этот проект с этим делает.
Он цитирует публичные CVE-идентификаторы и оригинальные отчёты.
Он не публикует код эксплойта или шаги доступа и не будет этого делать.
Если вы нашли что-то новое, используйте
Статус в реальном времени — открытый полный экран CarPlay и Android Auto на NTG6 / HU6
Статус в реальном времени открытых усилий по включению нативного полного экрана Apple CarPlay и Android Auto на Mercedes NTG6 / HU6: что сделано, чего не хватает, и единственный результат, которого ждёт проект.
статус полного экрана NTG6, прогресс CarPlay HU6, статус открытого полного экрана Android Auto, дорожная карта, чего не хватает
Где сейчас находится исследование
Загрузка текущего статуса…
Обновлено
Прогресс по направлениям
Что у нас есть
Чего не хватает
Единственное, что разблокирует всё
Одно-единственное измерение, основанное только на фактах, с реального автомобиля NTG6 — расширяет ли обратимое изменение конфигурации проекцию на вашей сборке? Этот ответ превращает открытый вопрос в открытое решение.
Отправить замер
Как тестировать
Хотите подробности?
Читать заметки исследования
Механизм задокументирован. Ожидается проверенный результат «только конфиг» с реального автомобиля.
Составление карты полей конфигурации проекции
Документирование двухфазной архитектуры (доступ vs изменение)
Публикация офлайн-инструментов анализа
Цитирование прежних публичных исследований безопасности и CVE
Подтверждённый полный экран «только конфиг» на известной сборке
Отредактированный бинарный diff изменения для полного экрана
Подтверждённые поля конфигурации проекции CarPlay
Открыто лицензированный, воспроизводимый метод для обеих платформ
Первое измеренное значение: заводское окно CarPlay 1280×708 на панели 1920×720 (сборка 081, 12,3″), одно сообщение
Сообщённые значения Android Auto (ширина 1280→1920, плотность 360→240, actualDensity 300→200, соотношение 1.5→1.0)
Двухфазная модель: доступ (Слой A) vs изменение для полного экрана (Слой B)
Офлайн-инструменты: fullscreen_config.py, viewport.py, remoteui_diff.py
Процитированы прежние исследования: Kaspersky/Securelist, Keen Lab, 13 CVE, включая CVE-2023-34404 + Polkit CVE-2021-4034
Задокументирован альтернативный путь без эксплойтов (внешнее устройство проекции)
Структурированная форма отчёта об измерении для данных сообщества
Подтверждённый результат «только конфиг» на названной сборке (расширяет ли это только сама конфигурация?)
Отредактированная сводка бинарного diff, точно показывающая, что меняет патч полного экрана
Подтверждение полей конфигурации и разрешений CarPlay
Данные о совместимости по сборкам (какие сборки принимают изменение)
Готово
В процессе
Открыто
"""
_Q["nl"] = """
Hoe volledig scherm CarPlay & Android Auto mogelijk zou kunnen worden gemaakt op NTG6 — en de tools die daarvoor nodig zijn
Hoe native volledig-scherm-projectie op Mercedes NTG6 / HU6 zou kunnen werken: de twee lagen (toegang en de volledig-scherm-wijziging), de omkeerbare alleen-config-test, de offline binaire diff, en de exacte open-source tools die daarvoor nodig zijn.
hoe CarPlay volledig scherm NTG6, Android Auto volledig scherm tools, RemoteUI, binaire diff, alleen-config-test, MBUX HU6 methode, open source
Methode · referentieniveau
Hoe het zou kunnen worden gedaan — en welke tools daarvoor nodig zijn
Volledig scherm op NTG6 / HU6 bestaat uit twee aparte lagen. Ze gescheiden houden is wat een open, legale, reproduceerbare weg mogelijk maakt.
Liever gewone taal?
Lees dit in plaats daarvan
Laag A — Toegang
Schrijftoegang tot de projectieconfiguratie op de head-unit. Berust op reeds gepubliceerde kwetsbaarheden en kan gesloten zijn op nieuwere builds. Alleen op referentieniveau gedocumenteerd — geen exploit, payload of toegangsmethode.
Wat onderzoekers hebben gepubliceerd
Laag B — De volledig-scherm-wijziging
De eigenlijke wijziging: projectieconfiguratiewaarden en, op sommige builds, een kleine binaire patch voor het UI-renderingonderdeel. Dit is het deel dat het waard is om openlijk te documenteren.
De methode, stap voor stap
Bevestig uw head-unit
Lees het API-niveau / de softwarebuild en de schermgrootte af. Volledig scherm hangt af van de build.
Alleen-config-test (omkeerbaar)
Verander op een eigen eenheid de projectieconfiguratie (breedte 1280→1920, dichtheid, aspect) en kijk.
Lokaliseer indien nodig de binaire wijziging
Vergelijk offline het originele en het aangepaste UI-renderingonderdeel van dezelfde build om precies te vinden wat er is veranderd.
Meld een geredigeerd resultaat
Publiceer de build-id, de configuratiewaarden en een geredigeerde diff-samenvatting — nooit het binary bestand, de exploit of de toegangsmethode.
Benodigde tools
Bewust minimaal. De open-source tools zijn offline en analytisch — ze beschrijven een wijziging, ze voeren geen toegang uit en flashen niets.
Een eigen Mercedes met NTG6 / HU6
De enige hardware-eis.
Een manier om de projectieconfiguratie op uw eigen eenheid te lezen/bewerken
Zodat de omkeerbare alleen-config-test geprobeerd kan worden. Deze site biedt geen toegangsmethoden.
Genereert en controleert de projectiewaarden voor elk schermformaat.
Berekent projectiedekking / letterboxing.
Offline diff om de wijziging te lokaliseren; levert een geredigeerde samenvatting.
Eerder publiek onderzoek
Reeds openbaar gemaakt MBUX-veiligheidsonderzoek en CVE's, plus exploitvrije projectieprojecten.
Openen
Lees het onderzoek
Elke notitie is openbaar in de repository. Meldingen blijven meldingen totdat een tweede auto ze bevestigt.
Wat hier niet in zit.
Geen exploitcode, injectiestrings, poorten, toegangsmethoden, leveranciers- of toolnamen, noch firmware van derden. Mogelijke nieuwe kwetsbaarheden lopen via
verantwoorde openbaarmaking
HU6-compatibiliteitsmatrix
Gemelde builds en schermen, en wat op elk is gemeten.
Architectuur in twee fasen
Waarom toegang en de volledig-scherm-wijziging twee aparte problemen zijn.
USB-architectuur
Wat bekend is, en wat nog open staat, over de USB-verbinding.
Publieke projecten vergeleken
Open BMW- en projectieprojecten, en waar de vergelijking ophoudt.
Onderzoeksroutekaart
De volgorde van het werk, van baseline-metingen tot replicatie.
RemoteUI en configuratie
Waar de projectielay-out lijkt te worden aangestuurd.
De volledig-scherm-wijziging vinden
De alleen-config-test en de offline-vergelijkingsmethode.
Projectie meten
Hoe u de dekking meet, en het gemelde ontbreken van een software-schakelaar.
Schermarchitectuur
Telefoonbeeld, gereserveerd gebied en fysiek paneel, gescheiden gehouden.
Analyse van de volledig-scherm-status
Wat een “volledig scherm”-status ons wel en niet kan vertellen.
Persistentie en herstel
Wat vast te leggen over herstarts en het herstellen van de fabrieksstatus.
Twee statische analyses vergeleken
Waar twee onafhankelijke offline-analyses overeenkomen en verschillen.
Waarnemingen aan het firmware-image
Wat een offline header-analyse liet zien.
Ingesloten bronnen
Waarom twee grote bronnen niet aan een volledig-scherm-patch kunnen worden gekoppeld.
Gepubliceerd MBUX-veiligheidsonderzoek: Kaspersky, Keen Lab en de 13 CVE's
Wat Kaspersky en Keen Security Lab openbaar hebben gemaakt over de eerstegeneratie Mercedes-Benz MBUX-head-unit, en hoe dat zich verhoudt tot volledig scherm voor CarPlay en Android Auto op NTG6 / HU6. Alleen citaten, geen exploitcode.
MBUX veiligheidsonderzoek, Kaspersky Mercedes head-unit, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Gepubliceerd veiligheidsonderzoek
Alleen citaten · geen exploitcode
Wat veiligheidsonderzoekers hebben gepubliceerd
Twee bekende onderzoeksteams bestudeerden deze generatie Mercedes-schermen en publiceerden hun bevindingen. Deze pagina legt uit wat ze zeiden en waarom dat hier belangrijk is.
In gewone taal
Kaspersky en Keen Security Lab zochten naar zwakke plekken in het eerstegeneratie-MBUX-systeem, waartoe NTG6 behoort. Ze vonden er enkele, meldden dit aan Mercedes-Benz, en publiceerden daarna rapporten. Het rapport van Kaspersky bedankt Mercedes-Benz voor de snelle afhandeling van alles wat gevonden werd.
Die rapporten leggen uit waarom de scherminstellingen van de auto überhaupt bereikbaar zijn. Ze leggen niet uit hoe je CarPlay of Android Auto op volledig scherm zet. Dat is een aparte vraag, en het is precies waar dit project aan werkt.
Wat werd onthuld
Kaspersky, 2025
Beschrijft de platen van de head-unit, het Linux-systeem, het interne netwerk, diagnostiek, berichtenverkeer tussen diensten en USB-gegevensimport en -export. Het team testte op een echte auto en op een eigen testopstelling, en kende 13 CVE-id's toe.
Lees het rapport op Securelist
Keen Security Lab (Tencent)
Eerder onderzoek naar hetzelfde platform. Kaspersky beveelt het aan als startpunt om de architectuur van MBUX te begrijpen.
Lees de whitepaper (PDF)
De twee items die hier van belang zijn
Een command-injection-zwakte in een bewakingsdienst op de head-unit. Meldingen van bijdragers noemen dit als de weg naar binnen in het Linux-systeem van het scherm.
Een alom bekende fout in Polkit, een standaard Linux-onderdeel. Kaspersky meldt dat de head-unit een verouderde versie gebruikte, waardoor een gewoon account beheerdersrechten kon krijgen. Dit is ouder dan, en los van, de 13 id's hieronder.
Openbare CVE-vermelding
De 13 CVE-id's uit het rapport van Kaspersky
Waarom dit slechts “Laag A” is
Laag A is toegang: de instellingen überhaupt kunnen bereiken. Laag B is de volledig-scherm-wijziging zelf: wat anders moet zijn zodat het beeld het scherm vult. Het gepubliceerde onderzoek dekt alleen Laag A. Dit weten levert nog geen breder beeld op.
Toegang kan ook gesloten zijn op nieuwere software. Meldingen moeten altijd de exacte build vermelden, en niemand moet aannemen dat een zwakte nog aanwezig is.
Alle verwijzingen
Wat dit project ermee doet.
Het verwijst naar openbare CVE-id's en de oorspronkelijke rapporten.
Het publiceert geen exploitcode of toegangsstappen, en zal dat ook niet doen.
Gebruik bij nieuwe bevindingen de
Live status — Open-source volledig scherm CarPlay & Android Auto op NTG6 / HU6
Live status van de open-source inspanning om native volledig scherm voor Apple CarPlay en Android Auto op Mercedes NTG6 / HU6 mogelijk te maken: wat af is, wat ontbreekt, en het ene resultaat waarop het project wacht.
status volledig scherm NTG6, voortgang CarPlay HU6, status open source volledig scherm Android Auto, routekaart, wat ontbreekt
Waar het onderzoek nu staat
Huidige status laden…
Laatst bijgewerkt
Voortgang per spoor
Wat we hebben
Wat ontbreekt
Het ene ding dat alles ontgrendelt
Eén op feiten gebaseerde meting van een echte NTG6-auto — verbreedt een omkeerbare configuratiewijziging de projectie op uw build? Dat antwoord maakt van een open vraag een open oplossing.
Dien een meting in
Hoe te testen
Details gewenst?
Lees de onderzoeksnotities
Mechanisme gedocumenteerd. Wacht op een geverifieerd alleen-config-resultaat van een echte auto.
De projectieconfiguratievelden in kaart brengen
De architectuur in twee fasen documenteren (toegang vs wijziging)
Offline analysetools publiceren
Eerder publiek veiligheidsonderzoek & CVE's citeren
Bevestigd alleen-config volledig scherm op een bekende build
Geredigeerde binaire diff van de volledig-scherm-wijziging
Bevestigde CarPlay-projectievelden
Openlijk gelicentieerde, reproduceerbare methode voor beide platforms
Eerste gemeten baseline: fabrieks-CarPlay-venster 1280×708 op een 1920×720-paneel (build 081, 12,3″), één melding
Gemelde Android Auto-waarden (breedte 1280→1920, dichtheid 360→240, actualDensity 300→200, aspect 1.5→1.0)
Model in twee fasen: toegang (Laag A) vs de volledig-scherm-wijziging (Laag B)
Offline tools: fullscreen_config.py, viewport.py, remoteui_diff.py
Eerder onderzoek geciteerd: Kaspersky/Securelist, Keen Lab, 13 CVE's incl. CVE-2023-34404 + Polkit CVE-2021-4034
Exploitvrije alternatieve route gedocumenteerd (extern projectieapparaat)
Gestructureerd meetrapportformulier voor community-data
Een bevestigd alleen-config-resultaat op een genoemde build (verbreedt config alleen het al?)
Een geredigeerde binaire-diff-samenvatting die precies toont wat de volledig-scherm-patch verandert
Bevestiging van de CarPlay-configuratievelden en -resoluties
Compatibiliteitsgegevens per build (welke builds de wijziging accepteren)
Klaar
Bezig
Open
"""
_Q["pl"] = """
Jak można by włączyć pełny ekran CarPlay i Android Auto na NTG6 — i jakie narzędzia są do tego potrzebne
Jak mogłaby działać natywna projekcja na pełnym ekranie na Mercedes NTG6 / HU6: dwie warstwy (dostęp i zmiana pełnoekranowa), odwracalny test tylko-konfig, offline’owy diff binarny i dokładne narzędzia open source, które są do tego potrzebne.
jak zrobić CarPlay pełny ekran NTG6, narzędzia Android Auto pełny ekran, RemoteUI, diff binarny, test tylko-konfig, metoda MBUX HU6, open source
Metoda · poziom referencyjny
Jak można by to zrobić — i jakie narzędzia są potrzebne
Pełny ekran na NTG6 / HU6 ma dwie osobne warstwy. To właśnie ich rozdzielenie umożliwia otwartą, legalną i powtarzalną ścieżkę.
Wolisz prosty język?
Przeczytaj to zamiast
Warstwa A — Dostęp
Dostęp do zapisu do konfiguracji projekcji na jednostce. Opiera się na już opublikowanych podatnościach i może być zamknięty na nowszych buildach. Udokumentowane wyłącznie na poziomie referencyjnym — bez exploitu, ładunku czy metody dostępu.
Co opublikowali badacze
Warstwa B — Zmiana pełnoekranowa
Sama zmiana: wartości konfiguracji projekcji oraz, na niektórych buildach, mała binarna łatka do komponentu renderowania UI. To ta część warta otwartego udokumentowania.
Metoda krok po kroku
Potwierdź swoją jednostkę
Odczytaj poziom API / build oprogramowania i rozmiar ekranu. Pełny ekran zależy od builda.
Test tylko-konfig (odwracalny)
Na jednostce, którą posiadasz, zmień konfigurację projekcji (szerokość 1280→1920, gęstość, proporcje) i obserwuj.
Jeśli trzeba, zlokalizuj zmianę binarną
Porównaj offline oryginalny i zmodyfikowany komponent renderowania UI z tego samego builda, aby dokładnie znaleźć, co się zmieniło.
Zgłoś zredagowany wynik
Opublikuj id builda, wartości konfiguracji i zredagowane podsumowanie diff — nigdy binarkę, exploit ani metodę dostępu.
Potrzebne narzędzia
Celowo minimalne. Narzędzia open source działają offline i są analityczne — opisują zmianę, nie wykonują dostępu ani niczego nie flashują.
Własny Mercedes z NTG6 / HU6
Jedyny wymóg sprzętowy.
Sposób na odczyt/edycję konfiguracji projekcji na własnej jednostce
Aby można było wypróbować odwracalny test tylko-konfig. Ta strona nie dostarcza metod dostępu.
Generuje i sprawdza wartości projekcji dla dowolnego rozmiaru ekranu.
Oblicza pokrycie projekcji / letterboxing.
Offline’owy diff do zlokalizowania zmiany; tworzy zredagowane podsumowanie.
Wcześniejsze badania publiczne
Już ujawnione badania bezpieczeństwa MBUX i CVE, plus projekty projekcji bez exploitów.
Otwórz
Przeczytaj badania
Każda notatka jest publiczna w repozytorium. Zgłoszenia pozostają zgłoszeniami, dopóki nie potwierdzi ich drugi samochód.
Czego tu nie ma.
Żadnego kodu exploita, ciągów injection, portów, metod dostępu, nazw producentów ani narzędzi, ani firmware'u firm trzecich. Ewentualne nowe podatności trafiają przez
odpowiedzialne ujawnienie
Macierz zgodności HU6
Zgłoszone buildy i ekrany oraz to, co zmierzono na każdym z nich.
Architektura dwufazowa
Dlaczego dostęp i zmiana pełnoekranowa to dwa osobne problemy.
Architektura USB
Co wiadomo, a co wciąż jest otwarte, w sprawie połączenia USB.
Porównanie z publicznymi projektami
Otwarte projekty BMW i projekcyjne, i gdzie kończy się porównanie.
Mapa drogowa badań
Kolejność prac, od pomiarów bazowych po replikację.
RemoteUI i konfiguracja
Gdzie najwyraźniej jest sterowany układ projekcji.
Znalezienie zmiany pełnoekranowej
Test tylko-konfig i metoda porównania offline.
Pomiar projekcji
Jak zmierzyć pokrycie i zgłaszany brak przełącznika programowego.
Architektura wyświetlacza
Obraz telefonu, zarezerwowany obszar i fizyczny panel, trzymane osobno.
Analiza stanu pełnoekranowego
Co status „pełny ekran” może, a czego nie może nam powiedzieć.
Trwałość i przywracanie
Co odnotować w sprawie restartów i przywracania stanu fabrycznego.
Porównanie dwóch statycznych analiz
Gdzie dwie niezależne analizy offline się zgadzają, a gdzie różnią.
Obserwacje obrazu firmware
Co pokazał offline’owy przegląd nagłówków.
Zasoby wbudowane
Dlaczego dwóch dużych zasobów nie można powiązać z łatką pełnoekranową.
Opublikowane badania bezpieczeństwa MBUX: Kaspersky, Keen Lab i 13 CVE
Co Kaspersky i Keen Security Lab publicznie ujawnili na temat jednostki MBUX Mercedes-Benz pierwszej generacji i jak to się ma do pełnego ekranu CarPlay i Android Auto na NTG6 / HU6. Wyłącznie cytaty, bez kodu exploita.
badania bezpieczeństwa MBUX, jednostka Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Opublikowane badania bezpieczeństwa
Wyłącznie cytaty · bez kodu exploita
Co opublikowali badacze bezpieczeństwa
Dwa znane zespoły badawcze przeanalizowały tę generację wyświetlaczy Mercedesa i opublikowały swoje ustalenia. Ta strona wyjaśnia, co powiedzieli i dlaczego ma to tu znaczenie.
Prostymi słowami
Kaspersky i Keen Security Lab szukali słabych punktów w systemie MBUX pierwszej generacji, do którego należy NTG6. Znaleźli kilka, poinformowali Mercedes-Benz, a następnie opublikowali raporty. Raport Kaspersky dziękuje Mercedes-Benz za szybkie zajęcie się wszystkim, co znaleziono.
Te raporty wyjaśniają, dlaczego ustawienia ekranu samochodu w ogóle są osiągalne. Nie wyjaśniają, jak przełączyć CarPlay czy Android Auto na pełny ekran. To osobne pytanie, i właśnie nad nim pracuje ten projekt.
Co ujawniono
Kaspersky, 2025
Opisuje płyty jednostki, jej system Linux, sieć wewnętrzną, diagnostykę, komunikację między usługami oraz import/eksport danych przez USB. Zespół testował na prawdziwym samochodzie i na własnym stanowisku testowym, przypisując 13 identyfikatorów CVE.
Przeczytaj raport na Securelist
Keen Security Lab (Tencent)
Wcześniejsze badania tej samej platformy. Kaspersky poleca je jako punkt wyjścia do zrozumienia architektury MBUX.
Przeczytaj whitepaper (PDF)
Dwa wpisy, które mają tu znaczenie
Słabość typu command injection w usłudze monitorującej na jednostce. Zgłoszenia współtwórców wskazują ją jako drogę wejścia do systemu Linux ekranu.
Szeroko znana luka w Polkit, standardowym komponencie Linuksa. Kaspersky zgłasza, że jednostka używała przestarzałej wersji, co mogło pozwolić zwykłemu kontu uzyskać uprawnienia administratora. Jest starsza niż 13 identyfikatorów poniżej i od nich odrębna.
Publiczny wpis CVE
13 identyfikatorów CVE z raportu Kaspersky
Dlaczego to tylko „Warstwa A”
Warstwa A to dostęp: możliwość dotarcia do ustawień. Warstwa B to sama zmiana pełnoekranowa: co musi być inne, aby obraz wypełnił ekran. Opublikowane badania obejmują tylko Warstwę A. Jej znajomość nie daje szerszego obrazu.
Dostęp może też być zamknięty w nowszym oprogramowaniu. Zgłoszenia powinny zawsze podawać dokładny build, a nikt nie powinien zakładać, że luka wciąż istnieje.
Wszystkie odniesienia
Co ten projekt z tym robi.
Cytuje publiczne identyfikatory CVE i oryginalne raporty.
Nie publikuje kodu exploita ani kroków dostępu i nigdy tego nie zrobi.
Jeśli znajdziesz coś nowego, skorzystaj z
Status na żywo — otwarty pełny ekran CarPlay i Android Auto na NTG6 / HU6
Status na żywo działań open source zmierzających do włączenia natywnego pełnego ekranu Apple CarPlay i Android Auto na Mercedes NTG6 / HU6: co jest zrobione, czego brakuje i jaki jeden wynik jest oczekiwany przez projekt.
status pełny ekran NTG6, postęp CarPlay HU6, status open source pełny ekran Android Auto, mapa drogowa, czego brakuje
Gdzie teraz jest badanie
Ładowanie bieżącego statusu…
Ostatnia aktualizacja
Postęp wg obszaru
Co mamy
Czego brakuje
Jedyna rzecz, która odblokowuje wszystko
Pojedynczy, oparty wyłącznie na faktach pomiar z prawdziwego samochodu NTG6 — czy odwracalna zmiana konfiguracji poszerza projekcję na Twoim buildzie? Ta odpowiedź zamienia otwarte pytanie w otwarte rozwiązanie.
Zgłoś pomiar
Jak testować
Chcesz szczegółów?
Przeczytaj notatki badawcze
Mechanizm udokumentowany. Czeka na zweryfikowany wynik tylko-konfig z prawdziwego samochodu.
Mapowanie pól konfiguracji projekcji
Dokumentowanie architektury dwufazowej (dostęp vs zmiana)
Publikowanie narzędzi analizy offline
Cytowanie wcześniejszych publicznych badań bezpieczeństwa i CVE
Potwierdzony pełny ekran tylko-konfig na znanym buildzie
Zredagowany diff binarny zmiany pełnoekranowej
Potwierdzone pola konfiguracji CarPlay
Otwarcie licencjonowana, powtarzalna metoda dla obu platform
Pierwszy zmierzony punkt odniesienia: fabryczne okno CarPlay 1280×708 na panelu 1920×720 (build 081, 12,3″), jedno zgłoszenie
Zgłoszone wartości Android Auto (szerokość 1280→1920, gęstość 360→240, actualDensity 300→200, proporcje 1.5→1.0)
Model dwufazowy: dostęp (Warstwa A) vs zmiana pełnoekranowa (Warstwa B)
Narzędzia offline: fullscreen_config.py, viewport.py, remoteui_diff.py
Zacytowane wcześniejsze badania: Kaspersky/Securelist, Keen Lab, 13 CVE, w tym CVE-2023-34404 + Polkit CVE-2021-4034
Udokumentowana alternatywna droga bez exploitów (zewnętrzne urządzenie projekcyjne)
Ustrukturyzowany formularz raportu pomiarowego dla danych społeczności
Potwierdzony wynik tylko-konfig na nazwanym buildzie (czy sama konfiguracja go poszerza?)
Zredagowane podsumowanie diff binarnego pokazujące dokładnie, co zmienia łatka pełnoekranowa
Potwierdzenie pól konfiguracji i rozdzielczości CarPlay
Dane o zgodności wg builda (które buildy akceptują zmianę)
Gotowe
W toku
Otwarte
"""
_Q["pt"] = """
Como o CarPlay e o Android Auto em ecrã inteiro poderiam ser ativados no NTG6 — e as ferramentas necessárias
Como a projeção nativa em ecrã inteiro no Mercedes NTG6 / HU6 poderia funcionar: as duas camadas (acesso e a alteração para ecrã inteiro), o teste reversível só-config, o diff binário offline, e as ferramentas open-source exatas necessárias.
como pôr o CarPlay em ecrã inteiro NTG6, ferramentas Android Auto ecrã inteiro, RemoteUI, diff binário, teste só-config, método MBUX HU6, open source
Método · nível de referência
Como poderia ser feito — e que ferramentas são necessárias
O ecrã inteiro no NTG6 / HU6 tem duas camadas separadas. Mantê-las separadas é o que torna possível um caminho aberto, legal e reproduzível.
Prefere linguagem simples?
Leia isto em vez disso
Camada A — Acesso
Acesso de escrita à configuração de projeção na unidade. Assenta em vulnerabilidades já publicadas e pode estar fechado em builds mais recentes. Documentado apenas a nível de referência — sem exploit, payload ou método de acesso.
O que os investigadores publicaram
Camada B — A alteração para ecrã inteiro
A alteração propriamente dita: os valores de configuração de projeção e, em alguns builds, um pequeno patch binário ao componente de renderização da UI. É esta a parte que vale a pena documentar abertamente.
O método, passo a passo
Confirme a sua unidade
Leia o nível de API / build de software e o tamanho do ecrã. O ecrã inteiro depende do build.
Teste só-config (reversível)
Numa unidade que lhe pertence, altere a configuração de projeção (largura 1280→1920, densidade, proporção) e observe.
Se necessário, localize a alteração binária
Compare offline o componente de renderização da UI original e o modificado do mesmo build para encontrar exatamente o que mudou.
Reporte um resultado editado
Publique o id do build, os valores de configuração e um resumo de diff editado — nunca o binário, o exploit ou o método de acesso.
Ferramentas necessárias
Deliberadamente mínimas. As ferramentas open-source são offline e analíticas — descrevem uma alteração, não realizam acesso nem fazem flash a nada.
Um Mercedes com NTG6 / HU6 que lhe pertence
O único requisito de hardware.
Uma forma de ler/editar a configuração de projeção na sua própria unidade
Para que o teste reversível só-config possa ser experimentado. Este site não fornece métodos de acesso.
Gera e verifica os valores de projeção para qualquer tamanho de ecrã.
Calcula a cobertura de projeção / o letterboxing.
Diff offline para localizar a alteração; produz um resumo editado.
Investigação pública anterior
Investigação de segurança MBUX e CVEs já divulgadas, mais projetos de projeção sem exploits.
Abrir
Ler a investigação
Cada nota é pública no repositório. Os relatos mantêm-se relatos até que um segundo carro os confirme.
O que não está aqui incluído.
Sem código de exploit, strings de injeção, portas, métodos de acesso, nomes de fornecedores ou ferramentas, nem firmware de terceiros. Eventuais novas vulnerabilidades passam pela
divulgação responsável
Matriz de compatibilidade HU6
Builds e ecrãs reportados, e o que foi medido em cada um.
Arquitetura em duas fases
Porque é que o acesso e a alteração para ecrã inteiro são dois problemas separados.
Arquitetura USB
O que se sabe, e o que ainda está em aberto, sobre a ligação USB.
Comparação com projetos públicos
Projetos BMW e de projeção abertos, e onde a comparação termina.
Roteiro de investigação
A ordem do trabalho, desde medições de base até à replicação.
RemoteUI e configuração
Onde parece estar controlado o layout de projeção.
Encontrar a alteração para ecrã inteiro
O teste só-config e o método de comparação offline.
Medir a projeção
Como medir a cobertura, e a ausência reportada de um interruptor de software.
Arquitetura do ecrã
Imagem do telefone, área reservada e painel físico, mantidos separados.
Análise do estado de ecrã inteiro
O que um estado «ecrã inteiro» pode e não pode dizer-nos.
Persistência e recuperação
O que registar sobre reinícios e a restauração do estado de fábrica.
Comparação de duas análises estáticas
Onde duas análises offline independentes concordam e onde divergem.
Observações da imagem de firmware
O que mostrou uma análise offline do cabeçalho.
Recursos incorporados
Porque é que dois recursos grandes não podem ser associados a um patch de ecrã inteiro.
Investigação de segurança MBUX publicada: Kaspersky, Keen Lab e os 13 CVE
O que a Kaspersky e a Keen Security Lab divulgaram publicamente sobre a unidade MBUX Mercedes-Benz de primeira geração, e como isso se relaciona com o ecrã inteiro do CarPlay e Android Auto no NTG6 / HU6. Apenas citações, sem código de exploit.
investigação de segurança MBUX, unidade Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Investigação de segurança publicada
Apenas citações · sem código de exploit
O que os investigadores de segurança publicaram
Duas equipas de investigação reconhecidas estudaram esta geração de ecrãs Mercedes e publicaram os seus resultados. Esta página explica o que disseram e porque é que isso importa aqui.
Em linguagem simples
A Kaspersky e a Keen Security Lab procuraram pontos fracos no sistema MBUX de primeira geração, ao qual pertence o NTG6. Encontraram alguns, comunicaram à Mercedes-Benz, e depois publicaram relatórios. O relatório da Kaspersky agradece à Mercedes-Benz pela forma rápida como tratou tudo o que foi encontrado.
Esses relatórios explicam porque é que as definições do ecrã do carro são sequer acessíveis. Não explicam como pôr o CarPlay ou o Android Auto em ecrã inteiro. Essa é uma questão separada, e é nela que este projeto trabalha.
O que foi divulgado
Kaspersky, 2025
Descreve as placas da unidade, o seu sistema Linux, a rede interna, o diagnóstico, as mensagens entre serviços e a importação/exportação de dados por USB. A equipa testou num carro real e no seu próprio banco de testes, e atribuiu 13 IDs CVE.
Ler o relatório na Securelist
Keen Security Lab (Tencent)
Investigação anterior sobre a mesma plataforma. A Kaspersky recomenda-a como ponto de partida para compreender a arquitetura do MBUX.
Ler o whitepaper (PDF)
As duas entradas que importam aqui
Uma falha de injeção de comandos num serviço de monitorização da unidade. Relatos de colaboradores apontam-na como a via de entrada no sistema Linux do ecrã.
Uma falha amplamente conhecida no Polkit, um componente Linux padrão. A Kaspersky relata que a unidade usava uma versão desatualizada, o que poderia permitir que uma conta comum obtivesse privilégios de administrador. É anterior aos 13 IDs abaixo, e separada deles.
Entrada CVE pública
Os 13 IDs CVE no relatório da Kaspersky
Porque é que isto é apenas a «Camada A»
A Camada A é o acesso: conseguir chegar às definições. A Camada B é a própria alteração para ecrã inteiro: o que tem de ser diferente para a imagem preencher o ecrã. A investigação publicada cobre apenas a Camada A. Conhecê-la não produz uma imagem mais larga.
O acesso também pode estar fechado em software mais recente. Os relatos devem sempre indicar o build exato, e ninguém deve presumir que uma falha ainda está presente.
Todas as referências
O que este projeto faz com isto.
Cita IDs CVE públicos e os relatórios originais.
Não publica código de exploit nem passos de acesso, e não o fará.
Se encontrar algo novo, use a
Estado em direto — Ecrã inteiro open-source CarPlay e Android Auto no NTG6 / HU6
Estado em direto do esforço open-source para ativar o ecrã inteiro nativo do Apple CarPlay e Android Auto no Mercedes NTG6 / HU6: o que está feito, o que falta, e o único resultado que o projeto está à espera.
estado ecrã inteiro NTG6, progresso CarPlay HU6, estado open source ecrã inteiro Android Auto, roteiro, o que falta
Onde está agora a investigação
A carregar o estado atual…
Última atualização
Progresso por área
O que temos
O que falta
A única coisa que desbloqueia tudo
Uma única medição baseada só em factos, de um carro NTG6 real — uma alteração de configuração reversível alarga a projeção no seu build? Essa resposta transforma uma questão em aberto numa solução aberta.
Enviar uma medição
Como testar
Quer os detalhes?
Ler as notas de investigação
Mecanismo documentado. À espera de um resultado só-config verificado de um carro real.
Mapear os campos de configuração de projeção
Documentar a arquitetura em duas fases (acesso vs alteração)
Publicar ferramentas de análise offline
Citar investigação de segurança e CVEs públicas anteriores
Ecrã inteiro só-config confirmado num build conhecido
Diff binário editado da alteração para ecrã inteiro
Campos de configuração do CarPlay confirmados
Método reprodutível e com licença aberta para ambas as plataformas
Primeira medição de base: janela de CarPlay de fábrica 1280×708 num painel 1920×720 (build 081, 12,3″), um relato
Valores de Android Auto reportados (largura 1280→1920, densidade 360→240, actualDensity 300→200, proporção 1.5→1.0)
Modelo em duas fases: acesso (Camada A) vs a alteração para ecrã inteiro (Camada B)
Ferramentas offline: fullscreen_config.py, viewport.py, remoteui_diff.py
Investigação anterior citada: Kaspersky/Securelist, Keen Lab, 13 CVE incl. CVE-2023-34404 + Polkit CVE-2021-4034
Via alternativa sem exploits documentada (dispositivo de projeção externo)
Formulário estruturado de relatório de medição para dados da comunidade
Um resultado só-config confirmado num build nomeado (a config por si só alarga-o?)
Um resumo de diff binário editado que mostra exatamente o que o patch de ecrã inteiro altera
Confirmação dos campos de configuração e resoluções do CarPlay
Dados de compatibilidade por build (que builds aceitam a alteração)
Concluído
Em curso
Em aberto
"""
_Q["tr"] = """
NTG6'da Tam Ekran CarPlay ve Android Auto Nasıl Etkinleştirilebilir — ve Gereken Araçlar
Mercedes NTG6 / HU6 üzerinde yerel tam ekran projeksiyonun nasıl çalışabileceği: iki katman (erişim ve tam ekran değişikliği), geri alınabilir yalnızca-yapılandırma testi, çevrimdışı ikili fark ve gereken kesin açık kaynak araçlar.
NTG6'da CarPlay nasıl tam ekran yapılır, Android Auto tam ekran araçları, RemoteUI, ikili fark, yalnızca-yapılandırma testi, MBUX HU6 yöntemi, açık kaynak
Yöntem · referans düzeyi
Nasıl yapılabilir — ve hangi araçlar gerekir
NTG6 / HU6'da tam ekranın iki ayrı katmanı var. Bunları ayrı tutmak, açık, yasal, tekrarlanabilir bir yolu mümkün kılan şey.
Sade dil mi tercih edersiniz?
Bunun yerine bunu okuyun
Katman A — Erişim
Ünitedeki projeksiyon yapılandırmasına yazma erişimi. Zaten yayınlanmış güvenlik açıklarına dayanır ve daha yeni derlemelerde kapatılmış olabilir. Yalnızca referans düzeyinde belgelenmiştir — exploit, yük veya erişim yöntemi yok.
Araştırmacıların yayınladıkları
Katman B — Tam ekran değişikliği
Asıl değişiklik: projeksiyon yapılandırma değerleri ve bazı derlemelerde UI işleme bileşenine küçük bir ikili yama. Açıkça belgelenmeye değer olan kısım bu.
Yöntem, adım adım
Ünitenizi doğrulayın
API seviyesini / yazılım derlemesini ve ekran boyutunu okuyun. Tam ekran derlemeye bağlıdır.
Yalnızca-yapılandırma testi (geri alınabilir)
Sahip olduğunuz bir ünitede projeksiyon yapılandırmasını değiştirin (genişlik 1280→1920, yoğunluk, en-boy) ve bakın.
Gerekirse ikili değişikliği bulun
Tam olarak neyin değiştiğini bulmak için aynı derlemenin orijinal ve değiştirilmiş UI işleme bileşenini çevrimdışı karşılaştırın.
Düzenlenmiş bir sonuç bildirin
Derleme kimliğini, yapılandırma değerlerini ve düzenlenmiş bir fark özetini yayınlayın — ikiliyi, exploit'i veya erişim yöntemini asla.
Gereken araçlar
Bilinçli olarak minimal. Açık kaynak araçlar çevrimdışı ve analitiktir — bir değişikliği tarif ederler, erişim yapmaz ve hiçbir şeyi flaşlamazlar.
Sahip olduğunuz NTG6 / HU6'lı bir Mercedes
Tek donanım gereksinimi.
Kendi ünitenizdeki projeksiyon yapılandırmasını okuma/düzenleme yolu
Geri alınabilir yalnızca-yapılandırma testinin denenebilmesi için. Bu site erişim yöntemleri sağlamaz.
Herhangi bir ekran boyutu için projeksiyon değerlerini üretir ve kontrol eder.
Projeksiyon kapsamını / letterbox'ı hesaplar.
Değişikliği bulmak için çevrimdışı fark; düzenlenmiş bir özet üretir.
Önceki kamuya açık araştırma
Zaten ifşa edilmiş MBUX güvenlik araştırması ve CVE'ler, artı exploit içermeyen projeksiyon projeleri.
Aç
Araştırmayı oku
Her not, depoda herkese açıktır. İkinci bir araç onaylayana kadar bildirimler bildirim olarak kalır.
Bunun kapsamadıkları.
Exploit kodu, enjeksiyon dizeleri, portlar, erişim yöntemleri, satıcı veya araç adları, ya da üçüncü taraf yazılımı yok. Olası yeni güvenlik açıkları için
sorumlu ifşa sürecini kullanın.
HU6 uyumluluk matrisi
Bildirilen derlemeler ve ekranlar, ve her birinde ölçülenler.
İki aşamalı mimari
Erişim ile tam ekran değişikliğinin neden iki ayrı sorun olduğu.
USB mimarisi
USB bağlantısı hakkında bilinenler ve hâlâ açık olanlar.
Kamuya açık projelerle karşılaştırma
Açık BMW ve projeksiyon projeleri, ve karşılaştırmanın nerede bittiği.
Araştırma yol haritası
İşin sırası, temel ölçümlerden tekrarlanabilirliğe kadar.
RemoteUI ve yapılandırma
Projeksiyon düzeninin nerede kontrol edildiği görünüyor.
Tam ekran değişikliğini bulmak
Yalnızca-yapılandırma testi ve çevrimdışı karşılaştırma yöntemi.
Projeksiyonu ölçmek
Kapsamın nasıl ölçüleceği, ve bildirilen kodlama anahtarı eksikliği.
Ekran mimarisi
Telefon görüntüsü, ayrılmış alan ve fiziksel panel, ayrı tutulur.
Tam ekran durumu analizi
Bir “tam ekran” durumunun bize ne anlatabileceği ve ne anlatamayacağı.
Kalıcılık ve kurtarma
Yeniden başlatmalar ve fabrika durumuna dönüş hakkında neyin kaydedileceği.
İki statik incelemenin karşılaştırılması
İki bağımsız çevrimdışı incelemenin nerede uyuştuğu ve nerede ayrıldığı.
Firmware görüntüsü gözlemleri
Çevrimdışı bir başlık incelemesinin gösterdikleri.
Gömülü kaynaklar
İki büyük kaynağın neden bir tam ekran yamasıyla ilişkilendirilemeyeceği.
Yayınlanmış MBUX Güvenlik Araştırması: Kaspersky, Keen Lab ve 13 CVE
Kaspersky ve Keen Security Lab'ın ilk nesil Mercedes-Benz MBUX ünitesi hakkında kamuya açık olarak neler ifşa ettiği, ve bunun NTG6 / HU6'da tam ekran CarPlay ve Android Auto ile ilişkisi. Yalnızca alıntılar, exploit kodu yok.
MBUX güvenlik araştırması, Kaspersky Mercedes ünite, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Yayınlanmış güvenlik araştırması
Yalnızca alıntılar · exploit kodu yok
Güvenlik araştırmacılarının yayınladıkları
İki tanınmış araştırma ekibi bu nesil Mercedes ekranlarını inceledi ve bulgularını yayınladı. Bu sayfa ne söylediklerini ve burada neden önemli olduğunu açıklıyor.
Sade dille
Kaspersky ve Keen Security Lab, NTG6'nın ait olduğu ilk nesil MBUX sisteminde zayıf noktalar aradı. Bazılarını buldular, Mercedes-Benz'e bildirdiler, ardından raporlar yayınladılar. Kaspersky'nin raporu, bulunan her şeyin hızlı şekilde ele alınması için Mercedes-Benz'e teşekkür ediyor.
Bu raporlar, aracın ekran ayarlarının neden erişilebilir olduğunu açıklıyor. CarPlay veya Android Auto'nun nasıl tam ekran yapılacağını açıklamıyor. Bu ayrı bir soru, ve bu projenin üzerinde çalıştığı tam olarak bu.
Ne ifşa edildi
Kaspersky, 2025
Ünitenin devrelerini, Linux sistemini, iç ağını, tanılamayı, servisler arası mesajlaşmayı ve USB veri aktarımını/dışa aktarımını anlatıyor. Ekip gerçek bir araçta ve kendi test düzeneğinde test etti ve 13 CVE kimliği atadı.
Raporu Securelist'te okuyun
Keen Security Lab (Tencent)
Aynı platform üzerinde daha önceki araştırma. Kaspersky, MBUX mimarisini anlamak için başlangıç noktası olarak bunu öneriyor.
Teknik raporu (PDF) okuyun
Burada önemli olan iki kayıt
Ünitedeki bir izleme hizmetinde komut enjeksiyonu zayıflığı. Katılımcı bildirimleri bunu ekranın Linux sistemine giriş yolu olarak adlandırıyor.
Polkit'te, standart bir Linux bileşeninde, yaygın olarak bilinen bir açık. Kaspersky, ünitenin eski bir sürüm kullandığını ve bunun sıradan bir hesabın yönetici haklarına ulaşmasına izin verebileceğini bildiriyor. Aşağıdaki 13 kimlikten daha eski ve onlardan ayrı.
Kamuya açık CVE kaydı
Kaspersky'nin raporundaki 13 CVE kimliği
Bunun neden yalnızca “Katman A” olduğu
Katman A erişimdir: ayarlara ulaşabilmek. Katman B, tam ekran değişikliğinin kendisidir: görüntünün ekranı doldurması için neyin farklı olması gerektiği. Yayınlanan araştırma yalnızca Katman A'yı kapsıyor. Onu bilmek daha geniş bir görüntü üretmiyor.
Erişim, daha yeni yazılımlarda da kapatılmış olabilir. Bildirimler her zaman tam derlemeyi belirtmeli, ve kimse bir açığın hâlâ mevcut olduğunu varsaymamalı.
Tüm referanslar
Bu projenin bununla ne yaptığı.
Kamuya açık CVE kimliklerini ve orijinal raporları gösterir.
Exploit kodu veya erişim adımları yayınlamaz, ve asla yayınlamayacaktır.
Yeni bir şey bulursanız
Canlı Durum — NTG6 / HU6'da Açık Kaynak Tam Ekran CarPlay ve Android Auto
Mercedes NTG6 / HU6'da yerel tam ekran Apple CarPlay ve Android Auto'yu etkinleştirmeye yönelik açık kaynak çalışmanın canlı durumu: ne tamamlandı, ne eksik, ve projenin beklediği tek sonuç.
NTG6 tam ekran durumu, HU6 CarPlay ilerlemesi, Android Auto tam ekran açık kaynak durumu, yol haritası, eksik olan
Araştırma şu anda nerede
Güncel durum yükleniyor…
Son güncelleme
Alana göre ilerleme
Elimizdekiler
Eksik olanlar
Her şeyin kilidini açan tek şey
Gerçek bir NTG6 aracından tek bir, yalnızca gerçeklere dayalı ölçüm — geri alınabilir bir yapılandırma değişikliği sizin derlemenizde projeksiyonu genişletiyor mu? Bu cevap açık bir soruyu açık bir çözüme dönüştürür.
Bir ölçüm gönder
Nasıl test edilir
Ayrıntıları mı istiyorsunuz?
Araştırma notlarını okuyun
Mekanizma belgelendi. Gerçek bir araçtan doğrulanmış bir yalnızca-yapılandırma sonucu bekleniyor.
Projeksiyon yapılandırma alanlarını haritalamak
İki aşamalı mimariyi belgelemek (erişim vs değişiklik)
Çevrimdışı analiz araçları yayınlamak
Önceki kamuya açık güvenlik araştırmalarını ve CVE'leri alıntılamak
Bilinen bir derlemede doğrulanmış yalnızca-yapılandırma tam ekran
Tam ekran değişikliğinin düzenlenmiş ikili farkı
CarPlay projeksiyon alanları doğrulandı
Her iki platform için de açık lisanslı, tekrarlanabilir yöntem
İlk ölçülen temel: fabrika çıkışı CarPlay penceresi, 1920×720 panelde 1280×708 (derleme 081, 12,3″), tek bir bildirim
Bildirilen Android Auto değerleri (genişlik 1280→1920, yoğunluk 360→240, actualDensity 300→200, en-boy 1.5→1.0)
İki aşamalı model: erişim (Katman A) ile tam ekran değişikliği (Katman B)
Çevrimdışı araçlar: fullscreen_config.py, viewport.py, remoteui_diff.py
Alıntılanan önceki araştırma: Kaspersky/Securelist, Keen Lab, CVE-2023-34404 + Polkit CVE-2021-4034 dahil 13 CVE
Belgelenmiş exploit içermeyen alternatif yol (harici projeksiyon cihazı)
Topluluk verileri için yapılandırılmış ölçüm raporu formu
Adlandırılmış bir derlemede doğrulanmış yalnızca-yapılandırma sonucu (yalnızca yapılandırma onu genişletiyor mu?)
Tam ekran yamasının tam olarak neyi değiştirdiğini gösteren düzenlenmiş bir ikili fark özeti
CarPlay yapılandırma alanlarının ve çözünürlüklerin doğrulanması
Derleme başına uyumluluk verileri (hangi derlemeler değişikliği kabul ediyor)
Tamamlandı
Devam ediyor
Açık
"""
_Q["zh"] = """
如何在 NTG6 上实现全屏 CarPlay 与 Android Auto——以及需要哪些工具
Mercedes NTG6 / HU6 上原生全屏投屏可能如何实现:两个层面(访问权限与全屏改动)、可逆的仅配置测试、离线二进制比对,以及所需的确切开源工具。
NTG6 CarPlay 全屏方法, Android Auto 全屏工具, RemoteUI, 二进制 diff, 仅配置测试, MBUX HU6 方法, 开源
方法 · 参考级别
可能如何实现——以及需要哪些工具
NTG6 / HU6 上的全屏涉及两个独立的层面。正是将两者分开,才使得一条开放、合法、可复现的路径成为可能。
更喜欢通俗说法?
改读这篇
层面 A——访问权限
对主机投屏配置的写入访问权限。依赖已公开的漏洞,在较新的固件版本上可能已被关闭。仅在参考级别记录——不含漏洞利用代码、载荷或访问方法。
研究者已公开的内容
层面 B——全屏改动
真正的改动:投屏配置值,以及在某些版本上,对 UI 渲染组件的一个小型二进制补丁。这是值得公开记录的部分。
方法,一步步来
确认你的主机
读取 API 级别/软件版本号与屏幕尺寸。全屏与否取决于版本。
仅配置测试(可逆)
在你自己拥有的主机上更改投屏配置(宽度 1280→1920、密度、宽高比),观察结果。
如有需要,定位二进制改动
离线比对同一版本的原始与修改后的 UI 渲染组件,精确找出改动之处。
提交经过脱敏的结果
公开版本号、配置值以及经过脱敏处理的 diff 摘要——绝不公开二进制文件、漏洞利用代码或访问方法。
所需工具
刻意保持最少。这些开源工具都是离线且分析性质的——它们描述一项改动,不执行访问,也不刷写任何东西。
一台你自己拥有的 NTG6 / HU6 版 Mercedes
唯一的硬件要求。
一种能读取/编辑自己主机投屏配置的方法
以便尝试可逆的仅配置测试。本站不提供任何访问方法。
为任意屏幕尺寸生成并校验投屏数值。
计算投屏覆盖率/黑边情况。
离线 diff 以定位改动;输出经脱敏的摘要。
此前的公开研究
已公开披露的 MBUX 安全研究与 CVE,以及不含漏洞利用代码的投屏项目。
打开
阅读研究资料
每份笔记都在仓库中公开。在第二辆车确认之前,报告始终只是报告。
这里不包含的内容。
没有漏洞利用代码、注入字符串、端口、访问方法、厂商或工具名称,也没有第三方固件。若发现新的潜在漏洞,请通过
负责任的披露渠道
HU6 兼容性矩阵
已报告的版本与屏幕,以及各自测得的数据。
两阶段架构
为什么访问权限与全屏改动是两个独立的问题。
USB 架构
关于 USB 连接,已知的和仍然未解的内容。
与公开项目的对比
开源的 BMW 及投屏项目,以及对比到此为止的边界。
研究路线图
工作的先后顺序,从基线测量到可复现验证。
RemoteUI 与配置
投屏布局似乎由此处控制。
寻找全屏改动
仅配置测试与离线比对方法。
测量投屏
如何测量覆盖率,以及已报告的软件开关缺失问题。
屏幕架构
手机画面、预留区域与物理面板,三者分开看待。
全屏状态分析
"全屏"状态能告诉我们什么,又不能告诉我们什么。
持久性与恢复
关于重启与恢复出厂状态,需要记录哪些内容。
两份静态分析的对比
两份独立的离线分析在哪些地方一致,又在哪些地方不同。
固件镜像观察
一次离线文件头检查显示了什么。
内嵌资源
为什么两个大型资源无法与全屏补丁关联起来。
已公开的 MBUX 安全研究:Kaspersky、Keen Lab 与 13 个 CVE
Kaspersky 与 Keen Security Lab 公开披露了关于第一代 Mercedes-Benz MBUX 主机的哪些内容,这与 NTG6 / HU6 上的 CarPlay 和 Android Auto 全屏有何关系。仅引用,不含漏洞利用代码。
MBUX 安全研究, Kaspersky Mercedes 主机, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
已公开的安全研究
仅引用 · 不含漏洞利用代码
安全研究者公开了什么
两支知名研究团队研究了这一代 Mercedes 屏幕系统,并公开了他们的发现。本页说明他们说了什么,以及这为何与本项目相关。
通俗地说
Kaspersky 与 Keen Security Lab 在 NTG6 所属的第一代 MBUX 系统中寻找薄弱环节。他们发现了若干问题,通报给 Mercedes-Benz,随后公开了报告。Kaspersky 的报告感谢 Mercedes-Benz 对所发现问题的快速处理。
这些报告解释了为什么汽车的屏幕设置本身是可触及的。它们并不解释如何让 CarPlay 或 Android Auto 变成全屏。那是一个独立的问题,也正是本项目在研究的内容。
披露了什么
Kaspersky, 2025
描述了主机的电路板、其 Linux 系统、内部网络、诊断功能、服务间消息通信,以及 USB 数据导入/导出。该团队在真实车辆和自建测试平台上进行了测试,并分配了 13 个 CVE 编号。
在 Securelist 阅读报告
Keen Security Lab(腾讯)
对同一平台的更早期研究。Kaspersky 推荐将其作为理解 MBUX 架构的起点。
阅读白皮书(PDF)
这里重要的两项记录
主机上一个监控服务中的命令注入漏洞。贡献者的报告称这是进入屏幕 Linux 系统的途径。
Polkit(一个标准 Linux 组件)中广为人知的一个缺陷。Kaspersky 报告称该主机使用了过时版本,这可能让一个普通账户获得管理员权限。它比下面的 13 个编号更早出现,且与它们相互独立。
公开的 CVE 记录
Kaspersky 报告中的 13 个 CVE 编号
为什么这只是"层面 A"
层面 A 是访问权限:能够触及这些设置。层面 B 是全屏改动本身:画面要填满屏幕,需要有什么不同。已公开的研究只涵盖了层面 A。了解它并不能带来更完整的图景。
访问权限也可能在更新的软件上被关闭。报告应始终注明确切的版本号,任何人都不应假定某个漏洞仍然存在。
全部参考资料
本项目对此的做法。
引用公开的 CVE 编号与原始报告。
不发布漏洞利用代码或访问步骤,并且永远不会这样做。
如果你发现了新情况,请使用
实时状态——NTG6 / HU6 上的开源全屏 CarPlay 与 Android Auto
让 Apple CarPlay 与 Android Auto 在 Mercedes NTG6 / HU6 上实现原生全屏这一开源工作的实时状态:已完成的、仍缺失的,以及本项目正在等待的那一个关键结果。
NTG6 全屏状态, HU6 CarPlay 进展, Android Auto 全屏开源状态, 路线图, 缺失内容
研究目前进展到哪里
正在加载当前状态…
最后更新于
分方向进展
我们已有的
仍缺失的
解锁一切的关键一项
来自一辆真实 NTG6 汽车、仅基于事实的单一测量——一次可逆的配置改动是否会在你的版本上扩展投屏范围?这个答案能把一个开放问题变成一个开放的解决方案。
提交一次测量
如何测试
想了解细节?
阅读研究笔记
机制已记录。正在等待来自真实车辆、经过验证的仅配置结果。
梳理投屏配置字段
记录两阶段架构(访问权限 vs 改动)
发布离线分析工具
引用此前公开的安全研究与 CVE
在已知版本上确认的仅配置全屏
全屏改动的脱敏二进制 diff
确认的 CarPlay 投屏配置字段
面向两个平台、开放授权、可复现的方法
首个测得的基线:出厂 CarPlay 窗口 1280×708,显示屏为 1920×720(版本 081,12.3 英寸),单一报告
已报告的 Android Auto 数值(宽度 1280→1920,密度 360→240,actualDensity 300→200,宽高比 1.5→1.0)
两阶段模型:访问权限(层面 A)vs 全屏改动(层面 B)
离线工具:fullscreen_config.py、viewport.py、remoteui_diff.py
已引用的此前研究:Kaspersky/Securelist、Keen Lab、13 个 CVE,包括 CVE-2023-34404 + Polkit CVE-2021-4034
记录了不含漏洞利用代码的替代路径(外接投屏设备)
面向社区数据的结构化测量报告表单
在指定版本上确认的仅配置结果(单靠配置是否就能扩展它?)
一份脱敏的二进制 diff 摘要,精确展示全屏补丁改动了什么
确认 CarPlay 配置字段与分辨率
按版本划分的兼容性数据(哪些版本接受该改动)
已完成
进行中
待完成
"""
_Q["uk"] = """
Як можна було б увімкнути повноекранний CarPlay і Android Auto на NTG6 — і які для цього потрібні інструменти
Як могла б працювати нативна проекція на весь екран на Mercedes NTG6 / HU6: два рівні (доступ і зміна для повного екрана), зворотний тест лише-конфіг, офлайн бінарний diff та точні інструменти з відкритим кодом, які для цього потрібні.
як зробити CarPlay на весь екран NTG6, інструменти Android Auto повний екран, RemoteUI, бінарний diff, тест лише-конфіг, метод MBUX HU6, відкритий код
Метод · довідковий рівень
Як це можна було б зробити — і які інструменти потрібні
У повного екрана на NTG6 / HU6 два окремі рівні. Саме їх розділення уможливлює відкритий, законний, відтворюваний шлях.
Надаєте перевагу простій мові?
Прочитайте це натомість
Рівень A — Доступ
Доступ на запис до конфігурації проекції на блоці. Спирається на вже опубліковані вразливості і може бути закритий на новіших збірках. Задокументовано лише на довідковому рівні — без експлойту, корисного навантаження чи методу доступу.
Що опублікували дослідники
Рівень B — Зміна для повного екрана
Сама зміна: значення конфігурації проекції та, на деяких збірках, невеликий бінарний патч компонента рендерингу UI. Саме цю частину варто відкрито задокументувати.
Метод, крок за кроком
Підтвердьте свій блок
Зчитайте рівень API / збірку ПЗ та розмір екрана. Повний екран залежить від збірки.
Тест лише-конфіг (зворотний)
На блоці, яким ви володієте, змініть конфігурацію проекції (ширина 1280→1920, щільність, співвідношення сторін) і спостерігайте.
За потреби знайдіть бінарну зміну
Порівняйте офлайн оригінальний і змінений компонент рендерингу UI тієї самої збірки, щоб точно знайти, що змінилося.
Повідомте про відредагований результат
Опублікуйте ідентифікатор збірки, значення конфігурації та відредаговане резюме diff — ніколи не бінарний файл, експлойт чи метод доступу.
Потрібні інструменти
Навмисно мінімальні. Інструменти з відкритим кодом є офлайновими й аналітичними — вони описують зміну, не виконують доступу і нічого не прошивають.
Власний Mercedes з NTG6 / HU6
Єдина апаратна вимога.
Спосіб читати/редагувати конфігурацію проекції на власному блоці
Щоб можна було спробувати зворотний тест лише-конфіг. Цей сайт не надає методів доступу.
Генерує та перевіряє значення проекції для будь-якого розміру екрана.
Обчислює покриття проекції / letterboxing.
Офлайн diff для пошуку зміни; видає відредаговане резюме.
Попередні публічні дослідження
Уже розкриті дослідження безпеки MBUX і CVE, а також проєкти проекції без експлойтів.
Відкрити
Прочитати дослідження
Кожна нотатка публічна в репозиторії. Повідомлення залишаються повідомленнями, доки їх не підтвердить другий автомобіль.
Чого тут немає.
Жодного коду експлойту, рядків ін'єкцій, портів, методів доступу, назв виробників чи інструментів, стороннього прошивки. Можливі нові вразливості проходять через
відповідальне розкриття
Матриця сумісності HU6
Повідомлені збірки й екрани, і що виміряно на кожному.
Двофазна архітектура
Чому доступ і зміна для повного екрана — дві окремі проблеми.
USB-архітектура
Що відомо, а що досі відкрите, щодо USB-з'єднання.
Порівняння з публічними проєктами
Відкриті проєкти BMW і проекції, і де порівняння закінчується.
Дорожня карта досліджень
Порядок роботи, від базових вимірювань до відтворення.
RemoteUI і конфігурація
Де, схоже, керується макет проекції.
Пошук зміни для повного екрана
Тест лише-конфіг і метод офлайн-порівняння.
Вимірювання проекції
Як виміряти покриття, і повідомлена відсутність програмного перемикача.
Архітектура екрана
Зображення телефона, зарезервована область і фізична панель, розділені.
Аналіз стану повного екрана
Що статус «повний екран» може, а чого не може нам сказати.
Стійкість і відновлення
Що фіксувати щодо перезапусків і відновлення заводського стану.
Порівняння двох статичних аналізів
Де два незалежні офлайн-аналізи збігаються, а де розходяться.
Спостереження за образом прошивки
Що показала офлайн-перевірка заголовків.
Вбудовані ресурси
Чому два великі ресурси не можна пов'язати з патчем повного екрана.
Опубліковане дослідження безпеки MBUX: Kaspersky, Keen Lab і 13 CVE
Що Kaspersky і Keen Security Lab публічно розкрили про блок MBUX Mercedes-Benz першого покоління, і як це пов'язано з повним екраном CarPlay та Android Auto на NTG6 / HU6. Лише цитати, без коду експлойту.
дослідження безпеки MBUX, блок Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Опубліковане дослідження безпеки
Лише цитати · без коду експлойту
Що опублікували дослідники безпеки
Дві відомі дослідницькі команди вивчали це покоління екранів Mercedes і опублікували результати. Ця сторінка пояснює, що вони сказали і чому це важливо тут.
Простими словами
Kaspersky і Keen Security Lab шукали слабкі місця в системі MBUX першого покоління, до якого належить NTG6. Вони знайшли кілька, повідомили Mercedes-Benz, а потім опублікували звіти. Звіт Kaspersky дякує Mercedes-Benz за швидке реагування на все знайдене.
Ці звіти пояснюють, чому налаштування екрана автомобіля взагалі досяжні. Вони не пояснюють, як зробити CarPlay чи Android Auto на весь екран. Це окреме питання, і саме над ним працює цей проєкт.
Що було розкрито
Kaspersky, 2025
Описує плати блока, його систему на Linux, внутрішню мережу, діагностику, обмін повідомленнями між службами та імпорт/експорт даних через USB. Команда тестувала на реальному автомобілі та на власному тестовому стенді, присвоївши 13 ідентифікаторів CVE.
Прочитати звіт на Securelist
Keen Security Lab (Tencent)
Раніше дослідження тієї самої платформи. Kaspersky рекомендує його як відправну точку для розуміння архітектури MBUX.
Прочитати whitepaper (PDF)
Два записи, важливі тут
Вразливість ін'єкції команд у службі моніторингу блока. Повідомлення учасників називають її шляхом входу в Linux-систему екрана.
Широко відома вразливість у Polkit, стандартному компоненті Linux. Kaspersky повідомляє, що блок використовував застарілу версію, що могло дозволити звичайному обліковому запису отримати права адміністратора. Вона старша за 13 ідентифікаторів нижче і окрема від них.
Публічний запис CVE
13 ідентифікаторів CVE зі звіту Kaspersky
Чому це лише «Рівень A»
Рівень A — це доступ: можливість дістатися до налаштувань. Рівень B — це сама зміна для повного екрана: що має бути іншим, щоб зображення заповнило екран. Опубліковане дослідження охоплює лише Рівень A. Знання про нього не дає ширшої картини.
Доступ також може бути закритий на новішому ПЗ. Повідомлення мають завжди вказувати точну збірку, і ніхто не повинен припускати, що вразливість досі присутня.
Усі посилання
Що цей проєкт з цим робить.
Він цитує публічні ідентифікатори CVE та оригінальні звіти.
Він не публікує код експлойту чи кроки доступу і не буде цього робити.
Якщо ви знайшли щось нове, скористайтеся
Статус у реальному часі — відкритий повний екран CarPlay та Android Auto на NTG6 / HU6
Статус у реальному часі відкритих зусиль щодо увімкнення нативного повного екрана Apple CarPlay та Android Auto на Mercedes NTG6 / HU6: що зроблено, чого бракує, і єдиний результат, на який чекає проєкт.
статус повного екрана NTG6, прогрес CarPlay HU6, статус відкритого повного екрана Android Auto, дорожня карта, чого бракує
Де зараз перебуває дослідження
Завантаження поточного статусу…
Востаннє оновлено
Прогрес за напрямками
Що ми маємо
Чого бракує
Єдине, що розблоковує все
Один-єдиний, заснований лише на фактах вимір із реального автомобіля NTG6 — чи зворотна зміна конфігурації розширює проекцію на вашій збірці? Ця відповідь перетворює відкрите питання на відкрите рішення.
Надіслати вимір
Як тестувати
Хочете деталі?
Прочитати нотатки дослідження
Механізм задокументовано. Очікується перевірений результат лише-конфіг із реального автомобіля.
Складання карти полів конфігурації проекції
Документування двофазної архітектури (доступ vs зміна)
Публікація офлайн-інструментів аналізу
Цитування попередніх публічних досліджень безпеки і CVE
Підтверджений повний екран лише-конфіг на відомій збірці
Відредагований бінарний diff зміни для повного екрана
Підтверджені поля конфігурації проекції CarPlay
Відкрито ліцензований, відтворюваний метод для обох платформ
Перший виміряний базовий рівень: заводське вікно CarPlay 1280×708 на панелі 1920×720 (збірка 081, 12,3″), одне повідомлення
Повідомлені значення Android Auto (ширина 1280→1920, щільність 360→240, actualDensity 300→200, співвідношення 1.5→1.0)
Двофазна модель: доступ (Рівень A) vs зміна для повного екрана (Рівень B)
Офлайн-інструменти: fullscreen_config.py, viewport.py, remoteui_diff.py
Процитовано попередні дослідження: Kaspersky/Securelist, Keen Lab, 13 CVE, включно з CVE-2023-34404 + Polkit CVE-2021-4034
Задокументовано альтернативний шлях без експлойтів (зовнішній пристрій проекції)
Структурована форма звіту про вимірювання для даних спільноти
Підтверджений результат лише-конфіг на названій збірці (чи розширює це сама лише конфігурація?)
Відредаговане резюме бінарного diff, що точно показує, що змінює патч повного екрана
Підтвердження полів конфігурації та роздільної здатності CarPlay
Дані про сумісність за збіркою (які збірки приймають зміну)
Готово
У процесі
Відкрито
"""
_Q["cs"] = """
Jak by bylo možné zapnout celoobrazovkový CarPlay a Android Auto na NTG6 — a jaké nástroje jsou k tomu potřeba
Jak by mohla fungovat nativní celoobrazovková projekce na Mercedes NTG6 / HU6: dvě vrstvy (přístup a změna pro celou obrazovku), vratný test jen-konfigurace, offline binární diff a přesné open-source nástroje, které jsou k tomu potřeba.
jak udělat CarPlay celou obrazovku NTG6, nástroje Android Auto celá obrazovka, RemoteUI, binární diff, test jen-konfigurace, metoda MBUX HU6, open source
Metoda · referenční úroveň
Jak by to bylo možné udělat — a jaké nástroje jsou potřeba
Celá obrazovka na NTG6 / HU6 má dvě oddělené vrstvy. Právě jejich oddělení umožňuje otevřenou, legální, opakovatelnou cestu.
Dáváte přednost jednoduchému jazyku?
Přečtěte si místo toho tohle
Vrstva A — Přístup
Přístup k zápisu do konfigurace projekce na jednotce. Opírá se o již zveřejněné zranitelnosti a na novějších sestaveních může být uzavřen. Zdokumentováno pouze na referenční úrovni — žádný exploit, payload ani metoda přístupu.
Co výzkumníci zveřejnili
Vrstva B — Změna pro celou obrazovku
Samotná změna: hodnoty konfigurace projekce a na některých sestaveních malá binární záplata komponenty vykreslování UI. Toto je část, kterou se vyplatí otevřeně zdokumentovat.
Metoda krok za krokem
Potvrďte svou jednotku
Přečtěte si úroveň API / sestavení softwaru a velikost obrazovky. Celá obrazovka závisí na sestavení.
Test jen-konfigurace (vratný)
Na jednotce, kterou vlastníte, změňte konfiguraci projekce (šířka 1280→1920, hustota, poměr stran) a sledujte.
V případě potřeby vyhledejte binární změnu
Porovnejte offline originální a upravenou komponentu vykreslování UI stejného sestavení a najděte přesně, co se změnilo.
Nahlaste upravený výsledek
Zveřejněte ID sestavení, hodnoty konfigurace a upravené shrnutí diffu — nikdy binární soubor, exploit ani metodu přístupu.
Potřebné nástroje
Záměrně minimální. Open-source nástroje jsou offline a analytické — popisují změnu, neprovádějí přístup a nic neflashují.
Vlastní Mercedes s NTG6 / HU6
Jediný hardwarový požadavek.
Způsob, jak číst/upravovat konfiguraci projekce na vlastní jednotce
Aby bylo možné vyzkoušet vratný test jen-konfigurace. Tento web neposkytuje metody přístupu.
Generuje a kontroluje hodnoty projekce pro libovolnou velikost obrazovky.
Počítá pokrytí projekce / letterboxing.
Offline diff k vyhledání změny; vytváří upravené shrnutí.
Dřívější veřejný výzkum
Již zveřejněný výzkum zabezpečení MBUX a CVE, plus projekty projekce bez exploitů.
Otevřít
Přečíst výzkum
Každá poznámka je v repozitáři veřejná. Hlášení zůstávají hlášeními, dokud je nepotvrdí druhé auto.
Co zde není zahrnuto.
Žádný kód exploitu, injekční řetězce, porty, metody přístupu, názvy dodavatelů nebo nástrojů, ani firmware třetích stran. Případné nové zranitelnosti jdou přes
zodpovědné zveřejnění
Matice kompatibility HU6
Nahlášená sestavení a obrazovky a co bylo na každém naměřeno.
Dvoufázová architektura
Proč jsou přístup a změna pro celou obrazovku dva samostatné problémy.
USB architektura
Co je známo, a co je stále otevřené, o USB připojení.
Porovnání s veřejnými projekty
Otevřené projekty BMW a projekce, a kde porovnání končí.
Plán výzkumu
Pořadí práce, od základních měření po replikaci.
RemoteUI a konfigurace
Kde se zřejmě řídí rozložení projekce.
Hledání změny pro celou obrazovku
Test jen-konfigurace a metoda offline porovnání.
Měření projekce
Jak změřit pokrytí a nahlášená absence softwarového přepínače.
Architektura displeje
Obraz telefonu, vyhrazená oblast a fyzický panel, drženy odděleně.
Analýza stavu celé obrazovky
Co nám stav „celá obrazovka“ může a nemůže říct.
Perzistence a obnova
Co zaznamenat o restartech a obnově továrního stavu.
Porovnání dvou statických analýz
Kde se dvě nezávislé offline analýzy shodují a kde se liší.
Pozorování na obrazu firmwaru
Co ukázala offline kontrola hlaviček.
Vestavěné zdroje
Proč nelze dva velké zdroje spojit se záplatou pro celou obrazovku.
Zveřejněný výzkum zabezpečení MBUX: Kaspersky, Keen Lab a 13 CVE
Co Kaspersky a Keen Security Lab veřejně zveřejnili o jednotce MBUX Mercedes-Benz první generace a jak to souvisí s celoobrazovkovým CarPlay a Android Auto na NTG6 / HU6. Pouze citace, žádný kód exploitu.
výzkum zabezpečení MBUX, jednotka Mercedes Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Zveřejněný výzkum zabezpečení
Pouze citace · žádný kód exploitu
Co výzkumníci zabezpečení zveřejnili
Dva uznávané výzkumné týmy zkoumaly tuto generaci obrazovek Mercedesu a zveřejnily svá zjištění. Tato stránka vysvětluje, co řekli a proč je to zde důležité.
Jednoduše řečeno
Kaspersky a Keen Security Lab hledali slabá místa v systému MBUX první generace, ke kterému patří NTG6. Několik našli, nahlásili je Mercedes-Benz a poté zveřejnili zprávy. Zpráva Kaspersky děkuje Mercedes-Benz za rychlé vyřešení všeho, co bylo nalezeno.
Tyto zprávy vysvětlují, proč jsou nastavení obrazovky auta vůbec dosažitelná. Nevysvětlují, jak přepnout CarPlay nebo Android Auto na celou obrazovku. To je samostatná otázka, a právě na ní tento projekt pracuje.
Co bylo odhaleno
Kaspersky, 2025
Popisuje desky jednotky, její systém Linux, vnitřní síť, diagnostiku, komunikaci mezi službami a import/export dat přes USB. Tým testoval na skutečném autě a na vlastním testovacím stavu a přidělil 13 ID CVE.
Přečíst zprávu na Securelist
Keen Security Lab (Tencent)
Dřívější výzkum stejné platformy. Kaspersky jej doporučuje jako výchozí bod pro pochopení architektury MBUX.
Přečíst whitepaper (PDF)
Dva záznamy, na kterých zde záleží
Zranitelnost typu command injection ve službě monitorování jednotky. Hlášení přispěvatelů ji označují jako cestu dovnitř do systému Linux obrazovky.
Široce známá chyba v Polkitu, standardní komponentě Linuxu. Kaspersky uvádí, že jednotka používala zastaralou verzi, což mohlo běžnému účtu umožnit získat oprávnění administrátora. Je starší než 13 ID níže a od nich oddělená.
Veřejný záznam CVE
13 ID CVE ze zprávy Kaspersky
Proč je to jen „Vrstva A“
Vrstva A je přístup: schopnost dostat se k nastavením. Vrstva B je samotná změna pro celou obrazovku: co musí být jiné, aby obraz vyplnil obrazovku. Zveřejněný výzkum pokrývá pouze Vrstvu A. Znalost jí nevytváří širší obraz.
Přístup může být také uzavřen na novějším softwaru. Hlášení by měla vždy uvádět přesné sestavení a nikdo by neměl předpokládat, že slabina stále existuje.
Všechny odkazy
Co s tím tento projekt dělá.
Cituje veřejná ID CVE a původní zprávy.
Nezveřejňuje kód exploitu ani kroky přístupu a nikdy to neudělá.
Pokud najdete něco nového, použijte
Stav v reálném čase — open-source celoobrazovkový CarPlay a Android Auto na NTG6 / HU6
Stav v reálném čase open-source úsilí o zapnutí nativní celé obrazovky Apple CarPlay a Android Auto na Mercedes NTG6 / HU6: co je hotové, co chybí a jediný výsledek, na který projekt čeká.
stav celé obrazovky NTG6, pokrok CarPlay HU6, stav open-source celé obrazovky Android Auto, plán, co chybí
Kde se nyní výzkum nachází
Načítání aktuálního stavu…
Naposledy aktualizováno
Pokrok podle oblasti
Co máme
Co chybí
Jediná věc, která vše odemkne
Jediné, čistě faktické měření ze skutečného auta NTG6 — rozšiřuje vratná změna konfigurace projekci na vašem sestavení? Tato odpověď mění otevřenou otázku v otevřené řešení.
Odeslat měření
Jak testovat
Chcete podrobnosti?
Přečíst poznámky k výzkumu
Mechanismus zdokumentován. Čeká se na ověřený výsledek jen-konfigurace ze skutečného auta.
Mapování polí konfigurace projekce
Dokumentace dvoufázové architektury (přístup vs změna)
Zveřejnění offline analytických nástrojů
Citace dřívějšího veřejného výzkumu zabezpečení a CVE
Potvrzená celá obrazovka jen-konfigurace na známém sestavení
Upravený binární diff změny pro celou obrazovku
Potvrzená pole konfigurace CarPlay
Otevřeně licencovaná, opakovatelná metoda pro obě platformy
První naměřený základ: tovární okno CarPlay 1280×708 na panelu 1920×720 (sestavení 081, 12,3″), jedno hlášení
Nahlášené hodnoty Android Auto (šířka 1280→1920, hustota 360→240, actualDensity 300→200, poměr stran 1.5→1.0)
Dvoufázový model: přístup (Vrstva A) vs změna pro celou obrazovku (Vrstva B)
Offline nástroje: fullscreen_config.py, viewport.py, remoteui_diff.py
Citován dřívější výzkum: Kaspersky/Securelist, Keen Lab, 13 CVE včetně CVE-2023-34404 + Polkit CVE-2021-4034
Zdokumentována alternativní cesta bez exploitů (externí projekční zařízení)
Strukturovaný formulář hlášení měření pro data komunity
Potvrzený výsledek jen-konfigurace na pojmenovaném sestavení (rozšiřuje to samotná konfigurace?)
Upravené shrnutí binárního diffu, které přesně ukazuje, co záplata pro celou obrazovku mění
Potvrzení konfiguračních polí a rozlišení CarPlay
Data o kompatibilitě podle sestavení (která sestavení změnu přijímají)
Hotovo
Probíhá
Otevřeno
"""
_Q["sv"] = """
Hur helskärm för CarPlay och Android Auto skulle kunna aktiveras på NTG6 — och verktygen som krävs
Hur nativ helskärmsprojektion på Mercedes NTG6 / HU6 skulle kunna fungera: de två lagren (åtkomst och helskärmsändringen), det omvändbara endast-konfig-testet, den offlinebinära diffen och de exakta open source-verktyg som krävs.
hur man gör CarPlay helskärm NTG6, Android Auto helskärm verktyg, RemoteUI, binär diff, endast-konfig-test, MBUX HU6-metod, öppen källkod
Metod · referensnivå
Hur det skulle kunna göras — och vilka verktyg som krävs
Helskärm på NTG6 / HU6 har två separata lager. Att hålla dem åtskilda är det som gör en öppen, laglig, reproducerbar väg möjlig.
Föredrar du enkelt språk?
Läs det här istället
Lager A — Åtkomst
Skrivåtkomst till projektionskonfigurationen på enheten. Bygger på redan publicerade sårbarheter och kan vara stängd på nyare builds. Endast dokumenterat på referensnivå — ingen exploit, nyttolast eller åtkomstmetod.
Vad forskare har publicerat
Lager B — Helskärmsändringen
Själva ändringen: projektionskonfigurationsvärden och, på vissa builds, en liten binär patch till UI-renderingskomponenten. Det är den här delen som är värd att öppet dokumentera.
Metoden, steg för steg
Bekräfta din enhet
Läs av API-nivån / mjukvarubuilden och skärmstorleken. Helskärm beror på builden.
Endast-konfig-test (omvändbart)
På en enhet du äger, ändra projektionskonfigurationen (bredd 1280→1920, densitet, bildförhållande) och observera.
Lokalisera den binära ändringen vid behov
Jämför offline den ursprungliga och den modifierade UI-renderingskomponenten från samma build för att hitta exakt vad som ändrades.
Rapportera ett redigerat resultat
Publicera build-id, konfigurationsvärdena och en redigerad diff-sammanfattning — aldrig binärfilen, exploiten eller åtkomstmetoden.
Verktyg som krävs
Avsiktligt minimala. Open source-verktygen är offline och analytiska — de beskriver en ändring, de utför ingen åtkomst och flashar ingenting.
En egen Mercedes med NTG6 / HU6
Det enda hårdvarukravet.
Ett sätt att läsa/redigera projektionskonfigurationen på din egen enhet
Så att det omvändbara endast-konfig-testet kan prövas. Den här webbplatsen tillhandahåller inga åtkomstmetoder.
Genererar och kontrollerar projektionsvärden för valfri skärmstorlek.
Beräknar projektionstäckning / letterboxing.
Offline-diff för att lokalisera ändringen; producerar en redigerad sammanfattning.
Tidigare offentlig forskning
Redan avslöjad MBUX-säkerhetsforskning och CVE:er, plus exploitfria projektionsprojekt.
Öppna
Läs forskningen
Varje anteckning är offentlig i repot. Rapporter förblir rapporter tills en andra bil bekräftar dem.
Vad som inte ingår här.
Ingen exploit-kod, injektionssträngar, portar, åtkomstmetoder, leverantörs- eller verktygsnamn, eller tredjeparts-firmware. Eventuella nya sårbarheter går via
ansvarsfull offentliggörande
HU6-kompatibilitetsmatris
Rapporterade builds och skärmar, och vad som mättes på var och en.
Tvåfasarkitektur
Varför åtkomst och helskärmsändringen är två separata problem.
USB-arkitektur
Vad som är känt, och fortfarande öppet, om USB-anslutningen.
Jämförelse med offentliga projekt
Öppna BMW- och projektionsprojekt, och var jämförelsen tar slut.
Forskningsfärdplan
Arbetsordningen, från baslinjemätningar till replikering.
RemoteUI och konfiguration
Var projektionslayouten verkar styras.
Hitta helskärmsändringen
Endast-konfig-testet och offline-jämförelsemetoden.
Mäta projektion
Hur man mäter täckning, och den rapporterade avsaknaden av en mjukvarubrytare.
Skärmarkitektur
Telefonbild, reserverat område och fysisk panel, hållna åtskilda.
Analys av helskärmsstatus
Vad en "helskärm"-status kan och inte kan berätta för oss.
Beständighet och återställning
Vad som ska noteras om omstarter och återställning till fabriksstatus.
Jämförelse av två statiska analyser
Var två oberoende offline-analyser stämmer överens och var de skiljer sig.
Observationer av firmware-avbildningen
Vad en offline-huvudgranskning visade.
Inbäddade resurser
Varför två stora resurser inte kan kopplas till en helskärmspatch.
Publicerad MBUX-säkerhetsforskning: Kaspersky, Keen Lab och de 13 CVE:erna
Vad Kaspersky och Keen Security Lab offentligt har avslöjat om den första generationens Mercedes-Benz MBUX-enhet, och hur det förhåller sig till helskärm för CarPlay och Android Auto på NTG6 / HU6. Endast citat, ingen exploit-kod.
MBUX-säkerhetsforskning, Mercedes-enhet Kaspersky, Securelist, Keen Security Lab, CVE-2023-34404, CVE-2021-4034, NTG6, HU6
Publicerad säkerhetsforskning
Endast citat · ingen exploit-kod
Vad säkerhetsforskare har publicerat
Två erkända forskningsteam studerade den här generationen av Mercedes-skärmar och publicerade sina resultat. Den här sidan förklarar vad de sa och varför det spelar roll här.
I enkla ordalag
Kaspersky och Keen Security Lab letade efter svaga punkter i det första generationens MBUX-system, som NTG6 tillhör. De hittade några, rapporterade dem till Mercedes-Benz och publicerade sedan rapporter. Kasperskys rapport tackar Mercedes-Benz för att ha åtgärdat allt som hittades snabbt.
De rapporterna förklarar varför bilens skärminställningar överhuvudtaget är åtkomliga. De förklarar inte hur man gör CarPlay eller Android Auto till helskärm. Det är en separat fråga, och det är precis vad det här projektet arbetar med.
Vad som avslöjades
Kaspersky, 2025
Beskriver enhetens kretskort, dess Linux-system, det interna nätverket, diagnostik, meddelanden mellan tjänster samt import/export av data via USB. Teamet testade på en riktig bil och på sin egen testrigg, och tilldelade 13 CVE-id:n.
Läs rapporten på Securelist
Keen Security Lab (Tencent)
Tidigare forskning om samma plattform. Kaspersky rekommenderar den som utgångspunkt för att förstå MBUX-arkitekturen.
Läs whitepapret (PDF)
De två posterna som spelar roll här
En svaghet för kommandoinjektion i en övervakningstjänst på enheten. Bidragsgivares rapporter pekar ut den som vägen in i skärmens Linux-system.
En allmänt känd brist i Polkit, en standardkomponent i Linux. Kaspersky rapporterar att enheten använde en föråldrad version, vilket kunde låta ett vanligt konto få administratörsrättigheter. Den är äldre än, och skild från, de 13 id:na nedan.
Offentlig CVE-post
De 13 CVE-id:na i Kasperskys rapport
Varför det här bara är "Lager A"
Lager A är åtkomst: att kunna nå inställningarna överhuvudtaget. Lager B är själva helskärmsändringen: vad som måste vara annorlunda för att bilden ska fylla skärmen. Den publicerade forskningen täcker bara Lager A. Att känna till den ger ingen bredare bild.
Åtkomst kan också vara stängd på nyare mjukvara. Rapporter bör alltid ange den exakta builden, och ingen bör anta att en svaghet fortfarande finns kvar.
Alla referenser
Vad det här projektet gör med det.
Det citerar offentliga CVE-id:n och originalrapporterna.
Det publicerar inte exploit-kod eller åtkomststeg, och kommer inte att göra det.
Om du hittar något nytt, använd
Livestatus — öppen källkod för helskärm CarPlay & Android Auto på NTG6 / HU6
Livestatus för open source-arbetet med att aktivera nativ helskärm för Apple CarPlay och Android Auto på Mercedes NTG6 / HU6: vad som är klart, vad som saknas, och det enda resultat som projektet väntar på.
helskärmsstatus NTG6, CarPlay HU6-framsteg, Android Auto helskärm open source-status, färdplan, vad som saknas
Var forskningen står just nu
Laddar aktuell status…
Senast uppdaterad
Framsteg per spår
Vad vi har
Vad som saknas
Den enda saken som låser upp allt
En enda, rent faktabaserad mätning från en riktig NTG6-bil — utökar en omvändbar konfigurationsändring projektionen på din build? Det svaret förvandlar en öppen fråga till en öppen lösning.
Skicka in en mätning
Hur man testar
Vill du ha detaljerna?
Läs forskningsanteckningarna
Mekanismen dokumenterad. Väntar på ett verifierat endast-konfig-resultat från en riktig bil.
Kartläggning av projektionskonfigurationsfälten
Dokumentera tvåfasarkitekturen (åtkomst vs ändring)
Publicera offline-analysverktyg
Citera tidigare offentlig säkerhetsforskning och CVE:er
Bekräftad endast-konfig-helskärm på en känd build
Redigerad binär diff av helskärmsändringen
Bekräftade CarPlay-projektionsfält
Öppet licensierad, reproducerbar metod för båda plattformarna
Första uppmätta baslinjen: fabrikens CarPlay-fönster 1280×708 på en 1920×720-panel (build 081, 12,3″), en rapport
Rapporterade Android Auto-värden (bredd 1280→1920, densitet 360→240, actualDensity 300→200, bildförhållande 1.5→1.0)
Tvåfasmodell: åtkomst (Lager A) vs helskärmsändringen (Lager B)
Offline-verktyg: fullscreen_config.py, viewport.py, remoteui_diff.py
Citerad tidigare forskning: Kaspersky/Securelist, Keen Lab, 13 CVE:er inkl. CVE-2023-34404 + Polkit CVE-2021-4034
Dokumenterad exploitfri alternativ väg (extern projektionsenhet)
Strukturerat mätrapportformulär för community-data
Ett bekräftat endast-konfig-resultat på en namngiven build (utökar enbart konfigurationen det?)
En redigerad binär diff-sammanfattning som exakt visar vad helskärmspatchen ändrar
Bekräftelse av CarPlay-konfigurationsfält och upplösningar
Kompatibilitetsdata per build (vilka builds accepterar ändringen)
Klart
Pågår
Öppet
"""

S_PAGES3 = {}
for _l, _txt in _Q.items():
    _lines = _txt.strip("\n").split("\n")
    assert len(_lines) == len(PAGES3_KEYS), (_l, len(_lines), len(PAGES3_KEYS))
    S_PAGES3[_l] = dict(zip(PAGES3_KEYS, _lines))
