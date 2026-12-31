#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Multilingual Liquid-Glass + cinematic site generator for mercedes-ntg6-hu6-research."""
import os, json, html, datetime, shutil
from pathlib import Path

BASE = "https://time4cs.github.io/mercedes-ntg6-hu6-research"
ROOT = "/mercedes-ntg6-hu6-research/"
REPO = "https://github.com/time4cs/mercedes-ntg6-hu6-research"
PROJECT = Path(__file__).resolve().parents[1]
OUT = PROJECT / "_site"
shutil.copytree(PROJECT / "site" / "assets", OUT, dirs_exist_ok=True)
TODAY = datetime.date.today().isoformat()
FORM = REPO + "/issues/new?template=measurement-report.yml"

LANGS = ["en","de","fr","it","es","ro","ru"]
LANG_NAME = {"en":"English","de":"Deutsch","fr":"Français","it":"Italiano","es":"Español","ro":"Română","ru":"Русский"}
import tool_ru
TOOL_KINDS = {"registry", "board", "renderer", "explorer"}
TRANSLATED = {"index","aa","cp","model","plain","models","how","status","sec","wireless"}   # page kinds that exist per-language

# ---------------------------------------------------------------------------
# Translations.  English strings are the source; others are human translations.
S = {}
S["en"] = {
 "nav_home":"Home","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"How it works","nav_status":"Status","nav_models":"Models","models_title":"Mercedes-Benz Models with MBUX NTG6 / HU6 — Fullscreen CarPlay & Android Auto","models_desc":"Every Mercedes-Benz model that can carry MBUX NTG6 / HU6, in one place. Find your model, check your head unit build, and see what's known so far.","models_h1":"Find your Mercedes-Benz model","models_lede":"19 model families are in scope — including any model not listed here. A model name or year alone cannot confirm the installed head unit; check your software build.",
 "contribute":"Contribute","lang_label":"Language",
 "footer_tag":"Independent, open-source research into native fullscreen Apple CarPlay and Android Auto on Mercedes-Benz MBUX NTG6 / HU6. Not affiliated with Mercedes-Benz.",
 "footer_disc":"Reference-level documentation only — no exploit code, payloads or third-party firmware. Work only on hardware you own.",
 "updated":"Last updated","report_cta":"Report a measurement",

 "home_title":"Mercedes NTG6 / HU6 — Fullscreen Apple CarPlay & Android Auto (Open Source)",
 "home_desc":"Open-source research into native fullscreen Apple CarPlay and Android Auto on Mercedes-Benz MBUX NTG6 / HU6. What's possible, the tools it needs, a live status and model index — no paid activation, no exploit code.",
 "trust_pill":"Open source · no paid activation",
 "home_sub":"Make Apple CarPlay and Android Auto use the full width of the factory MBUX display — openly, reproducibly, and without paying €150–350 for activation.",
 "cta_how":"How it works","cta_github":"GitHub","cta_status":"Live status",
 "stat1_lbl":"Models documented","stat2_lbl":"Full-width target (px)","stat3_lbl":"Platforms covered","stat4_lbl":"Open source",

 "aa_title":"Mercedes Android Auto Full Screen (NTG6 / HU6) — Open-Source Research",
 "aa_desc":"How to get Mercedes Android Auto on full screen with MBUX NTG6 / HU6: the reported projection values (width 1280 to 1920, density, aspect), the tools, and how to test on a car you own. Open source, no paid activation.",
 "aa_kw":"Mercedes Android Auto full screen, Android Auto fullscreen NTG6, MBUX Android Auto widescreen, aap.ini, displayWidth 1920, HU6, open source",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto Full Screen",
 "aa_lede":"Using the full width of the factory display for Android Auto on NTG6 / HU6 — the reported values, the tools, and how to verify it yourself.",
 "aa_sec":"The reported configuration",
 "aa_intro":"Stock projection is narrower than the panel. Community reports describe these changes to make Android Auto fill the width. Treat them as a hypothesis to confirm per build.",
 "aa_files":"Settings reportedly live in <code>aap.ini</code> / <code>aap39.ini</code> and a master template. Generate and sanity-check values for any panel size with the open-source tool.",
 "aa_step1_t":"Config-only test","aa_step1_d":"First try the reversible change. If projection widens with correct density, that build may need no binary patch — the cleanest open result.",
 "aa_step2_t":"Binary check","aa_step2_d":"If config alone is not enough, a build-specific change to the UI rendering component is located by offline diff.",
 "aa_step3_t":"Report it","aa_step3_d":"Post a redacted, facts-only result so others with the same build benefit.",
 "aa_warn":"No verified coding-only fullscreen Android Auto method is published here yet. The gap is a confirmed config-only result on a known build — exactly what a measurement report provides.",

 "cp_title":"Apple CarPlay Full Screen on Mercedes (NTG6 / HU6) — Open-Source Research",
 "cp_desc":"Apple CarPlay full screen on Mercedes MBUX NTG6 / HU6: what is known about the CarPlay projection configuration, the open gaps, the tools, and how to test on a car you own. Open source, no paid activation.",
 "cp_kw":"Apple CarPlay full screen Mercedes, CarPlay fullscreen NTG6, MBUX CarPlay widescreen, carplay25.ini, HU6, open source",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay Full Screen on Mercedes",
 "cp_lede":"What is known about native fullscreen CarPlay on NTG6 / HU6, where the open gaps are, and how to help close them.",
 "cp_sec":"What is known for CarPlay",
 "cp_intro":"Public CarPlay detail is thinner than Android Auto. Confirming the CarPlay config fields and whether configuration alone widens it is one of the most valuable open contributions.",
 "cp_warn":"No verified coding-only fullscreen CarPlay method is published here yet, and the CarPlay configuration is less documented than Android Auto. A CarPlay measurement report would move this forward most.",

 "faq_heading":"Frequently asked questions",
 "tbl_field":"Field","tbl_stock":"Stock","tbl_full":"Full width","tbl_meaning":"Meaning",
 "cp_tbl_item":"Item","cp_tbl_reported":"Reported","cp_tbl_note":"Note",

 "aa_q1":"Can you make Android Auto full screen on a Mercedes NTG6?",
 "aa_a1":"On some builds, by changing the Android Auto projection configuration (width 1280 to 1920, density 360 to 240, actualDensity 300 to 200, aspect 1.5 to 1.0) and, on some builds, patching the UI rendering component. No verified openly licensed coding-only method is published here yet; test per build on a car you own.",
 "aa_q2":"Which files hold the Android Auto projection settings?",
 "aa_a2":"Reports point to the Android Auto configuration files aap.ini and aap39.ini and a master template on the head unit. The exact path and whether configuration alone is enough depends on the software build.",
 "aa_q3":"Do I need to root the car for fullscreen Android Auto?",
 "aa_a3":"The configuration change needs write access to the projection config on a unit you own. A fully exploit-free alternative is to run open-source projection software on an external device instead of modifying the factory head unit.",

 "cp_q1":"Can you make Apple CarPlay full screen on a Mercedes NTG6?",
 "cp_a1":"The mechanism is believed to parallel Android Auto: a CarPlay projection configuration change plus, on some builds, a UI rendering change. Public CarPlay data is thinner. No verified openly licensed coding-only method is published here yet.",
 "cp_q2":"Which file holds the CarPlay projection settings?",
 "cp_a2":"Reports point to a CarPlay configuration file (carplay25.ini) on the head unit. The exact resolutions and whether configuration alone suffices still need confirming per build.",
 "cp_q3":"Is there an exploit-free way to get fullscreen CarPlay?",
 "cp_a3":"Yes — run open-source projection software (for example on a Raspberry Pi with a CarPlay dongle) on an external device, at a resolution you control, without modifying the factory head unit.",

 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Fullscreen Apple CarPlay & Android Auto on the {name}",
 "m_lede":"Can the {name} ({body}, {years}) use the full width of its MBUX NTG6 / HU6 display for phone projection — without aftermarket hardware?",
 "m_status":"Status — open question. No verified coding-only method or compatible HU6 build is published here for any model, the {name} included. Fullscreen depends on the head-unit build, not the model name.",
 "m_card1_t":"Reported change","m_card1_d":"Android Auto projection reportedly widens from 1280 to 1920 with matching density and aspect changes.",
 "m_card2_t":"Check your {name}","m_card2_d":"Read your API level / software build and compare with the compatibility matrix.",
 "m_contrib_h":"Contribute a {name} measurement",
 "m_contrib_d":"The most useful thing a {name} owner can add is a measurement from their own car: head-unit build, current projection size, and whether a reversible config-only change widens it. Facts only.",
 "m_other":"Other NTG6 / HU6 models",
 "m_q1":"Can you get fullscreen CarPlay or Android Auto on the Mercedes {name}?",
 "m_a1":"It depends on the installed head unit and its software build, not on the {name} name. No verified coding-only method is published here yet.",
 "m_q2":"Does my {name} have NTG6 / HU6?",
 "m_a2":"Not every {name} in {years} ships the same head unit. Read your API level and software build; the series code alone cannot confirm it.",
 "m_title":"Fullscreen CarPlay & Android Auto on the Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"Is native fullscreen Apple CarPlay and Android Auto possible on the Mercedes-Benz {name} ({codes}) with MBUX NTG6 / HU6? Open-source research and how to check your head unit.",
 "m_kw":"Mercedes {name} fullscreen CarPlay, {name} Android Auto full screen, {codes}, NTG6, HU6, MBUX, projection 1920, open source",
 "link_cp":"Apple CarPlay full screen","link_aa":"Android Auto full screen","link_status":"Live status","link_how":"How it works & tools",
}

# --- German ---
S["de"] = {
 "nav_home":"Start","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"So funktioniert's","nav_status":"Status","nav_models":"Modelle","models_title":"Mercedes-Benz Modelle mit MBUX NTG6 / HU6 — Vollbild CarPlay & Android Auto","models_desc":"Alle Mercedes-Benz Modelle, die MBUX NTG6 / HU6 haben können, an einem Ort. Finden Sie Ihr Modell, prüfen Sie den Softwarestand Ihrer Einheit und sehen Sie, was bisher bekannt ist.","models_h1":"Finden Sie Ihr Mercedes-Benz Modell","models_lede":"19 Modellreihen sind erfasst — auch Modelle, die hier nicht aufgeführt sind. Modellname oder Baujahr allein bestätigen nicht, welche Einheit verbaut ist; prüfen Sie Ihren Softwarestand.",
 "contribute":"Mitmachen","lang_label":"Sprache",
 "footer_tag":"Unabhängige Open-Source-Forschung zu nativem Vollbild für Apple CarPlay und Android Auto auf Mercedes-Benz MBUX NTG6 / HU6. Nicht mit Mercedes-Benz verbunden.",
 "footer_disc":"Nur Dokumentation auf Referenzebene — kein Exploit-Code, keine Payloads, keine Fremd-Firmware. Arbeiten Sie nur an eigener Hardware.",
 "updated":"Zuletzt aktualisiert","report_cta":"Messung melden",
 "home_title":"Mercedes NTG6 / HU6 — Vollbild Apple CarPlay & Android Auto (Open Source)",
 "home_desc":"Open-Source-Forschung zu nativem Vollbild für Apple CarPlay und Android Auto auf Mercedes-Benz MBUX NTG6 / HU6. Was möglich ist, welche Tools nötig sind, Live-Status und Modellindex — ohne Bezahlfreischaltung, ohne Exploit-Code.",
 "trust_pill":"Open Source · keine Bezahlfreischaltung",
 "home_sub":"Apple CarPlay und Android Auto die volle Breite des werkseitigen MBUX-Displays nutzen lassen — offen, reproduzierbar und ohne €150–350 für die Freischaltung zu zahlen.",
 "cta_how":"So funktioniert's","cta_github":"GitHub","cta_status":"Live-Status",
 "stat1_lbl":"Dokumentierte Modelle","stat2_lbl":"Vollbild-Zielbreite (px)","stat3_lbl":"Abgedeckte Plattformen","stat4_lbl":"Open Source",
 "aa_title":"Mercedes Android Auto Vollbild (NTG6 / HU6) — Open-Source-Forschung",
 "aa_desc":"Wie Mercedes Android Auto auf MBUX NTG6 / HU6 Vollbild wird: die gemeldeten Projektionswerte (Breite 1280 auf 1920, Dichte, Seitenverhältnis), die Tools und wie man es am eigenen Fahrzeug testet. Open Source, ohne Bezahlfreischaltung.",
 "aa_kw":"Mercedes Android Auto Vollbild, Android Auto Vollbild NTG6, MBUX Android Auto Breitbild, aap.ini, displayWidth 1920, HU6, Open Source",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto Vollbild",
 "aa_lede":"Die volle Breite des werkseitigen Displays für Android Auto auf NTG6 / HU6 nutzen — die gemeldeten Werte, die Tools und wie Sie es selbst prüfen.",
 "aa_sec":"Die gemeldete Konfiguration",
 "aa_intro":"Die Werksprojektion ist schmaler als das Display. Community-Berichte beschreiben diese Änderungen, damit Android Auto die Breite füllt. Als pro Build zu bestätigende Hypothese behandeln.",
 "aa_files":"Die Einstellungen liegen Berichten zufolge in <code>aap.ini</code> / <code>aap39.ini</code> und einer Master-Vorlage. Werte für jede Displaygröße mit dem Open-Source-Tool erzeugen und prüfen.",
 "aa_step1_t":"Nur-Konfig-Test","aa_step1_d":"Zuerst die umkehrbare Änderung testen. Wird die Projektion mit korrekter Dichte breiter, braucht dieser Build evtl. keinen Binär-Patch — das sauberste offene Ergebnis.",
 "aa_step2_t":"Binär-Prüfung","aa_step2_d":"Reicht die Konfiguration nicht, wird eine build-spezifische Änderung an der UI-Rendering-Komponente per Offline-Diff lokalisiert.",
 "aa_step3_t":"Melden","aa_step3_d":"Ein redigiertes, rein faktisches Ergebnis posten, damit andere mit demselben Build profitieren.",
 "aa_warn":"Hier ist noch keine verifizierte reine Software-Methode für Android-Auto-Vollbild veröffentlicht. Es fehlt ein bestätigtes Nur-Konfig-Ergebnis auf einem bekannten Build — genau das liefert ein Messbericht.",
 "cp_title":"Apple CarPlay Vollbild auf Mercedes (NTG6 / HU6) — Open-Source-Forschung",
 "cp_desc":"Apple CarPlay Vollbild auf Mercedes MBUX NTG6 / HU6: was über die CarPlay-Projektionskonfiguration bekannt ist, die offenen Lücken, die Tools und wie man am eigenen Fahrzeug testet. Open Source, ohne Bezahlfreischaltung.",
 "cp_kw":"Apple CarPlay Vollbild Mercedes, CarPlay Vollbild NTG6, MBUX CarPlay Breitbild, carplay25.ini, HU6, Open Source",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay Vollbild auf Mercedes",
 "cp_lede":"Was über natives CarPlay-Vollbild auf NTG6 / HU6 bekannt ist, wo die offenen Lücken liegen und wie man hilft, sie zu schließen.",
 "cp_sec":"Was für CarPlay bekannt ist",
 "cp_intro":"Öffentliche CarPlay-Details sind spärlicher als bei Android Auto. Die CarPlay-Konfigurationsfelder zu bestätigen und ob die Konfiguration allein verbreitert, ist einer der wertvollsten offenen Beiträge.",
 "cp_warn":"Hier ist noch keine verifizierte reine Software-Methode für CarPlay-Vollbild veröffentlicht, und die CarPlay-Konfiguration ist weniger dokumentiert als Android Auto. Ein CarPlay-Messbericht würde das am meisten voranbringen.",
 "faq_heading":"Häufige Fragen",
 "tbl_field":"Feld","tbl_stock":"Werk","tbl_full":"Vollbild","tbl_meaning":"Bedeutung",
 "cp_tbl_item":"Element","cp_tbl_reported":"Gemeldet","cp_tbl_note":"Hinweis",
 "aa_q1":"Kann man Android Auto auf einem Mercedes NTG6 auf Vollbild bringen?",
 "aa_a1":"Auf manchen Builds, indem man die Android-Auto-Projektionskonfiguration ändert (Breite 1280 auf 1920, Dichte 360 auf 240, actualDensity 300 auf 200, Verhältnis 1.5 auf 1.0) und auf manchen Builds die UI-Rendering-Komponente patcht. Hier ist noch keine verifizierte, offen lizenzierte Methode veröffentlicht; pro Build am eigenen Fahrzeug testen.",
 "aa_q2":"In welchen Dateien stehen die Android-Auto-Projektionseinstellungen?",
 "aa_a2":"Berichte verweisen auf die Android-Auto-Konfigurationsdateien aap.ini und aap39.ini sowie eine Master-Vorlage auf der Head-Unit. Der genaue Pfad und ob die Konfiguration allein genügt, hängt vom Software-Build ab.",
 "aa_q3":"Muss ich das Fahrzeug für Android-Auto-Vollbild rooten?",
 "aa_a3":"Die Konfigurationsänderung braucht Schreibzugriff auf die Projektionskonfiguration einer Einheit, die Ihnen gehört. Eine völlig exploit-freie Alternative ist, Open-Source-Projektionssoftware auf einem externen Gerät zu betreiben, statt die werkseitige Head-Unit zu verändern.",
 "cp_q1":"Kann man Apple CarPlay auf einem Mercedes NTG6 auf Vollbild bringen?",
 "cp_a1":"Der Mechanismus dürfte dem von Android Auto entsprechen: eine Änderung der CarPlay-Projektionskonfiguration plus, auf manchen Builds, eine UI-Rendering-Änderung. Öffentliche CarPlay-Daten sind spärlicher. Hier ist noch keine verifizierte, offen lizenzierte Methode veröffentlicht.",
 "cp_q2":"In welcher Datei stehen die CarPlay-Projektionseinstellungen?",
 "cp_a2":"Berichte verweisen auf eine CarPlay-Konfigurationsdatei (carplay25.ini) auf der Head-Unit. Die genauen Auflösungen und ob die Konfiguration allein genügt, müssen pro Build noch bestätigt werden.",
 "cp_q3":"Gibt es einen exploit-freien Weg zu CarPlay-Vollbild?",
 "cp_a3":"Ja — Open-Source-Projektionssoftware (etwa auf einem Raspberry Pi mit CarPlay-Dongle) auf einem externen Gerät betreiben, in einer Auflösung, die Sie steuern, ohne die werkseitige Head-Unit zu verändern.",
 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Vollbild Apple CarPlay & Android Auto beim {name}",
 "m_lede":"Kann der {name} ({body}, {years}) die volle Breite seines MBUX-NTG6-/-HU6-Displays für die Handy-Projektion nutzen — ohne Nachrüst-Hardware?",
 "m_status":"Status — offene Frage. Hier ist für kein Modell eine verifizierte reine Software-Methode oder ein kompatibler HU6-Build veröffentlicht, auch nicht für den {name}. Vollbild hängt vom Head-Unit-Build ab, nicht vom Modellnamen.",
 "m_card1_t":"Gemeldete Änderung","m_card1_d":"Die Android-Auto-Projektion verbreitert sich Berichten zufolge von 1280 auf 1920 mit passenden Dichte- und Seitenverhältnis-Änderungen.",
 "m_card2_t":"Prüfen Sie Ihren {name}","m_card2_d":"Lesen Sie API-Level / Software-Build und vergleichen Sie mit der Kompatibilitätsmatrix.",
 "m_contrib_h":"Eine {name}-Messung beitragen",
 "m_contrib_d":"Das Nützlichste, was ein {name}-Besitzer beitragen kann, ist eine Messung vom eigenen Fahrzeug: Head-Unit-Build, aktuelle Projektionsgröße und ob eine umkehrbare Nur-Konfig-Änderung sie verbreitert. Nur Fakten.",
 "m_other":"Weitere NTG6 / HU6 Modelle",
 "m_q1":"Bekommt man Vollbild-CarPlay oder -Android-Auto beim Mercedes {name}?",
 "m_a1":"Es hängt von der verbauten Head-Unit und deren Software-Build ab, nicht vom Namen {name}. Hier ist noch keine verifizierte reine Software-Methode veröffentlicht.",
 "m_q2":"Hat mein {name} NTG6 / HU6?",
 "m_a2":"Nicht jeder {name} in {years} hat dieselbe Head-Unit. Lesen Sie API-Level und Software-Build; der Seriencode allein bestätigt es nicht.",
 "m_title":"Vollbild CarPlay & Android Auto beim Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"Ist natives Vollbild für Apple CarPlay und Android Auto beim Mercedes-Benz {name} ({codes}) mit MBUX NTG6 / HU6 möglich? Open-Source-Forschung und wie Sie Ihre Head-Unit prüfen.",
 "m_kw":"Mercedes {name} Vollbild CarPlay, {name} Android Auto Vollbild, {codes}, NTG6, HU6, MBUX, Projektion 1920, Open Source",
 "link_cp":"Apple CarPlay Vollbild","link_aa":"Android Auto Vollbild","link_status":"Live-Status","link_how":"So funktioniert's & Tools",
}

# --- French ---
S["fr"] = {
 "nav_home":"Accueil","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"Comment ça marche","nav_status":"Statut","nav_models":"Modèles","models_title":"Modèles Mercedes-Benz avec MBUX NTG6 / HU6 — CarPlay et Android Auto plein écran","models_desc":"Tous les modèles Mercedes-Benz pouvant avoir le MBUX NTG6 / HU6, au même endroit. Trouvez votre modèle, vérifiez la version logicielle de votre unité et voyez ce qui est déjà connu.","models_h1":"Trouvez votre modèle Mercedes-Benz","models_lede":"19 familles de modèles sont concernées — y compris les modèles absents de cette liste. Le nom du modèle ou l'année seuls ne confirment pas l'unité installée ; vérifiez votre version logicielle.",
 "contribute":"Contribuer","lang_label":"Langue",
 "footer_tag":"Recherche open-source indépendante sur le plein écran natif d'Apple CarPlay et Android Auto sur Mercedes-Benz MBUX NTG6 / HU6. Non affilié à Mercedes-Benz.",
 "footer_disc":"Documentation de niveau référence uniquement — aucun code d'exploitation, charge utile ni micrologiciel tiers. Travaillez uniquement sur du matériel vous appartenant.",
 "updated":"Dernière mise à jour","report_cta":"Signaler une mesure",
 "home_title":"Mercedes NTG6 / HU6 — Plein écran Apple CarPlay & Android Auto (Open Source)",
 "home_desc":"Recherche open-source sur le plein écran natif d'Apple CarPlay et Android Auto sur Mercedes-Benz MBUX NTG6 / HU6. Ce qui est possible, les outils nécessaires, un statut en direct et un index des modèles — sans activation payante, sans code d'exploitation.",
 "trust_pill":"Open source · sans activation payante",
 "home_sub":"Permettre à Apple CarPlay et Android Auto d'utiliser toute la largeur de l'écran MBUX d'origine — ouvertement, de façon reproductible, et sans payer 150–350 € d'activation.",
 "cta_how":"Comment ça marche","cta_github":"GitHub","cta_status":"Statut en direct",
 "stat1_lbl":"Modèles documentés","stat2_lbl":"Largeur cible (px)","stat3_lbl":"Plateformes couvertes","stat4_lbl":"Open source",
 "aa_title":"Mercedes Android Auto Plein Écran (NTG6 / HU6) — Recherche Open Source",
 "aa_desc":"Comment mettre Android Auto en plein écran sur MBUX NTG6 / HU6 : les valeurs de projection signalées (largeur 1280 à 1920, densité, ratio), les outils et comment tester sur un véhicule vous appartenant. Open source, sans activation payante.",
 "aa_kw":"Mercedes Android Auto plein écran, Android Auto plein écran NTG6, MBUX Android Auto large, aap.ini, displayWidth 1920, HU6, open source",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto Plein Écran",
 "aa_lede":"Utiliser toute la largeur de l'écran d'origine pour Android Auto sur NTG6 / HU6 — les valeurs signalées, les outils et comment le vérifier vous-même.",
 "aa_sec":"La configuration signalée",
 "aa_intro":"La projection d'origine est plus étroite que l'écran. Les retours de la communauté décrivent ces changements pour qu'Android Auto remplisse la largeur. À traiter comme une hypothèse à confirmer par build.",
 "aa_files":"Les réglages se trouveraient dans <code>aap.ini</code> / <code>aap39.ini</code> et un modèle maître. Générez et vérifiez les valeurs pour toute taille d'écran avec l'outil open-source.",
 "aa_step1_t":"Test config seule","aa_step1_d":"Essayez d'abord le changement réversible. Si la projection s'élargit avec la bonne densité, ce build n'a peut-être pas besoin de correctif binaire — le résultat ouvert le plus propre.",
 "aa_step2_t":"Vérification binaire","aa_step2_d":"Si la configuration ne suffit pas, un changement propre au build dans le composant de rendu de l'UI se localise par diff hors ligne.",
 "aa_step3_t":"Signalez-le","aa_step3_d":"Publiez un résultat caviardé, factuel uniquement, pour que d'autres avec le même build en profitent.",
 "aa_warn":"Aucune méthode logicielle vérifiée pour Android Auto plein écran n'est publiée ici. Il manque un résultat « config seule » confirmé sur un build connu — exactement ce que fournit un rapport de mesure.",
 "cp_title":"Apple CarPlay Plein Écran sur Mercedes (NTG6 / HU6) — Recherche Open Source",
 "cp_desc":"Apple CarPlay plein écran sur Mercedes MBUX NTG6 / HU6 : ce qu'on sait de la configuration de projection CarPlay, les lacunes ouvertes, les outils et comment tester sur un véhicule vous appartenant. Open source, sans activation payante.",
 "cp_kw":"Apple CarPlay plein écran Mercedes, CarPlay plein écran NTG6, MBUX CarPlay large, carplay25.ini, HU6, open source",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay Plein Écran sur Mercedes",
 "cp_lede":"Ce qu'on sait du CarPlay plein écran natif sur NTG6 / HU6, où sont les lacunes et comment aider à les combler.",
 "cp_sec":"Ce qu'on sait pour CarPlay",
 "cp_intro":"Les détails publics sur CarPlay sont plus rares que pour Android Auto. Confirmer les champs de configuration CarPlay et si la configuration seule élargit l'image est l'une des contributions ouvertes les plus précieuses.",
 "cp_warn":"Aucune méthode logicielle vérifiée pour CarPlay plein écran n'est publiée ici, et la configuration CarPlay est moins documentée qu'Android Auto. Un rapport de mesure CarPlay ferait le plus avancer le sujet.",
 "faq_heading":"Questions fréquentes",
 "tbl_field":"Champ","tbl_stock":"Origine","tbl_full":"Plein écran","tbl_meaning":"Signification",
 "cp_tbl_item":"Élément","cp_tbl_reported":"Signalé","cp_tbl_note":"Note",
 "aa_q1":"Peut-on mettre Android Auto en plein écran sur une Mercedes NTG6 ?",
 "aa_a1":"Sur certains builds, en changeant la configuration de projection Android Auto (largeur 1280 à 1920, densité 360 à 240, actualDensity 300 à 200, ratio 1.5 à 1.0) et, sur certains builds, en corrigeant le composant de rendu de l'UI. Aucune méthode vérifiée sous licence ouverte n'est publiée ici ; testez par build sur un véhicule vous appartenant.",
 "aa_q2":"Quels fichiers contiennent les réglages de projection Android Auto ?",
 "aa_a2":"Les retours pointent vers les fichiers de configuration Android Auto aap.ini et aap39.ini et un modèle maître sur l'unité. Le chemin exact et si la configuration seule suffit dépendent du build logiciel.",
 "aa_q3":"Dois-je rooter le véhicule pour Android Auto plein écran ?",
 "aa_a3":"Le changement de configuration nécessite un accès en écriture à la configuration de projection sur une unité vous appartenant. Une alternative totalement sans exploitation consiste à faire tourner un logiciel de projection open-source sur un appareil externe au lieu de modifier l'unité d'origine.",
 "cp_q1":"Peut-on mettre Apple CarPlay en plein écran sur une Mercedes NTG6 ?",
 "cp_a1":"Le mécanisme serait parallèle à celui d'Android Auto : un changement de configuration de projection CarPlay plus, sur certains builds, un changement de rendu de l'UI. Les données publiques CarPlay sont plus rares. Aucune méthode vérifiée sous licence ouverte n'est publiée ici.",
 "cp_q2":"Quel fichier contient les réglages de projection CarPlay ?",
 "cp_a2":"Les retours pointent vers un fichier de configuration CarPlay (carplay25.ini) sur l'unité. Les résolutions exactes et si la configuration seule suffit restent à confirmer par build.",
 "cp_q3":"Existe-t-il un moyen sans exploitation d'obtenir CarPlay plein écran ?",
 "cp_a3":"Oui — faire tourner un logiciel de projection open-source (par exemple sur un Raspberry Pi avec un dongle CarPlay) sur un appareil externe, à une résolution que vous contrôlez, sans modifier l'unité d'origine.",
 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Plein écran Apple CarPlay & Android Auto sur le {name}",
 "m_lede":"Le {name} ({body}, {years}) peut-il utiliser toute la largeur de son écran MBUX NTG6 / HU6 pour la projection téléphone — sans matériel tiers ?",
 "m_status":"Statut — question ouverte. Aucune méthode logicielle vérifiée ni build HU6 compatible n'est publié ici pour aucun modèle, {name} compris. Le plein écran dépend du build de l'unité, pas du nom du modèle.",
 "m_card1_t":"Changement signalé","m_card1_d":"La projection Android Auto passerait de 1280 à 1920 avec des changements de densité et de ratio correspondants.",
 "m_card2_t":"Vérifiez votre {name}","m_card2_d":"Lisez votre niveau d'API / build logiciel et comparez avec la matrice de compatibilité.",
 "m_contrib_h":"Contribuer une mesure {name}",
 "m_contrib_d":"Le plus utile qu'un propriétaire de {name} puisse apporter est une mesure de son propre véhicule : build de l'unité, taille de projection actuelle et si un changement réversible « config seule » l'élargit. Des faits uniquement.",
 "m_other":"Autres modèles NTG6 / HU6",
 "m_q1":"Peut-on obtenir CarPlay ou Android Auto plein écran sur la Mercedes {name} ?",
 "m_a1":"Cela dépend de l'unité installée et de son build logiciel, pas du nom {name}. Aucune méthode logicielle vérifiée n'est publiée ici.",
 "m_q2":"Mon {name} a-t-il NTG6 / HU6 ?",
 "m_a2":"Tous les {name} de {years} n'ont pas la même unité. Lisez votre niveau d'API et build logiciel ; le code de série seul ne le confirme pas.",
 "m_title":"Plein écran CarPlay & Android Auto sur la Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"Le plein écran natif Apple CarPlay et Android Auto est-il possible sur la Mercedes-Benz {name} ({codes}) avec MBUX NTG6 / HU6 ? Recherche open-source et comment vérifier votre unité.",
 "m_kw":"Mercedes {name} plein écran CarPlay, {name} Android Auto plein écran, {codes}, NTG6, HU6, MBUX, projection 1920, open source",
 "link_cp":"Apple CarPlay plein écran","link_aa":"Android Auto plein écran","link_status":"Statut en direct","link_how":"Comment ça marche & outils",
}

# --- Italian ---
S["it"] = {
 "nav_home":"Home","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"Come funziona","nav_status":"Stato","nav_models":"Modelli","models_title":"Modelli Mercedes-Benz con MBUX NTG6 / HU6 — CarPlay e Android Auto a schermo intero","models_desc":"Tutti i modelli Mercedes-Benz che possono avere MBUX NTG6 / HU6, in un unico posto. Trova il tuo modello, controlla la versione software della tua unità e scopri cosa si sa finora.","models_h1":"Trova il tuo modello Mercedes-Benz","models_lede":"19 famiglie di modelli sono in ambito, inclusi i modelli non elencati qui. Nome del modello o anno da soli non confermano l'unità installata; controlla la tua versione software.",
 "contribute":"Contribuisci","lang_label":"Lingua",
 "footer_tag":"Ricerca open-source indipendente sullo schermo intero nativo di Apple CarPlay e Android Auto su Mercedes-Benz MBUX NTG6 / HU6. Non affiliata a Mercedes-Benz.",
 "footer_disc":"Solo documentazione a livello di riferimento — nessun codice exploit, payload o firmware di terze parti. Lavora solo su hardware di tua proprietà.",
 "updated":"Ultimo aggiornamento","report_cta":"Segnala una misurazione",
 "home_title":"Mercedes NTG6 / HU6 — Apple CarPlay & Android Auto a Schermo Intero (Open Source)",
 "home_desc":"Ricerca open-source sullo schermo intero nativo di Apple CarPlay e Android Auto su Mercedes-Benz MBUX NTG6 / HU6. Cosa è possibile, gli strumenti necessari, uno stato live e un indice dei modelli — senza attivazione a pagamento, senza codice exploit.",
 "trust_pill":"Open source · nessuna attivazione a pagamento",
 "home_sub":"Fai usare ad Apple CarPlay e Android Auto l'intera larghezza del display MBUX di fabbrica — in modo aperto, riproducibile e senza pagare 150–350 € di attivazione.",
 "cta_how":"Come funziona","cta_github":"GitHub","cta_status":"Stato live",
 "stat1_lbl":"Modelli documentati","stat2_lbl":"Larghezza target (px)","stat3_lbl":"Piattaforme coperte","stat4_lbl":"Open source",
 "aa_title":"Mercedes Android Auto a Schermo Intero (NTG6 / HU6) — Ricerca Open Source",
 "aa_desc":"Come portare Android Auto a schermo intero su MBUX NTG6 / HU6: i valori di proiezione segnalati (larghezza 1280 a 1920, densità, aspetto), gli strumenti e come testare su un'auto di tua proprietà. Open source, senza attivazione a pagamento.",
 "aa_kw":"Mercedes Android Auto schermo intero, Android Auto schermo intero NTG6, MBUX Android Auto widescreen, aap.ini, displayWidth 1920, HU6, open source",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto a Schermo Intero",
 "aa_lede":"Usare l'intera larghezza del display di fabbrica per Android Auto su NTG6 / HU6 — i valori segnalati, gli strumenti e come verificarlo da solo.",
 "aa_sec":"La configurazione segnalata",
 "aa_intro":"La proiezione di fabbrica è più stretta del display. Le segnalazioni della community descrivono queste modifiche per far riempire la larghezza ad Android Auto. Trattale come un'ipotesi da confermare per build.",
 "aa_files":"Le impostazioni risiederebbero in <code>aap.ini</code> / <code>aap39.ini</code> e in un template principale. Genera e verifica i valori per qualsiasi dimensione del display con lo strumento open-source.",
 "aa_step1_t":"Test solo-config","aa_step1_d":"Prova prima la modifica reversibile. Se la proiezione si allarga con la densità corretta, quel build potrebbe non richiedere una patch binaria — il risultato aperto più pulito.",
 "aa_step2_t":"Verifica binaria","aa_step2_d":"Se la configurazione non basta, una modifica specifica del build al componente di rendering dell'UI si individua con un diff offline.",
 "aa_step3_t":"Segnalalo","aa_step3_d":"Pubblica un risultato oscurato, solo fatti, così altri con lo stesso build ne beneficiano.",
 "aa_warn":"Qui non è ancora pubblicato alcun metodo software verificato per lo schermo intero di Android Auto. Manca un risultato solo-config confermato su un build noto — esattamente ciò che fornisce un report di misurazione.",
 "cp_title":"Apple CarPlay a Schermo Intero su Mercedes (NTG6 / HU6) — Ricerca Open Source",
 "cp_desc":"Apple CarPlay a schermo intero su Mercedes MBUX NTG6 / HU6: cosa si sa della configurazione di proiezione CarPlay, le lacune aperte, gli strumenti e come testare su un'auto di tua proprietà. Open source, senza attivazione a pagamento.",
 "cp_kw":"Apple CarPlay schermo intero Mercedes, CarPlay schermo intero NTG6, MBUX CarPlay widescreen, carplay25.ini, HU6, open source",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay a Schermo Intero su Mercedes",
 "cp_lede":"Cosa si sa del CarPlay nativo a schermo intero su NTG6 / HU6, dove sono le lacune e come aiutare a colmarle.",
 "cp_sec":"Cosa si sa per CarPlay",
 "cp_intro":"I dettagli pubblici su CarPlay sono più scarsi rispetto ad Android Auto. Confermare i campi di configurazione CarPlay e se la sola configurazione allarga l'immagine è uno dei contributi aperti più preziosi.",
 "cp_warn":"Qui non è ancora pubblicato alcun metodo software verificato per lo schermo intero di CarPlay, e la configurazione CarPlay è meno documentata di Android Auto. Un report di misurazione CarPlay farebbe avanzare di più il tema.",
 "faq_heading":"Domande frequenti",
 "tbl_field":"Campo","tbl_stock":"Fabbrica","tbl_full":"Schermo intero","tbl_meaning":"Significato",
 "cp_tbl_item":"Elemento","cp_tbl_reported":"Segnalato","cp_tbl_note":"Nota",
 "aa_q1":"Si può mettere Android Auto a schermo intero su una Mercedes NTG6?",
 "aa_a1":"Su alcuni build, cambiando la configurazione di proiezione di Android Auto (larghezza 1280 a 1920, densità 360 a 240, actualDensity 300 a 200, aspetto 1.5 a 1.0) e, su alcuni build, applicando una patch al componente di rendering dell'UI. Qui non è pubblicato alcun metodo verificato con licenza aperta; testa per build su un'auto di tua proprietà.",
 "aa_q2":"Quali file contengono le impostazioni di proiezione di Android Auto?",
 "aa_a2":"Le segnalazioni indicano i file di configurazione di Android Auto aap.ini e aap39.ini e un template principale sull'unità. Il percorso esatto e se la sola configurazione basti dipendono dal build software.",
 "aa_q3":"Devo fare il root dell'auto per Android Auto a schermo intero?",
 "aa_a3":"La modifica della configurazione richiede accesso in scrittura alla configurazione di proiezione su un'unità di tua proprietà. Un'alternativa del tutto priva di exploit è far girare software di proiezione open-source su un dispositivo esterno invece di modificare l'unità di fabbrica.",
 "cp_q1":"Si può mettere Apple CarPlay a schermo intero su una Mercedes NTG6?",
 "cp_a1":"Si ritiene che il meccanismo sia parallelo a quello di Android Auto: una modifica della configurazione di proiezione CarPlay più, su alcuni build, una modifica del rendering dell'UI. I dati pubblici su CarPlay sono più scarsi. Qui non è pubblicato alcun metodo verificato con licenza aperta.",
 "cp_q2":"Quale file contiene le impostazioni di proiezione di CarPlay?",
 "cp_a2":"Le segnalazioni indicano un file di configurazione CarPlay (carplay25.ini) sull'unità. Le risoluzioni esatte e se la sola configurazione basti restano da confermare per build.",
 "cp_q3":"Esiste un modo senza exploit per avere CarPlay a schermo intero?",
 "cp_a3":"Sì — far girare software di proiezione open-source (ad esempio su un Raspberry Pi con un dongle CarPlay) su un dispositivo esterno, a una risoluzione che controlli tu, senza modificare l'unità di fabbrica.",
 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Apple CarPlay & Android Auto a Schermo Intero sulla {name}",
 "m_lede":"La {name} ({body}, {years}) può usare l'intera larghezza del suo display MBUX NTG6 / HU6 per la proiezione del telefono — senza hardware aftermarket?",
 "m_status":"Stato — questione aperta. Qui non è pubblicato alcun metodo software verificato né build HU6 compatibile per alcun modello, {name} inclusa. Lo schermo intero dipende dal build dell'unità, non dal nome del modello.",
 "m_card1_t":"Modifica segnalata","m_card1_d":"La proiezione di Android Auto passerebbe da 1280 a 1920 con corrispondenti cambi di densità e aspetto.",
 "m_card2_t":"Controlla la tua {name}","m_card2_d":"Leggi il livello API / build software e confronta con la matrice di compatibilità.",
 "m_contrib_h":"Contribuisci una misurazione {name}",
 "m_contrib_d":"La cosa più utile che un proprietario di {name} può aggiungere è una misurazione dalla propria auto: build dell'unità, dimensione attuale della proiezione e se una modifica reversibile solo-config la allarga. Solo fatti.",
 "m_other":"Altri modelli NTG6 / HU6",
 "m_q1":"Si può avere CarPlay o Android Auto a schermo intero sulla Mercedes {name}?",
 "m_a1":"Dipende dall'unità installata e dal suo build software, non dal nome {name}. Qui non è pubblicato alcun metodo software verificato.",
 "m_q2":"La mia {name} ha NTG6 / HU6?",
 "m_a2":"Non tutte le {name} di {years} montano la stessa unità. Leggi il livello API e il build software; il codice di serie da solo non lo conferma.",
 "m_title":"CarPlay & Android Auto a Schermo Intero sulla Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"Lo schermo intero nativo di Apple CarPlay e Android Auto è possibile sulla Mercedes-Benz {name} ({codes}) con MBUX NTG6 / HU6? Ricerca open-source e come controllare la tua unità.",
 "m_kw":"Mercedes {name} schermo intero CarPlay, {name} Android Auto schermo intero, {codes}, NTG6, HU6, MBUX, proiezione 1920, open source",
 "link_cp":"Apple CarPlay schermo intero","link_aa":"Android Auto schermo intero","link_status":"Stato live","link_how":"Come funziona & strumenti",
}

# --- Spanish ---
S["es"] = {
 "nav_home":"Inicio","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"Cómo funciona","nav_status":"Estado","nav_models":"Modelos","models_title":"Modelos Mercedes-Benz con MBUX NTG6 / HU6 — CarPlay y Android Auto a pantalla completa","models_desc":"Todos los modelos Mercedes-Benz que pueden tener MBUX NTG6 / HU6, en un solo lugar. Encuentra tu modelo, comprueba la versión de software de tu unidad y mira qué se sabe hasta ahora.","models_h1":"Encuentra tu modelo Mercedes-Benz","models_lede":"Hay 19 familias de modelos en el alcance, incluidos los modelos que no aparecen aquí. El nombre del modelo o el año por sí solos no confirman la unidad instalada; comprueba tu versión de software.",
 "contribute":"Contribuir","lang_label":"Idioma",
 "footer_tag":"Investigación independiente de código abierto sobre pantalla completa nativa de Apple CarPlay y Android Auto en Mercedes-Benz MBUX NTG6 / HU6. No afiliado a Mercedes-Benz.",
 "footer_disc":"Solo documentación de nivel de referencia — sin código de exploit, cargas útiles ni firmware de terceros. Trabaja solo en hardware de tu propiedad.",
 "updated":"Última actualización","report_cta":"Informar una medición",
 "home_title":"Mercedes NTG6 / HU6 — Pantalla Completa Apple CarPlay y Android Auto (Open Source)",
 "home_desc":"Investigación de código abierto sobre pantalla completa nativa de Apple CarPlay y Android Auto en Mercedes-Benz MBUX NTG6 / HU6. Qué es posible, las herramientas necesarias, un estado en vivo y un índice de modelos — sin activación de pago, sin código de exploit.",
 "trust_pill":"Código abierto · sin activación de pago",
 "home_sub":"Haz que Apple CarPlay y Android Auto usen todo el ancho de la pantalla MBUX de fábrica — de forma abierta, reproducible y sin pagar 150–350 € de activación.",
 "cta_how":"Cómo funciona","cta_github":"GitHub","cta_status":"Estado en vivo",
 "stat1_lbl":"Modelos documentados","stat2_lbl":"Ancho objetivo (px)","stat3_lbl":"Plataformas cubiertas","stat4_lbl":"Código abierto",
 "aa_title":"Mercedes Android Auto Pantalla Completa (NTG6 / HU6) — Investigación Open Source",
 "aa_desc":"Cómo poner Android Auto a pantalla completa en MBUX NTG6 / HU6: los valores de proyección reportados (ancho 1280 a 1920, densidad, relación), las herramientas y cómo probar en un coche de tu propiedad. Código abierto, sin activación de pago.",
 "aa_kw":"Mercedes Android Auto pantalla completa, Android Auto pantalla completa NTG6, MBUX Android Auto panorámico, aap.ini, displayWidth 1920, HU6, código abierto",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto Pantalla Completa",
 "aa_lede":"Usar todo el ancho de la pantalla de fábrica para Android Auto en NTG6 / HU6 — los valores reportados, las herramientas y cómo verificarlo tú mismo.",
 "aa_sec":"La configuración reportada",
 "aa_intro":"La proyección de fábrica es más estrecha que la pantalla. Los reportes de la comunidad describen estos cambios para que Android Auto llene el ancho. Trátalos como una hipótesis a confirmar por build.",
 "aa_files":"Los ajustes estarían en <code>aap.ini</code> / <code>aap39.ini</code> y una plantilla maestra. Genera y verifica valores para cualquier tamaño de pantalla con la herramienta de código abierto.",
 "aa_step1_t":"Prueba solo-config","aa_step1_d":"Prueba primero el cambio reversible. Si la proyección se ensancha con la densidad correcta, ese build quizá no necesite parche binario — el resultado abierto más limpio.",
 "aa_step2_t":"Comprobación binaria","aa_step2_d":"Si la configuración no basta, un cambio específico del build en el componente de renderizado de la UI se localiza con un diff sin conexión.",
 "aa_step3_t":"Repórtalo","aa_step3_d":"Publica un resultado redactado, solo hechos, para que otros con el mismo build se beneficien.",
 "aa_warn":"Aquí aún no se publica ningún método de software verificado para pantalla completa de Android Auto. Falta un resultado solo-config confirmado en un build conocido — justo lo que aporta un informe de medición.",
 "cp_title":"Apple CarPlay Pantalla Completa en Mercedes (NTG6 / HU6) — Investigación Open Source",
 "cp_desc":"Apple CarPlay a pantalla completa en Mercedes MBUX NTG6 / HU6: qué se sabe de la configuración de proyección CarPlay, las lagunas abiertas, las herramientas y cómo probar en un coche de tu propiedad. Código abierto, sin activación de pago.",
 "cp_kw":"Apple CarPlay pantalla completa Mercedes, CarPlay pantalla completa NTG6, MBUX CarPlay panorámico, carplay25.ini, HU6, código abierto",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay Pantalla Completa en Mercedes",
 "cp_lede":"Qué se sabe del CarPlay a pantalla completa nativo en NTG6 / HU6, dónde están las lagunas y cómo ayudar a cerrarlas.",
 "cp_sec":"Qué se sabe para CarPlay",
 "cp_intro":"Los detalles públicos de CarPlay son más escasos que los de Android Auto. Confirmar los campos de configuración CarPlay y si la configuración por sí sola ensancha la imagen es una de las contribuciones abiertas más valiosas.",
 "cp_warn":"Aquí aún no se publica ningún método de software verificado para pantalla completa de CarPlay, y la configuración CarPlay está menos documentada que Android Auto. Un informe de medición CarPlay sería lo que más avanzaría el tema.",
 "faq_heading":"Preguntas frecuentes",
 "tbl_field":"Campo","tbl_stock":"Fábrica","tbl_full":"Pantalla completa","tbl_meaning":"Significado",
 "cp_tbl_item":"Elemento","cp_tbl_reported":"Reportado","cp_tbl_note":"Nota",
 "aa_q1":"¿Se puede poner Android Auto a pantalla completa en un Mercedes NTG6?",
 "aa_a1":"En algunos builds, cambiando la configuración de proyección de Android Auto (ancho 1280 a 1920, densidad 360 a 240, actualDensity 300 a 200, relación 1.5 a 1.0) y, en algunos builds, parcheando el componente de renderizado de la UI. Aquí no se publica ningún método verificado con licencia abierta; prueba por build en un coche de tu propiedad.",
 "aa_q2":"¿Qué archivos contienen los ajustes de proyección de Android Auto?",
 "aa_a2":"Los reportes apuntan a los archivos de configuración de Android Auto aap.ini y aap39.ini y una plantilla maestra en la unidad. La ruta exacta y si la configuración por sí sola basta dependen del build de software.",
 "aa_q3":"¿Necesito rootear el coche para Android Auto a pantalla completa?",
 "aa_a3":"El cambio de configuración necesita acceso de escritura a la configuración de proyección en una unidad de tu propiedad. Una alternativa totalmente libre de exploits es ejecutar software de proyección de código abierto en un dispositivo externo en lugar de modificar la unidad de fábrica.",
 "cp_q1":"¿Se puede poner Apple CarPlay a pantalla completa en un Mercedes NTG6?",
 "cp_a1":"Se cree que el mecanismo es paralelo al de Android Auto: un cambio en la configuración de proyección CarPlay más, en algunos builds, un cambio de renderizado de la UI. Los datos públicos de CarPlay son más escasos. Aquí no se publica ningún método verificado con licencia abierta.",
 "cp_q2":"¿Qué archivo contiene los ajustes de proyección de CarPlay?",
 "cp_a2":"Los reportes apuntan a un archivo de configuración CarPlay (carplay25.ini) en la unidad. Las resoluciones exactas y si la configuración por sí sola basta aún deben confirmarse por build.",
 "cp_q3":"¿Hay una forma sin exploits de obtener CarPlay a pantalla completa?",
 "cp_a3":"Sí — ejecutar software de proyección de código abierto (por ejemplo en una Raspberry Pi con un dongle CarPlay) en un dispositivo externo, a una resolución que controlas tú, sin modificar la unidad de fábrica.",
 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Pantalla completa Apple CarPlay y Android Auto en el {name}",
 "m_lede":"¿Puede el {name} ({body}, {years}) usar todo el ancho de su pantalla MBUX NTG6 / HU6 para la proyección del teléfono — sin hardware de terceros?",
 "m_status":"Estado — pregunta abierta. Aquí no se publica ningún método de software verificado ni build HU6 compatible para ningún modelo, el {name} incluido. La pantalla completa depende del build de la unidad, no del nombre del modelo.",
 "m_card1_t":"Cambio reportado","m_card1_d":"La proyección de Android Auto pasaría de 1280 a 1920 con cambios correspondientes de densidad y relación.",
 "m_card2_t":"Comprueba tu {name}","m_card2_d":"Lee tu nivel de API / build de software y compara con la matriz de compatibilidad.",
 "m_contrib_h":"Contribuye una medición del {name}",
 "m_contrib_d":"Lo más útil que un propietario de {name} puede aportar es una medición de su propio coche: build de la unidad, tamaño de proyección actual y si un cambio reversible solo-config la ensancha. Solo hechos.",
 "m_other":"Otros modelos NTG6 / HU6",
 "m_q1":"¿Se puede obtener CarPlay o Android Auto a pantalla completa en el Mercedes {name}?",
 "m_a1":"Depende de la unidad instalada y su build de software, no del nombre {name}. Aquí no se publica ningún método de software verificado.",
 "m_q2":"¿Mi {name} tiene NTG6 / HU6?",
 "m_a2":"No todos los {name} de {years} llevan la misma unidad. Lee tu nivel de API y build de software; el código de serie por sí solo no lo confirma.",
 "m_title":"Pantalla completa CarPlay y Android Auto en el Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"¿Es posible la pantalla completa nativa de Apple CarPlay y Android Auto en el Mercedes-Benz {name} ({codes}) con MBUX NTG6 / HU6? Investigación de código abierto y cómo comprobar tu unidad.",
 "m_kw":"Mercedes {name} pantalla completa CarPlay, {name} Android Auto pantalla completa, {codes}, NTG6, HU6, MBUX, proyección 1920, código abierto",
 "link_cp":"Apple CarPlay pantalla completa","link_aa":"Android Auto pantalla completa","link_status":"Estado en vivo","link_how":"Cómo funciona y herramientas",
}

# --- Romanian ---
S["ro"] = {
 "nav_home":"Acasă","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"Cum funcționează","nav_status":"Status","nav_models":"Modele","models_title":"Modele Mercedes-Benz cu MBUX NTG6 / HU6 — CarPlay și Android Auto pe tot ecranul","models_desc":"Toate modelele Mercedes-Benz care pot avea MBUX NTG6 / HU6, într-un singur loc. Găsește-ți modelul, verifică versiunea de software a unității tale și vezi ce se știe până acum.","models_h1":"Găsește-ți modelul Mercedes-Benz","models_lede":"19 familii de modele sunt vizate aici — inclusiv modele care nu apar în listă. Numele modelului sau anul, singure, nu confirmă unitatea instalată; verifică versiunea de software.",
 "contribute":"Contribuie","lang_label":"Limbă",
 "footer_tag":"Cercetare independentă open-source despre afișarea nativă pe tot ecranul pentru Apple CarPlay și Android Auto pe Mercedes-Benz MBUX NTG6 / HU6. Neafiliată cu Mercedes-Benz.",
 "footer_disc":"Doar documentație la nivel de referință — fără cod de exploit, payload-uri sau firmware terț. Lucrează doar pe hardware pe care îl deții.",
 "updated":"Ultima actualizare","report_cta":"Trimite o măsurătoare",
 "home_title":"Mercedes NTG6 / HU6 — Apple CarPlay & Android Auto pe Tot Ecranul (Open Source)",
 "home_desc":"Cercetare open-source despre afișarea nativă pe tot ecranul pentru Apple CarPlay și Android Auto pe Mercedes-Benz MBUX NTG6 / HU6. Ce e posibil, ce unelte sunt necesare, status live și index de modele — fără activare plătită, fără cod de exploit.",
 "trust_pill":"Open source · fără activare plătită",
 "home_sub":"Fă ca Apple CarPlay și Android Auto să folosească toată lățimea ecranului MBUX din fabrică — deschis, reproductibil și fără să plătești 150–350 € pentru activare.",
 "cta_how":"Cum funcționează","cta_github":"GitHub","cta_status":"Status live",
 "stat1_lbl":"Modele documentate","stat2_lbl":"Lățime țintă (px)","stat3_lbl":"Platforme acoperite","stat4_lbl":"Open source",
 "aa_title":"Mercedes Android Auto pe Tot Ecranul (NTG6 / HU6) — Cercetare Open Source",
 "aa_desc":"Cum pui Android Auto pe tot ecranul pe MBUX NTG6 / HU6: valorile de proiecție raportate (lățime 1280 la 1920, densitate, aspect), uneltele și cum testezi pe o mașină pe care o deții. Open source, fără activare plătită.",
 "aa_kw":"Mercedes Android Auto tot ecranul, Android Auto tot ecranul NTG6, MBUX Android Auto widescreen, aap.ini, displayWidth 1920, HU6, open source",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto pe Tot Ecranul",
 "aa_lede":"Folosirea întregii lățimi a ecranului din fabrică pentru Android Auto pe NTG6 / HU6 — valorile raportate, uneltele și cum verifici singur.",
 "aa_sec":"Configurația raportată",
 "aa_intro":"Proiecția din fabrică e mai îngustă decât ecranul. Rapoartele comunității descriu aceste schimbări, făcute pentru ca Android Auto să umple lățimea. Tratează-le ca o ipoteză de confirmat per build.",
 "aa_files":"Setările ar fi în <code>aap.ini</code> / <code>aap39.ini</code> și un șablon principal. Generează și verifică valorile pentru orice dimensiune de ecran cu unealta open-source.",
 "aa_step1_t":"Test doar-config","aa_step1_d":"Întâi încearcă schimbarea reversibilă. Dacă proiecția se lărgește cu densitatea corectă, s-ar putea ca acel build să nu aibă nevoie de un patch binar — cel mai curat rezultat deschis.",
 "aa_step2_t":"Verificare binară","aa_step2_d":"Dacă doar configurația nu ajunge, o schimbare specifică build-ului în componenta de randare a UI se localizează prin diff offline.",
 "aa_step3_t":"Raportează","aa_step3_d":"Publică un rezultat redactat, doar fapte, ca alții cu același build să beneficieze.",
 "aa_warn":"Aici nu e publicată încă nicio metodă software verificată pentru Android Auto pe tot ecranul. Lipsește un rezultat doar-config confirmat pe un build cunoscut — exact ce oferă un raport de măsurătoare.",
 "cp_title":"Apple CarPlay pe Tot Ecranul pe Mercedes (NTG6 / HU6) — Cercetare Open Source",
 "cp_desc":"Apple CarPlay pe tot ecranul pe Mercedes MBUX NTG6 / HU6: ce se știe despre configurația de proiecție CarPlay, golurile deschise, uneltele și cum testezi pe o mașină pe care o deții. Open source, fără activare plătită.",
 "cp_kw":"Apple CarPlay tot ecranul Mercedes, CarPlay tot ecranul NTG6, MBUX CarPlay widescreen, carplay25.ini, HU6, open source",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay pe Tot Ecranul pe Mercedes",
 "cp_lede":"Ce se știe despre CarPlay nativ pe tot ecranul pe NTG6 / HU6, unde sunt golurile și cum poți ajuta să le închidem.",
 "cp_sec":"Ce se știe pentru CarPlay",
 "cp_intro":"Detaliile publice despre CarPlay sunt mai puține decât la Android Auto. Confirmarea câmpurilor de configurație CarPlay și dacă doar configurația lărgește imaginea e una dintre cele mai valoroase contribuții deschise.",
 "cp_warn":"Aici nu e publicată încă nicio metodă software verificată pentru CarPlay pe tot ecranul, iar configurația CarPlay e mai puțin documentată decât Android Auto. Un raport de măsurătoare CarPlay ar mișca cel mai mult subiectul.",
 "faq_heading":"Întrebări frecvente",
 "tbl_field":"Câmp","tbl_stock":"Fabrică","tbl_full":"Tot ecranul","tbl_meaning":"Semnificație",
 "cp_tbl_item":"Element","cp_tbl_reported":"Raportat","cp_tbl_note":"Notă",
 "aa_q1":"Se poate pune Android Auto pe tot ecranul pe un Mercedes NTG6?",
 "aa_a1":"Pe unele build-uri, schimbând configurația de proiecție Android Auto (lățime 1280 la 1920, densitate 360 la 240, actualDensity 300 la 200, aspect 1.5 la 1.0) și, pe unele build-uri, aplicând patch componentei de randare a UI. Aici nu e publicată nicio metodă verificată cu licență deschisă; testează per build pe o mașină pe care o deții.",
 "aa_q2":"Ce fișiere conțin setările de proiecție Android Auto?",
 "aa_a2":"Rapoartele indică fișierele de configurație Android Auto aap.ini și aap39.ini și un șablon principal pe unitate. Calea exactă și dacă doar configurația ajunge depind de build-ul software.",
 "aa_q3":"Trebuie să fac root la mașină pentru Android Auto pe tot ecranul?",
 "aa_a3":"Schimbarea configurației necesită acces de scriere la configurația de proiecție pe o unitate pe care o deții. O alternativă complet fără exploit e să rulezi software de proiecție open-source pe un dispozitiv extern, în loc să modifici unitatea din fabrică.",
 "cp_q1":"Se poate pune Apple CarPlay pe tot ecranul pe un Mercedes NTG6?",
 "cp_a1":"Se crede că mecanismul e similar cu Android Auto: o schimbare a configurației de proiecție CarPlay plus, pe unele build-uri, o schimbare de randare a UI. Datele publice despre CarPlay sunt mai puține. Aici nu e publicată nicio metodă verificată cu licență deschisă.",
 "cp_q2":"Ce fișier conține setările de proiecție CarPlay?",
 "cp_a2":"Rapoartele indică un fișier de configurație CarPlay (carplay25.ini) pe unitate. Rezoluțiile exacte și dacă doar configurația ajunge rămân de confirmat per build.",
 "cp_q3":"Există o cale fără exploit pentru CarPlay pe tot ecranul?",
 "cp_a3":"Da — rulezi software de proiecție open-source (de exemplu pe un Raspberry Pi cu un dongle CarPlay) pe un dispozitiv extern, la o rezoluție pe care o controlezi, fără să modifici unitatea din fabrică.",
 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Apple CarPlay & Android Auto pe Tot Ecranul pe {name}",
 "m_lede":"Poate {name} ({body}, {years}) să folosească toată lățimea ecranului MBUX NTG6 / HU6 pentru proiecția telefonului — fără hardware aftermarket?",
 "m_status":"Status — întrebare deschisă. Aici nu e publicată nicio metodă software verificată și niciun build HU6 compatibil pentru vreun model, inclusiv {name}. Afișarea pe tot ecranul depinde de build-ul unității, nu de numele modelului.",
 "m_card1_t":"Schimbarea raportată","m_card1_d":"Proiecția Android Auto s-ar lărgi de la 1280 la 1920 cu schimbări corespunzătoare de densitate și aspect.",
 "m_card2_t":"Verifică-ți {name}","m_card2_d":"Citește nivelul API / build-ul software și compară cu matricea de compatibilitate.",
 "m_contrib_h":"Contribuie o măsurătoare pentru {name}",
 "m_contrib_d":"Cel mai util lucru pe care un proprietar de {name} îl poate adăuga e o măsurătoare de pe propria mașină: build-ul unității, dimensiunea actuală a proiecției și dacă o schimbare reversibilă doar-config o lărgește. Doar fapte.",
 "m_other":"Alte modele NTG6 / HU6",
 "m_q1":"Se poate obține CarPlay sau Android Auto pe tot ecranul pe Mercedes {name}?",
 "m_a1":"Depinde de unitatea instalată și build-ul ei software, nu de numele {name}. Aici nu e publicată nicio metodă software verificată.",
 "m_q2":"Are {name}-ul meu NTG6 / HU6?",
 "m_a2":"Nu toate mașinile {name} din {years} au aceeași unitate. Citește nivelul API și build-ul software; codul de serie singur nu confirmă.",
 "m_title":"CarPlay & Android Auto pe Tot Ecranul pe Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"Este posibilă afișarea nativă pe tot ecranul pentru Apple CarPlay și Android Auto pe Mercedes-Benz {name} ({codes}) cu MBUX NTG6 / HU6? Cercetare open-source și cum îți verifici unitatea.",
 "m_kw":"Mercedes {name} CarPlay tot ecranul, {name} Android Auto tot ecranul, {codes}, NTG6, HU6, MBUX, proiecție 1920, open source",
 "link_cp":"Apple CarPlay pe tot ecranul","link_aa":"Android Auto pe tot ecranul","link_status":"Status live","link_how":"Cum funcționează & unelte",
}

# --- Russian ---
S["ru"] = {
 "nav_home":"Главная","nav_aa":"Android Auto","nav_cp":"CarPlay","nav_how":"Как это работает","nav_status":"Статус","nav_models":"Модели","models_title":"Модели Mercedes-Benz с MBUX NTG6 / HU6 — CarPlay и Android Auto на весь экран","models_desc":"Все модели Mercedes-Benz, которые могут иметь MBUX NTG6 / HU6, в одном месте. Найдите свою модель, проверьте версию ПО головного устройства и узнайте, что уже известно.","models_h1":"Найдите свою модель Mercedes-Benz","models_lede":"В сферу охвата входят 19 семейств моделей — включая модели, отсутствующие в списке. Название модели или год сами по себе не подтверждают установленное устройство; проверьте версию ПО.",
 "contribute":"Участвовать","lang_label":"Язык",
 "footer_tag":"Независимое открытое исследование нативного полноэкранного Apple CarPlay и Android Auto на Mercedes-Benz MBUX NTG6 / HU6. Не связано с Mercedes-Benz.",
 "footer_disc":"Только документация справочного уровня — без кода эксплойтов, полезной нагрузки и стороннего прошивки. Работайте только на своём оборудовании.",
 "updated":"Обновлено","report_cta":"Отправить замер",
 "home_title":"Mercedes NTG6 / HU6 — Полноэкранный Apple CarPlay и Android Auto (Open Source)",
 "home_desc":"Открытое исследование нативного полноэкранного Apple CarPlay и Android Auto на Mercedes-Benz MBUX NTG6 / HU6. Что возможно, какие нужны инструменты, статус в реальном времени и индекс моделей — без платной активации, без кода эксплойтов.",
 "trust_pill":"Open source · без платной активации",
 "home_sub":"Заставьте Apple CarPlay и Android Auto использовать всю ширину штатного экрана MBUX — открыто, воспроизводимо и без оплаты 150–350 € за активацию.",
 "cta_how":"Как это работает","cta_github":"GitHub","cta_status":"Статус в реальном времени",
 "stat1_lbl":"Задокументировано моделей","stat2_lbl":"Целевая ширина (px)","stat3_lbl":"Охвачено платформ","stat4_lbl":"Открытый код",
 "aa_title":"Mercedes Android Auto на Весь Экран (NTG6 / HU6) — Открытое Исследование",
 "aa_desc":"Как сделать Android Auto на весь экран на MBUX NTG6 / HU6: сообщаемые значения проекции (ширина 1280 на 1920, плотность, соотношение), инструменты и как проверить на своём авто. Открытый код, без платной активации.",
 "aa_kw":"Mercedes Android Auto на весь экран, Android Auto полный экран NTG6, MBUX Android Auto широкоэкранный, aap.ini, displayWidth 1920, HU6, открытый код",
 "aa_eyebrow":"Android Auto · MBUX NTG6 / HU6",
 "aa_h1":"Mercedes Android Auto на Весь Экран",
 "aa_lede":"Использование всей ширины штатного экрана для Android Auto на NTG6 / HU6 — сообщаемые значения, инструменты и как проверить самому.",
 "aa_sec":"Сообщаемая конфигурация",
 "aa_intro":"Штатная проекция уже экрана. Сообщения сообщества описывают эти изменения, чтобы Android Auto заполнил ширину. Считайте это гипотезой, подтверждаемой для каждой сборки.",
 "aa_files":"Настройки, по сообщениям, находятся в <code>aap.ini</code> / <code>aap39.ini</code> и мастер-шаблоне. Генерируйте и проверяйте значения для любого размера экрана открытым инструментом.",
 "aa_step1_t":"Тест только конфиг","aa_step1_d":"Сначала попробуйте обратимое изменение. Если проекция расширяется с правильной плотностью, этой сборке, возможно, не нужен бинарный патч — самый чистый открытый результат.",
 "aa_step2_t":"Проверка бинарника","aa_step2_d":"Если одной конфигурации мало, изменение для конкретной сборки в компоненте отрисовки UI находится офлайн-сравнением.",
 "aa_step3_t":"Сообщите","aa_step3_d":"Опубликуйте отредактированный результат, только факты, чтобы другие с той же сборкой получили пользу.",
 "aa_warn":"Здесь пока не опубликован проверенный программный метод полноэкранного Android Auto. Не хватает подтверждённого результата «только конфиг» на известной сборке — именно это даёт отчёт о замере.",
 "cp_title":"Apple CarPlay на Весь Экран на Mercedes (NTG6 / HU6) — Открытое Исследование",
 "cp_desc":"Apple CarPlay на весь экран на Mercedes MBUX NTG6 / HU6: что известно о конфигурации проекции CarPlay, открытые пробелы, инструменты и как проверить на своём авто. Открытый код, без платной активации.",
 "cp_kw":"Apple CarPlay на весь экран Mercedes, CarPlay полный экран NTG6, MBUX CarPlay широкоэкранный, carplay25.ini, HU6, открытый код",
 "cp_eyebrow":"Apple CarPlay · MBUX NTG6 / HU6",
 "cp_h1":"Apple CarPlay на Весь Экран на Mercedes",
 "cp_lede":"Что известно о нативном полноэкранном CarPlay на NTG6 / HU6, где пробелы и как помочь их закрыть.",
 "cp_sec":"Что известно для CarPlay",
 "cp_intro":"Публичных сведений о CarPlay меньше, чем об Android Auto. Подтвердить поля конфигурации CarPlay и то, расширяет ли изображение одна лишь конфигурация, — один из самых ценных открытых вкладов.",
 "cp_warn":"Здесь пока не опубликован проверенный программный метод полноэкранного CarPlay, а конфигурация CarPlay задокументирована хуже, чем Android Auto. Отчёт о замере CarPlay продвинул бы тему сильнее всего.",
 "faq_heading":"Частые вопросы",
 "tbl_field":"Поле","tbl_stock":"Штатно","tbl_full":"Весь экран","tbl_meaning":"Значение",
 "cp_tbl_item":"Элемент","cp_tbl_reported":"Сообщается","cp_tbl_note":"Примечание",
 "aa_q1":"Можно ли сделать Android Auto на весь экран на Mercedes NTG6?",
 "aa_a1":"На некоторых сборках — изменив конфигурацию проекции Android Auto (ширина 1280 на 1920, плотность 360 на 240, actualDensity 300 на 200, соотношение 1.5 на 1.0) и, на некоторых сборках, пропатчив компонент отрисовки UI. Здесь пока не опубликован проверенный метод с открытой лицензией; проверяйте для каждой сборки на своём авто.",
 "aa_q2":"В каких файлах находятся настройки проекции Android Auto?",
 "aa_a2":"Сообщения указывают на файлы конфигурации Android Auto aap.ini и aap39.ini и мастер-шаблон на головном устройстве. Точный путь и достаточно ли одной конфигурации зависят от программной сборки.",
 "aa_q3":"Нужно ли рутовать авто для полноэкранного Android Auto?",
 "aa_a3":"Изменение конфигурации требует доступа на запись к конфигурации проекции на устройстве, которым вы владеете. Полностью свободная от эксплойтов альтернатива — запускать открытое ПО проекции на внешнем устройстве вместо изменения штатного головного устройства.",
 "cp_q1":"Можно ли сделать Apple CarPlay на весь экран на Mercedes NTG6?",
 "cp_a1":"Считается, что механизм аналогичен Android Auto: изменение конфигурации проекции CarPlay плюс, на некоторых сборках, изменение отрисовки UI. Публичных данных о CarPlay меньше. Здесь пока не опубликован проверенный метод с открытой лицензией.",
 "cp_q2":"В каком файле находятся настройки проекции CarPlay?",
 "cp_a2":"Сообщения указывают на файл конфигурации CarPlay (carplay25.ini) на головном устройстве. Точные разрешения и достаточно ли одной конфигурации ещё предстоит подтвердить для каждой сборки.",
 "cp_q3":"Есть ли способ получить полноэкранный CarPlay без эксплойтов?",
 "cp_a3":"Да — запускать открытое ПО проекции (например, на Raspberry Pi с донглом CarPlay) на внешнем устройстве, в разрешении, которым управляете вы, без изменения штатного головного устройства.",
 "m_eyebrow":"Mercedes-Benz {name} · {codes}",
 "m_h1":"Полноэкранный Apple CarPlay и Android Auto на {name}",
 "m_lede":"Может ли {name} ({body}, {years}) использовать всю ширину своего экрана MBUX NTG6 / HU6 для проекции телефона — без стороннего оборудования?",
 "m_status":"Статус — открытый вопрос. Здесь не опубликован проверенный программный метод или совместимая сборка HU6 ни для одной модели, включая {name}. Полный экран зависит от сборки устройства, а не от названия модели.",
 "m_card1_t":"Сообщаемое изменение","m_card1_d":"Проекция Android Auto, по сообщениям, расширяется с 1280 до 1920 с соответствующими изменениями плотности и соотношения.",
 "m_card2_t":"Проверьте свой {name}","m_card2_d":"Считайте уровень API / программную сборку и сравните с матрицей совместимости.",
 "m_contrib_h":"Отправьте замер {name}",
 "m_contrib_d":"Самое полезное, что может добавить владелец {name}, — это замер со своего авто: сборка устройства, текущий размер проекции и расширяет ли её обратимое изменение «только конфиг». Только факты.",
 "m_other":"Другие модели NTG6 / HU6",
 "m_q1":"Можно ли получить полноэкранный CarPlay или Android Auto на Mercedes {name}?",
 "m_a1":"Зависит от установленного головного устройства и его программной сборки, а не от названия {name}. Здесь пока не опубликован проверенный программный метод.",
 "m_q2":"Есть ли в моём {name} NTG6 / HU6?",
 "m_a2":"Не каждый {name} {years} имеет одинаковое устройство. Считайте уровень API и программную сборку; один код серии это не подтверждает.",
 "m_title":"Полноэкранный CarPlay и Android Auto на Mercedes-Benz {name} (NTG6 / HU6)",
 "m_desc":"Возможен ли нативный полноэкранный Apple CarPlay и Android Auto на Mercedes-Benz {name} ({codes}) с MBUX NTG6 / HU6? Открытое исследование и как проверить ваше устройство.",
 "m_kw":"Mercedes {name} полный экран CarPlay, {name} Android Auto на весь экран, {codes}, NTG6, HU6, MBUX, проекция 1920, открытый код",
 "link_cp":"Apple CarPlay на весь экран","link_aa":"Android Auto на весь экран","link_status":"Статус в реальном времени","link_how":"Как это работает и инструменты",
}

# Accessibility labels: (skip link, menu, main navigation, breadcrumb)
A11Y = {
 "en":("Skip to main content","Menu","Main navigation","Breadcrumb"),
 "de":("Zum Hauptinhalt springen","Menü","Hauptnavigation","Brotkrümelnavigation"),
 "fr":("Aller au contenu principal","Menu","Navigation principale","Fil d’Ariane"),
 "it":("Vai al contenuto principale","Menu","Navigazione principale","Percorso di navigazione"),
 "es":("Saltar al contenido principal","Menú","Navegación principal","Ruta de navegación"),
 "ro":("Sari la conținutul principal","Meniu","Navigare principală","Cale de navigare"),
 "ru":("Перейти к основному содержанию","Меню","Основная навигация","Навигационная цепочка"),
 "nl":("Naar hoofdinhoud springen","Menu","Hoofdnavigatie","Kruimelpad"),
 "pl":("Przejdź do głównej treści","Menu","Główna nawigacja","Ścieżka nawigacji"),
 "pt":("Saltar para o conteúdo principal","Menu","Navegação principal","Caminho de navegação"),
 "tr":("Ana içeriğe geç","Menü","Ana gezinme","Sayfa yolu"),
 "zh":("跳到主要内容","菜单","主导航","面包屑导航"),
 "uk":("Перейти до основного вмісту","Меню","Основна навігація","Навігаційний ланцюжок"),
 "cs":("Přejít na hlavní obsah","Menu","Hlavní navigace","Drobečková navigace"),
 "sv":("Hoppa till huvudinnehållet","Meny","Huvudnavigering","Brödsmulor"),
}
def a11y(lang, key):
    return html.escape(A11Y[lang][("skip","menu","nav","crumb").index(key)])

def t(lang, key):
    return S.get(lang, S["en"]).get(key, S["en"][key])

# ---------------------------------------------------------------------------
# Models
MODELS = [
 ("e-class-sedan-estate","E-Class","sedan and estate","Series 213","2016–2023","E-Class"),
 ("a-class-w177","A-Class","hatchback and sedan","W177 / V177","2018–2025","A-Class W177"),
 ("b-class-w247","B-Class","compact MPV","W247","2019–2025","B-Class W247"),
 ("cla-c118","CLA","coupe","C118 / X118","2019–2025","CLA C118"),
 ("cla-shooting-brake-x118","CLA Shooting Brake","estate","X118","2019–2025","CLA SB X118"),
 ("gla-h247","GLA","compact SUV","H247","2020–2025","GLA H247"),
 ("glb-x247","GLB","compact SUV","X247","2019–2025","GLB X247"),
 ("glc-x253","GLC","SUV and Coupe","X253 / C253","2019–2022","GLC X253"),
 ("gle-v167","GLE","SUV and Coupe","V167 / C167","2019–2025","GLE V167"),
 ("gls-x167","GLS","full-size SUV","X167","2019–2025","GLS X167"),
 ("e-class-coupe-c238","E-Class Coupé / Cabriolet","coupe and convertible","C238 / A238","2020–2023","E-Class Coupé C238"),
 ("cls-c257","CLS","four-door coupe","C257","2018–2023","CLS C257"),
 ("amg-gt-x290","AMG GT 4-Door","four-door coupe","X290","2018–2025","AMG GT X290"),
 ("eqa-h243","EQA","electric SUV","H243","2021–2025","EQA H243"),
 ("eqb-x243","EQB","electric SUV","X243","2021–2025","EQB X243"),
 ("eqc-n293","EQC","electric SUV","N293","2019–2023","EQC N293"),
 ("v-class-w447","V-Class / EQV","MPV and van","W447","2019–2025","V-Class W447"),
 ("sprinter-w907","Sprinter","van","W907 / W910","2018–2025","Sprinter W907"),
 ("t-class-w420","T-Class / Citan / EQT","van","W420","2021–2025","T-Class W420"),
]
MLABEL = {m[0]:m[5] for m in MODELS}

# ---------------------------------------------------------------------------
# URL helpers (absolute from Pages root)
def root_for(lang):
    return ROOT + ("" if lang=="en" else lang+"/")
def href(lang, kind, slug=None):
    if kind=="registry": return root_for("ru" if lang=="ru" else "en")+"firmware-registry.html"
    if kind=="board": return root_for("ru" if lang=="ru" else "en")+"community-research.html"
    if kind=="renderer": return root_for("ru" if lang=="ru" else "en")+"projection-renderer.html"
    if kind=="evidence": return ROOT+"archive-review.html"
    if kind=="explorer": return root_for("ru" if lang=="ru" else "en")+"configuration-explorer.html"
    if kind=="index":  return root_for(lang)+"index.html"
    if kind=="aa":     return root_for(lang)+"android-auto-fullscreen.html"
    if kind=="cp":     return root_for(lang)+"carplay-fullscreen.html"
    if kind=="plain":  return root_for(lang)+"in-plain-terms.html"
    if kind=="sec":    return root_for(lang)+"security-research.html"
    if kind=="how":    return root_for(lang)+"how-it-works.html"
    if kind=="status": return root_for(lang)+"status.html"
    if kind=="wireless": return root_for(lang)+"wireless.html"
    if kind=="model":  return root_for(lang)+"models/"+slug+".html"
    if kind=="models": return root_for(lang)+"models.html"
def absurl(lang, kind, slug=None):
    return "https://time4cs.github.io"+href(lang,kind,slug)
def hreflangs(kind, slug=None):
    """alternate links across languages for a translated page kind."""
    out = ""
    for lg in (("en","ru") if kind in TOOL_KINDS else LANGS):
        out += f'<link rel="alternate" hreflang="{lg}" href="{absurl(lg,kind,slug)}">\n'
    out += f'<link rel="alternate" hreflang="x-default" href="{absurl("en",kind,slug)}">\n'
    return out

def head(lang, title, desc, kw, canonical, kind, slug=None, jsonld=None, cinematic=False):
    # home.css is the shared theme (tokens, backdrop, header, buttons, sheet);
    # style.css adds the content components used by interior pages.
    sheets = ["home.css"] + ([] if cinematic else ["style.css"])
    css = "\n".join(f'<link rel="stylesheet" href="{ROOT}{c}">' for c in sheets)
    # The dot-matrix display face has no Cyrillic.
    handjet = "&family=Handjet:wght@500" if (not cinematic and lang in ("ru","uk")) else ""
    extra = (f'<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600{handjet}&display=swap" rel="stylesheet">\n'
             '<link href="https://db.onlinewebfonts.com/c/8cb707a9b8a73f8a7403336b861c3074?family=BubbledotICG-FinePos" rel="stylesheet">\n'
             '<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css" referrerpolicy="no-referrer">\n')
    blocks = "\n".join(f'<script type="application/ld+json">{json.dumps(j,ensure_ascii=False)}</script>' for j in (jsonld or []))
    alts = hreflangs(kind, slug) if kind in TRANSLATED | TOOL_KINDS else ""
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="google-site-verification" content="FOYBXOkR5Zesq8aJIXepiK1oEY_DHPZmYLyRQvc0puc">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="keywords" content="{html.escape(kw)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="Mercedes NTG6 / HU6 Fullscreen and Wireless Research">
<meta property="og:locale" content="{lang}">
<meta property="og:image" content="{BASE}/og.png">
<meta property="og:image:secure_url" content="{BASE}/og.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Full-screen CarPlay and Android Auto on Mercedes-Benz MBUX NTG6 / HU6 — open research">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{BASE}/og.png">
<meta name="twitter:image:alt" content="Full-screen CarPlay and Android Auto on Mercedes-Benz MBUX NTG6 / HU6 — open research">
{alts}{extra}{css}
{blocks}
</head>
<body class="{'home' if cinematic else 'inner'}">
<a class="skip" href="#main">{a11y(lang,'skip')}</a>
<div class="bg" aria-hidden="true"><canvas id="bgfx"></canvas><div class="glow"></div><div class="grid"></div><div class="scrim"></div></div>"""

LOGO_SVG = ('<svg viewBox="0 0 48 48" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">'
            '<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">'
            '<stop offset="0" stop-color="#5ea2ff"/><stop offset="0.5" stop-color="#a98bff"/><stop offset="1" stop-color="#10b6c9"/></linearGradient></defs>'
            '<rect x="6" y="12" width="36" height="24" rx="5" fill="none" stroke="url(#g)" stroke-width="3"/>'
            '<rect x="12" y="17" width="24" height="14" rx="2" fill="url(#g)" opacity="0.9"/></svg>')

NAV_ITEMS = [("index","nav_home"),("plain","nav_plain"),("aa","nav_aa"),("cp","nav_cp"),("wireless","nav_wireless"),("models","nav_models"),("how","nav_how"),("renderer",None),("status","nav_status")]

def lang_links(kind, slug, active_lang):
    inner = ""
    for lg in LANGS:
        # English-only pages: the current language points at the page itself, the others at their homepage
        target_kind = kind if (kind in TRANSLATED or lg==active_lang or (kind in TOOL_KINDS and lg in ("en","ru"))) else "index"
        cur = ' class="active" aria-current="page"' if lg==active_lang else ""
        inner += f'<a{cur} role="menuitem" tabindex="-1" href="{href(lg,target_kind,slug)}" hreflang="{lg}" lang="{lg}">{LANG_NAME[lg]}</a>'
    return f'<div class="lang-menu" id="langMenu" role="menu" aria-label="{html.escape(t(active_lang,"lang_label"))}">{inner}</div>'

def nav_links(lang, active):
    out = ""
    for k,label in NAV_ITEMS:
        cur = ' class="active" aria-current="page"' if k==active else ""
        if k == "renderer":
            target = "ru" if lang == "ru" else "en"
            title = "Симулятор HU6" if lang == "ru" else "Projection Renderer" + (" · EN" if lang != "en" else "")
            out += f'<a{cur} href="{href(lang,k)}" lang="{target}" hreflang="{target}">{title}</a>'
        else:
            out += f'<a{cur} href="{href(lang,k)}">{t(lang,label)}</a>'
    return out

def header(lang, active, kind, slug=None):
    """Floating pill header, shared by every page."""
    return f"""<header class="hdr">
  <a class="logo" href="{href(lang,'index')}" aria-label="NTG6 / HU6 – {html.escape(t(lang,'nav_home'))}">{LOGO_SVG}</a>
  <nav class="navpill" aria-label="{a11y(lang,'nav')}">{nav_links(lang,active)}</nav>
  <div class="lang">
    <button type="button" class="signin" id="langBtn" aria-haspopup="menu" aria-expanded="false" aria-controls="langMenu" aria-label="{html.escape(t(lang,'lang_label'))}: {lang.upper()} – {LANG_NAME[lang]}">{lang.upper()}&nbsp;<span aria-hidden="true">▾</span></button>
    {lang_links(kind,slug,lang)}
  </div>
  <a class="signin desktop" href="{FORM}">{t(lang,'contribute')}</a>
  <div class="menu">
    <button type="button" class="burger" id="menuBtn" aria-label="{a11y(lang,'menu')}" aria-expanded="false" aria-controls="navMenu"><span></span><span></span></button>
    <nav class="nav-menu" id="navMenu" aria-label="{a11y(lang,'nav')}">{nav_links(lang,active)}<a class="contribute" href="{FORM}">{t(lang,'contribute')}</a></nav>
  </div>
</header>"""

def page_end(extra=""):
    """Scripts and closing tags, shared by every page."""
    return f"""<script src="{ROOT}main.js"></script>{extra}
</body></html>"""

# ---- interior page building blocks ----
def icon(name, brand=False):
    return f'<i class="fa-{"brands" if brand else "solid"} fa-{name}" aria-hidden="true"></i>'
APPLE, ANDROID = icon("apple",True), icon("android",True)
def ico(name):  return f'<span class="ico">{icon(name)}</span>'
def step(n):    return f'<span class="ico num-ico" aria-hidden="true">{n}</span>'

def inner_top(lang, active, kind, slug, crumb, icons, eyebrow, h1, lede, below=""):
    """Header, breadcrumb and hero of an interior page; opens <main>."""
    localized = lang not in ("uk", "ru", "zh") and any(c.isalpha() and not c.isascii() for c in h1)
    title_class = "anim localized-title" if localized else "anim"
    avatars = "".join(f'<span class="av">{i}</span>' for i in icons)
    return f"""<div class="topbar">{header(lang,active,kind,slug)}</div>
<main class="wrap" id="main" tabindex="-1">
<nav class="crumb" aria-label="{a11y(lang,'crumb')}"><a href="{href(lang,'index')}">{t(lang,'nav_home')}</a> <span aria-hidden="true">›</span> <span aria-current="page">{crumb}</span></nav>
<section class="phero">
  <div class="trust anim" style="--d:0.05s">{avatars}<span class="trust-pill">{eyebrow}</span></div>
  <h1 class="{title_class}" style="--d:0.12s">{h1}</h1>
  {lede}
  {below}
</section>"""

def screen(label, full=False):
    """To-scale sketch of a 1920x720 panel with a 1280x708 or full-width projection."""
    return (f'<figure class="screen"><div class="panel" aria-hidden="true"><div class="win{" full" if full else ""}"></div></div>'
            f'<figcaption>{label}</figcaption></figure>')

def measured(lang):
    """The first measured data point (research/firmware-compatibility.md)."""
    return f"""<section class="glass pad measured">
  <div><h2>{t(lang,'mp_h')}</h2>
  <p class="sub">{t(lang,'mp_d')}</p>
  <p><a href="{REPO}/blob/main/research/firmware-compatibility.md">{t(lang,'mp_src')}</a></p></div>
  {screen('CarPlay 1280×708 · 1920×720')}
</section>"""

# (issue number, translation key), tasks without programming first
TASKS = [(4,"task4"),(5,"task5"),(2,"task2"),(6,"task6"),(1,"task1"),(3,"task3")]
def tasks(lang):
    cards = ""
    for n,key in TASKS:
        title,need = t(lang,key).split("|")
        cards += f'<a class="card" href="{REPO}/issues/{n}"><h3>{title}</h3><p>{need}</p><p class="more">GitHub #{n} ↗</p></a>'
    return f"""<section class="glass pad" id="tasks">
  <h2>{t(lang,'tasks_h')}</h2>
  <p class="sub">{t(lang,'tasks_d')}</p>
  <div class="grid c2">{cards}</div>
  <div class="btns"><a class="cta ghost" href="{REPO}/issues">{t(lang,'tasks_all')}</a></div>
</section>"""

def table_wrap(label, inner):
    return f'<div class="table-wrap" role="region" tabindex="0" aria-label="{html.escape(label)}">{inner}</div>'

def footer(lang):
    return f"""<footer><div class="wrap"><div class="glass">
<div class="foot-grid">
<div><div class="brand">NTG6 · HU6 Fullscreen</div>
<p class="sub">{t(lang,'footer_tag')}</p></div>
<div>
<p><a href="{href(lang,'plain')}">{t(lang,'nav_plain')}</a></p>
<p><a href="{href(lang,'aa')}">{t(lang,'link_aa')}</a></p>
<p><a href="{href(lang,'cp')}">{t(lang,'link_cp')}</a></p>
<p><a href="{href(lang,'how')}">{t(lang,'link_how')}</a></p>
<p><a href="{href(lang,'status')}">{t(lang,'link_status')}</a></p>
</div>
<div>
<p><a href="{REPO}">GitHub</a></p>
<p><a href="{REPO}/blob/main/research/fullscreen-and-wireless.md" hreflang="en">Fullscreen &amp; wireless · EN</a></p>
<p><a href="{href(lang,'board')}" hreflang="{'ru' if lang=='ru' else 'en'}">{'Задачи сообщества' if lang=='ru' else 'Research Board · EN'}</a></p>
<p><a href="{href(lang,'registry')}" hreflang="{'ru' if lang=='ru' else 'en'}">{'Реестр прошивок' if lang=='ru' else 'Firmware Registry · EN'}</a></p>
<p><a href="{REPO}/wiki/NTG6-{lang}">Wiki · {LANG_NAME[lang]}</a></p>
<p><a href="{REPO}/wiki" hreflang="en">Wiki · EN</a></p>
<p><a href="{FORM}">{t(lang,'report_cta')}</a></p>
<p><a href="{REPO}/blob/main/SECURITY.md">Responsible disclosure</a></p>
</div>
</div>
<hr class="sep"><p class="updated">{t(lang,'footer_disc')} {t(lang,'updated')} {TODAY}.</p>
<p class="updated">{t(lang,'thanks')} u/cnnn_ · u/radeonorama</p>
<p class="updated" style="font-size:11px;opacity:.6">Display headline font via <a href="https://www.onlinewebfonts.com" rel="nofollow">Web Fonts</a>.</p>
</div></div></footer>"""

def faq_jsonld(qas):
    return {"@context":"https://schema.org","@type":"FAQPage",
            "mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qas]}
def faq_html(qas):
    return "".join(f'<div class="card"><h3>{html.escape(q)}</h3><p>{a}</p></div>' for q,a in qas)

def model_chips(lang):
    return "".join(f'<a class="chip" href="{href(lang,"model",m[0])}">{html.escape(MLABEL[m[0]])}</a>' for m in MODELS)

def write(path, parts):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full) or OUT, exist_ok=True)
    with open(full,"w") as f:
        document = "\n".join(parts)
        if path.startswith("ru/"):
            document = document.replace(FORM, FORM.replace(".yml", "-ru.yml"))
        f.write(document)

def aa_table(lang):
    return table_wrap(t(lang,'aa_sec'), f"""<table>
<tr><th scope="col">{t(lang,'tbl_field')}</th><th scope="col">{t(lang,'tbl_stock')}</th><th scope="col">{t(lang,'tbl_full')}</th><th scope="col">{t(lang,'tbl_meaning')}</th></tr>
<tr><td><code>displayWidth</code></td><td>1280</td><td class="num">1920</td><td>{meaning(lang,0)}</td></tr>
<tr><td><code>density</code></td><td>360</td><td class="num">240</td><td>{meaning(lang,1)}</td></tr>
<tr><td><code>actualDensity</code></td><td>300</td><td class="num">200</td><td>{meaning(lang,2)}</td></tr>
<tr><td><code>pixelAspectRatio</code></td><td>1.5</td><td class="num">1.0</td><td>{meaning(lang,3)}</td></tr>
</table>""")
MEAN = {
 "en":["Projection surface width (px)","Logical pixel density","Physical scaling density","1.0 = square pixels, no stretch"],
 "de":["Projektionsbreite (px)","Logische Pixeldichte","Physische Skalierungsdichte","1.0 = quadratische Pixel, keine Streckung"],
 "fr":["Largeur de projection (px)","Densité logique de pixels","Densité physique de mise à l'échelle","1.0 = pixels carrés, sans étirement"],
 "it":["Larghezza di proiezione (px)","Densità logica dei pixel","Densità fisica di scala","1.0 = pixel quadrati, nessuno stiramento"],
 "es":["Ancho de proyección (px)","Densidad lógica de píxeles","Densidad física de escalado","1.0 = píxeles cuadrados, sin estirar"],
 "ro":["Lățimea proiecției (px)","Densitate logică de pixeli","Densitate fizică de scalare","1.0 = pixeli pătrați, fără întindere"],
 "ru":["Ширина проекции (px)","Логическая плотность пикселей","Физическая плотность масштабирования","1.0 = квадратные пиксели, без растяжения"],
}
def meaning(lang,i): return MEAN.get(lang,MEAN["en"])[i]

# Merge additional language packs (NL/PL/PT/TR/ZH/UK/CS/SV) kept in a side file
import os as _os
_extra = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "extra_langs.py")
if _os.path.exists(_extra):
    _ns = {}
    exec(compile(open(_extra, encoding="utf-8").read(), _extra, "exec"), _ns)
    S.update(_ns["S_EXTRA"])
    LANG_NAME.update(_ns["NAMES_EXTRA"])
    MEAN.update(_ns["MEAN_EXTRA"])
    for _l in _ns["EXTRA_ORDER"]:
        if _l not in LANGS:
            LANGS.append(_l)

# Plain-language page, tasks, measured data point and credits (all languages)
_ns = {}
_plain = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "plain_pack.py")
exec(compile(open(_plain, encoding="utf-8").read(), _plain, "exec"), _ns)
for _l in LANGS:
    S[_l].update(_ns["S_PLAIN"][_l])

# How-it-works / security-research / status pages (all languages)
_ns = {}
_pages3 = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "pages3_pack.py")
exec(compile(open(_pages3, encoding="utf-8").read(), _pages3, "exec"), _ns)
for _l in LANGS:
    S[_l].update(_ns["S_PAGES3"][_l])

# Wireless CarPlay / Android Auto reference page (all languages)
_ns = {}
_wl = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "wireless_pack.py")
exec(compile(open(_wl, encoding="utf-8").read(), _wl, "exec"), _ns)
for _l in LANGS:
    S[_l].update(_ns["S_WIRELESS"][_l])

# The reviewed Wiki introductions also supply the localized site copy.
def scope_text(lang):
    page = PROJECT / "docs/wiki" / f"NTG6-{lang}.md"
    title, intro, hardware, test, _ = page.read_text(encoding="utf-8").strip().split("\n\n", 4)
    assert title.startswith("## ") and "NTG6" in intro and "081" in hardware
    return title[3:], intro, hardware, test


SCOPE = {lang: scope_text(lang) for lang in LANGS}


def milestone(lang):
    # Share the reviewed translation with the Wiki. Render only the two known links.
    page = (PROJECT / "docs/wiki" / f"NTG6-{lang}.md").read_text(encoding="utf-8")
    heading, text = page.split("### [", 1)[1].strip().split("\n\n", 1)
    title, target = heading.split("](", 1)
    assert target == REPO + "/milestone/1)"
    project = "https://github.com/CyberNinjaNo9/MBUX-NTG6-Toolkit"
    before, after = text.split(f"[MBUX-NTG6-Toolkit]({project})")
    return f"""<section class="milestone" id="milestone-1">
<h2><a href="{REPO}/milestone/1"><span aria-hidden="true">✓ </span>{html.escape(title)}</a></h2>
<p>{html.escape(before)}<a href="{project}">MBUX-NTG6-Toolkit</a>{html.escape(after)}</p>
</section>"""


def compatibility(lang):
    title, intro, hardware, test = map(html.escape, SCOPE[lang])
    return f"""<section class="glass pad" id="compatibility">
<h2>{title}</h2><p>{intro}</p><p>{hardware}</p><p>{test}</p>
<div class="btns"><a class="cta ghost" href="{REPO}/wiki/NTG6-{lang}">Wiki · {LANG_NAME[lang]}</a>
<a class="cta ghost" href="{REPO}/discussions/26">GitHub #26</a></div></section>"""


print("translations loaded for:", ", ".join(LANGS))

# ===========================================================================
# PAGE BUILDERS
# ===========================================================================
def page_index(lang):
    canonical = absurl(lang,"index")
    title = t(lang,"home_title"); desc = SCOPE[lang][1]
    kw = ("Mercedes fullscreen CarPlay, Mercedes Android Auto full screen, NTG6, HU6, MBUX, native fullscreen, "
          "open source, wireless projection, all NTG6 models")
    qas = [(t(lang,"aa_q1"),t(lang,"aa_a1")),(t(lang,"cp_q1"),t(lang,"cp_a1")),(t(lang,"aa_q3"),t(lang,"aa_a3"))]
    jl = [
      {"@context":"https://schema.org","@type":"WebSite","name":"Mercedes NTG6 / HU6 Fullscreen and Wireless Research","url":canonical,"description":desc,"inLanguage":lang},
      faq_jsonld(qas),
    ]
    stats = [("#",len(MODELS),"",0,"stat1_lbl"),(">",1920,"",0,"stat2_lbl"),("*",2,"",0,"stat3_lbl"),("%",100,"%",0,"stat4_lbl")]
    stats_html = ""
    for i,(sym,c,suf,dec,lbl) in enumerate(stats):
        stats_html += (f'<div class="stat anim" style="--d:{0.5+i*0.08:.2f}s"><span class="sym" aria-hidden="true">{sym}</span>'
                       f'<span class="val" data-count="{c}" data-suffix="{suf}" data-decimals="{dec}" data-i="{i}">{c}{suf}</span>'
                       f'<span class="lbl">{t(lang,lbl)}</span></div>')
    explorer = '    <a class="cta ghost" style="--d:0.46s" href="/mercedes-ntg6-hu6-research/configuration-explorer.html">Configuration Explorer</a>\n' if lang == "en" else ""
    if lang == "ru":
        explorer = f'<a class="cta ghost" href="{href(lang,"explorer")}">Анализ резервных копий</a>'
    b = f"""<div class="page">
{header(lang,'index','index')}

<main class="home-main" id="main" tabindex="-1">
<section class="hero">
  <div class="trust anim" style="--d:0.05s">
    <span class="av"><i class="fa-brands fa-apple" aria-hidden="true"></i></span>
    <span class="av"><i class="fa-brands fa-android" aria-hidden="true"></i></span>
    <span class="trust-pill">{t(lang,'trust_pill')}</span>
  </div>
  <h1 class="headline"><span>FULL SCREEN</span><span>CARPLAY · ANDROID AUTO</span></h1>
  <p class="sub anim" style="--d:0.28s">{html.escape(SCOPE[lang][1])}</p>
  <div class="cta-row">
    <a class="cta" style="--d:0.4s" href="{href(lang,'how')}">{t(lang,'cta_how')}</a>
    <a class="cta ghost" style="--d:0.44s" href="{href(lang,'wireless')}">{t(lang,'nav_wireless')}</a>
{explorer}    <a class="cta ghost" style="--d:0.48s" href="{href(lang,'status')}">{t(lang,'cta_status')}</a>
    <a class="cta ghost" style="--d:0.52s" href="{href(lang,'plain')}#tasks">{t(lang,'cta_tasks')}</a>
    <a class="cta ghost" style="--d:0.53s" href="{href(lang,'board')}" hreflang="{'ru' if lang=='ru' else 'en'}">{'Задачи сообщества' if lang=='ru' else 'Research Board · EN'}</a>
    <a class="cta ghost" style="--d:0.54s" href="{REPO}/wiki/NTG6-{lang}">Wiki · {LANG_NAME[lang]}</a>
    <a class="cta ghost" style="--d:0.56s" href="{REPO}">{t(lang,'cta_github')}</a>
  </div>
</section>

{milestone(lang)}
<div class="stats">{stats_html}</div>
</main>
</div>

{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"index",jsonld=jl,cinematic=True), b]

def _keyword_page(lang, kind):
    pre = "aa" if kind=="aa" else "cp"
    canonical = absurl(lang,kind)
    title=t(lang,pre+"_title"); desc=t(lang,pre+"_desc"); kw=t(lang,pre+"_kw")
    qas=[(t(lang,pre+"_q1"),t(lang,pre+"_a1")),(t(lang,pre+"_q2"),t(lang,pre+"_a2")),(t(lang,pre+"_q3"),t(lang,pre+"_a3"))]
    jl=[{"@context":"https://schema.org","@type":"TechArticle","headline":title,"url":canonical,"inLanguage":lang,"datePublished":TODAY},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":t(lang,"nav_home"),"item":absurl(lang,"index")},
          {"@type":"ListItem","position":2,"name":t(lang,pre+"_h1"),"item":canonical}]},
        faq_jsonld(qas)]
    if kind=="aa":
        main_sec = f"""<section class="glass pad">
  <h2>{t(lang,'aa_sec')}</h2>
  <p class="sub">{t(lang,'aa_intro')}</p>
  {aa_table(lang)}
  <p class="sub after">{t(lang,'aa_files')} <a href="{REPO}/blob/main/tools/fullscreen_config.py">fullscreen_config.py</a>.</p>
</section>
<section class="grid c3">
  <div class="card">{step(1)}<h3>{t(lang,'aa_step1_t')}</h3><p>{t(lang,'aa_step1_d')}</p></div>
  <div class="card">{step(2)}<h3>{t(lang,'aa_step2_t')}</h3><p>{t(lang,'aa_step2_d')} <a href="{href(lang,'how')}">{t(lang,'link_how')} →</a></p></div>
  <div class="card">{step(3)}<h3>{t(lang,'aa_step3_t')}</h3><p>{t(lang,'aa_step3_d')}</p></div>
</section>
<section class="note warn">{t(lang,'aa_warn')}</section>"""
        cross = f"""<section class="grid c2">
  <a class="card" href="{href(lang,'cp')}"><h3>{t(lang,'link_cp')} →</h3></a>
  <a class="card" href="{href(lang,'status')}"><h3>{t(lang,'link_status')} →</h3></a>
</section>"""
    else:
        main_sec = f"""<section class="glass pad">
  <h2>{t(lang,'cp_sec')}</h2>
  <div class="table-wrap" role="region" tabindex="0" aria-label="{html.escape(t(lang,'cp_sec'))}"><table>
    <tr><th scope="col">{t(lang,'cp_tbl_item')}</th><th scope="col">{t(lang,'cp_tbl_reported')}</th><th scope="col">{t(lang,'cp_tbl_note')}</th></tr>
    <tr><td>{t(lang,'tbl_field')}</td><td><code>carplay25.ini</code></td><td>—</td></tr>
    <tr><td>stock</td><td>~1280×708</td><td>1920×720</td></tr>
    <tr><td>target</td><td class="num">1920</td><td>—</td></tr>
  </table></div>
  <p class="sub after">{t(lang,'cp_intro')}</p>
</section>
{measured(lang)}
<section class="note warn">{t(lang,'cp_warn')}</section>"""
        cross = f"""<section class="grid c2">
  <a class="card" href="{href(lang,'aa')}"><h3>{t(lang,'link_aa')} →</h3></a>
  <a class="card" href="{href(lang,'how')}"><h3>{t(lang,'link_how')} →</h3></a>
</section>"""
    top = inner_top(lang,kind,kind,None,t(lang,pre+'_h1'),[ANDROID if kind=="aa" else APPLE],
        t(lang,pre+'_eyebrow'),t(lang,pre+'_h1'),
        f'<p class="lede anim" style="--d:0.28s">{t(lang,pre+"_lede")}</p>',
        f'<div class="cta-row"><a class="cta" style="--d:0.4s" href="{FORM}">{t(lang,"report_cta")}</a></div>')
    b = f"""{top}
{main_sec}
<section class="glass pad"><h2>{t(lang,'faq_heading')}</h2>{faq_html(qas)}</section>
{cross}
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,kind,jsonld=jl), b]

def page_aa(lang): return _keyword_page(lang,"aa")
def page_cp(lang): return _keyword_page(lang,"cp")

def page_model(lang,m):
    slug,name,body,codes,years,_ = m
    f = lambda k: t(lang,k).format(name=name,codes=codes,body=body,years=years)
    canonical = absurl(lang,"model",slug)
    title=f("m_title"); desc=f("m_desc"); kw=f("m_kw")
    qas=[(f("m_q1"),f("m_a1")),(f("m_q2"),f("m_a2"))]
    jl=[{"@context":"https://schema.org","@type":"TechArticle","headline":title,"url":canonical,"inLanguage":lang,"datePublished":TODAY,
         "about":[f"Mercedes-Benz {name}","MBUX NTG6","HU6","Apple CarPlay","Android Auto"]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":t(lang,"nav_home"),"item":absurl(lang,"index")},
          {"@type":"ListItem","position":2,"name":f"{name} ({codes})","item":canonical}]},
        faq_jsonld(qas)]
    top = inner_top(lang,None,'model',slug,html.escape(name),[APPLE,ANDROID],
        html.escape(f('m_eyebrow')),html.escape(f('m_h1')),
        f'<p class="lede anim" style="--d:0.28s">{html.escape(f("m_lede"))}</p>',
        f'<div class="cta-row"><a class="cta" style="--d:0.4s" href="{FORM}">{t(lang,"report_cta")}</a>'
        f'<a class="cta ghost" style="--d:0.48s" href="{href(lang,"how")}">{t(lang,"link_how")}</a></div>')
    b=f"""{top}
<section class="note warn">{html.escape(f('m_status'))}</section>
<section class="grid c2">
  <div class="card">{ico('ruler-combined')}<h3>{html.escape(f('m_card1_t'))}</h3><p>{html.escape(f('m_card1_d'))}</p></div>
  <div class="card">{ico('magnifying-glass')}<h3>{html.escape(f('m_card2_t'))}</h3><p>{html.escape(f('m_card2_d'))} <a href="{REPO}/blob/main/research/firmware-compatibility.md">matrix ↗</a></p></div>
</section>
<section class="glass pad">
  <h2>{html.escape(f('m_contrib_h'))}</h2>
  <p class="sub">{html.escape(f('m_contrib_d'))}</p>
  <div class="btns"><a class="cta" href="{FORM}">{t(lang,'report_cta')}</a></div>
</section>
<section class="glass pad"><h2>{t(lang,'m_other')}</h2><div class="chips">{model_chips(lang)}</div></section>
<section class="glass pad"><h2>{t(lang,'faq_heading')}</h2>{faq_html(qas)}</section>
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"model",slug=slug,jsonld=jl), b]

def page_plain(lang):
    canonical=absurl(lang,"plain"); title=t(lang,"pl_title"); desc=t(lang,"pl_desc"); h1=t(lang,"pl_h1")
    kw=f"{h1}, Apple CarPlay, Android Auto, Mercedes-Benz, MBUX, NTG6, HU6"
    jl=[{"@context":"https://schema.org","@type":"Article","headline":title,"url":canonical,"description":desc,"inLanguage":lang,"datePublished":TODAY},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":t(lang,"nav_home"),"item":absurl(lang,"index")},
          {"@type":"ListItem","position":2,"name":t(lang,"nav_plain"),"item":canonical}]}]
    top=inner_top(lang,"plain","plain",None,t(lang,"nav_plain"),[APPLE,ANDROID],t(lang,"trust_pill"),h1,
        f'<p class="lede anim" style="--d:0.28s">{t(lang,"pl_lede")}</p>',
        f'<div class="cta-row"><a class="cta" style="--d:0.4s" href="{FORM}">{t(lang,"report_cta")}</a>'
        f'<a class="cta ghost" style="--d:0.48s" href="#tasks">{t(lang,"cta_tasks")}</a></div>')
    b=f"""{top}
<section class="glass pad">
  <h2>{t(lang,'what_h')}</h2>
  <p class="sub">{t(lang,'what_d')}</p>
  <div class="grid c2">{screen(t(lang,'before'))}{screen(t(lang,'after'),True)}</div>
</section>
<section class="glass pad">
  <h2>{t(lang,'why_h')}</h2>
  <div class="grid c2">
    <div class="card">{step(1)}<h3>{t(lang,'in_t')}</h3><p>{t(lang,'in_d')}</p></div>
    <div class="card">{step(2)}<h3>{t(lang,'ch_t')}</h3><p>{t(lang,'ch_d')}</p></div>
  </div>
</section>
<section class="glass pad">
  <h2>{t(lang,'ask_h')}</h2>
  <p class="sub">{t(lang,'ask_d')}</p>
  <div class="card">{ico('eye')}<h3>{t(lang,'safe_h')}</h3><p>{t(lang,'safe_d')}</p></div>
  <div class="btns"><a class="cta" href="{FORM}">{t(lang,'report_cta')}</a></div>
</section>
{tasks(lang)}
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"plain",jsonld=jl), b]

def page_models(lang):
    canonical=absurl(lang,"models"); title=t(lang,"models_title"); desc=t(lang,"models_desc"); h1=t(lang,"models_h1")
    kw=f"Mercedes-Benz, MBUX, NTG6, HU6, {t(lang,'nav_models')}, Apple CarPlay, Android Auto"
    jl=[{"@context":"https://schema.org","@type":"CollectionPage","headline":title,"url":canonical,"description":desc,"inLanguage":lang,"datePublished":TODAY},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":t(lang,"nav_home"),"item":absurl(lang,"index")},
          {"@type":"ListItem","position":2,"name":t(lang,"nav_models"),"item":canonical}]}]
    top=inner_top(lang,"models","models",None,t(lang,"nav_models"),[APPLE,ANDROID],t(lang,"trust_pill"),h1,
        f'<p class="lede anim" style="--d:0.28s">{t(lang,"models_lede")}</p>')
    b=f"""{top}
<section class="glass pad"><div class="chips">{model_chips(lang)}</div></section>
{compatibility(lang)}
<section class="glass pad">
  <div class="btns"><a class="cta" href="{FORM}">{t(lang,'report_cta')}</a>
  <a class="cta ghost" href="{href(lang,'plain')}">{t(lang,'nav_plain')}</a></div>
</section>
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"models",jsonld=jl), b]

# ---- Informational pages (how-it-works, security-research, status), all languages ----
def page_how(lang):
    canonical=absurl(lang,"how")
    title=t(lang,'how_title'); desc=t(lang,'how_desc'); kw=t(lang,'how_kw')
    steps=[(t(lang,'how_step1_t'),t(lang,'how_step1_d')),
           (t(lang,'how_step2_t'),t(lang,'how_step2_d')),
           (t(lang,'how_step3_t'),t(lang,'how_step3_d')),
           (t(lang,'how_step4_t'),t(lang,'how_step4_d'))]
    tools=[(t(lang,'how_tool1_t'),t(lang,'how_tool1_d'),None),
           (t(lang,'how_tool2_t'),t(lang,'how_tool2_d'),None),
           ("fullscreen_config.py",t(lang,'how_tool3_d'),REPO+"/blob/main/tools/fullscreen_config.py"),
           ("viewport.py",t(lang,'how_tool4_d'),REPO+"/blob/main/tools"),
           ("remoteui_diff.py",t(lang,'how_tool5_d'),REPO+"/blob/main/tools/remoteui_diff.py"),
           (t(lang,'how_tool6_t'),t(lang,'how_tool6_d'),REPO+"/blob/main/research/prior-research-and-references.md")]
    steps_html="".join(f'<div class="card">{step(i)}<h3>{html.escape(s[0])}</h3><p>{html.escape(s[1])}</p></div>' for i,s in enumerate(steps,1))
    tools_html=""
    for nm,d,url in tools:
        link=f'<p class="more"><a href="{url}" aria-label="{html.escape(t(lang,"open_link"))} {html.escape(nm)}">{html.escape(t(lang,"open_link"))} ↗</a></p>' if url else ""
        tools_html+=f'<div class="card"><h3>{html.escape(nm)}</h3><p>{html.escape(d)}</p>{link}</div>'
    jl=[{"@context":"https://schema.org","@type":"HowTo","name":"Find the native fullscreen change on Mercedes NTG6 / HU6","description":desc,
         "step":[{"@type":"HowToStep","position":i,"name":s[0],"text":s[1]} for i,s in enumerate(steps,1)]}]
    top = inner_top(lang,'how','how',None,t(lang,'nav_how'),[icon("screwdriver-wrench")],t(lang,'how_eyebrow'),
        t(lang,'how_h1'),
        f'<p class="lede anim" style="--d:0.28s">{t(lang,"how_lede")}</p>',
        f'<p class="lede anim" style="--d:0.4s">{t(lang,"how_plain_q")} <a href="{href(lang,"plain")}">{t(lang,"how_plain_link")}</a>.</p>')
    b=f"""{top}
<section class="grid c2">
<div class="card">{ico('lock')}<h3>{t(lang,'how_layerA_h')}</h3><p>{t(lang,'how_layerA_d')}</p><p class="more"><a href="{href(lang,'sec')}">{t(lang,'how_layerA_link')}</a></p></div>
<div class="card">{ico('display')}<h3>{t(lang,'how_layerB_h')}</h3><p>{t(lang,'how_layerB_d')}</p></div>
</section>
<section class="glass pad"><h2>{t(lang,'how_method_h')}</h2><div class="grid c2">{steps_html}</div></section>
<section class="glass pad"><h2>{t(lang,'how_tools_h')}</h2><p class="sub">{t(lang,'how_tools_d')}</p><div class="grid c2">{tools_html}</div></section>
{research_list(lang)}
<section class="note warn"><strong>{t(lang,'how_exclude_label')}</strong> {t(lang,'how_exclude_d')} <a href="{REPO}/blob/main/SECURITY.md">{t(lang,'resp_disclosure')}</a>.</section>
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"how",jsonld=jl), b]

# The research notes in the repository, linked from how-it-works (slugs are English-only; captions are translated)
RESEARCH_SLUGS = ["firmware-compatibility","root-and-fullscreen-architecture","usb-architecture","public-projects",
 "research-roadmap","remoteui-and-config","finding-the-fullscreen-change","fullscreen-coding","display-architecture",
 "fullscreen-state","persistence-and-recovery","comparative-analysis","firmware-analysis","embedded-resources"]
def research_list(lang):
    items="".join(f'<li><a href="{REPO}/blob/main/research/{f}.md">{t(lang,f"r{i}_t")}</a><br>{t(lang,f"r{i}_d")}</li>'
                  for i,f in enumerate(RESEARCH_SLUGS,1))
    evidence = f'<p class="more"><a href="{href(lang,"evidence")}">HU6 archive review · API 081 and FreshUp</a> · <a href="{href(lang,"renderer")}">Projection Renderer</a></p>' if lang=="en" else ""
    return f"""<section class="glass pad" id="research"><h2>{t(lang,'how_research_h')}</h2>{evidence}
<p class="sub">{t(lang,'how_research_d')}</p>
<ul class="clean cols">{items}</ul></section>"""

SEC_CVES = ["CVE-2023-34397","CVE-2023-34398","CVE-2023-34399","CVE-2023-34400","CVE-2023-34401","CVE-2023-34402","CVE-2023-34403",
            "CVE-2023-34404","CVE-2023-34406","CVE-2024-37600","CVE-2024-37601","CVE-2024-37602","CVE-2024-37603"]
def page_security(lang):
    canonical=absurl(lang,"sec")
    title=t(lang,'sec_title'); desc=t(lang,'sec_desc'); kw=t(lang,'sec_kw')
    jl=[{"@context":"https://schema.org","@type":"TechArticle","headline":title,"url":canonical,"description":desc,"inLanguage":lang,"datePublished":TODAY,
         "citation":["https://securelist.com/mercedes-benz-head-unit-security-research/115218/",
                     "https://keenlab.tencent.com/en/whitepapers/Mercedes_Benz_Security_Research_Report_Final.pdf"]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":t(lang,'nav_home'),"item":absurl(lang,"index")},
          {"@type":"ListItem","position":2,"name":t(lang,'nav_how'),"item":absurl(lang,"how")},
          {"@type":"ListItem","position":3,"name":t(lang,'sec_crumb'),"item":canonical}]}]
    top=inner_top(lang,'how','sec',None,t(lang,'sec_crumb'),[icon("shield-halved")],t(lang,'sec_eyebrow'),
        t(lang,'sec_h1'),
        f'<p class="lede anim" style="--d:0.28s">{t(lang,"sec_lede")}</p>')
    chips="".join(f'<li><a class="chip" href="https://nvd.nist.gov/vuln/detail/{c}">{c}</a></li>' for c in SEC_CVES)
    b=f"""{top}
<section class="glass pad"><h2>{t(lang,'sec_plain_h')}</h2>
<p class="sub">{t(lang,'sec_plain_d1')}</p>
<p class="sub">{t(lang,'sec_plain_d2')}</p></section>
<section class="glass pad"><h2>{t(lang,'sec_disclosed_h')}</h2><div class="grid c2">
<div class="card"><h3>{t(lang,'sec_kasp_h')}</h3><p>{t(lang,'sec_kasp_d')}</p><p class="more"><a href="https://securelist.com/mercedes-benz-head-unit-security-research/115218/">{t(lang,'sec_kasp_link')} ↗</a></p></div>
<div class="card"><h3>{t(lang,'sec_keen_h')}</h3><p>{t(lang,'sec_keen_d')}</p><p class="more"><a href="https://keenlab.tencent.com/en/whitepapers/Mercedes_Benz_Security_Research_Report_Final.pdf">{t(lang,'sec_keen_link')} ↗</a></p></div>
</div></section>
<section class="glass pad"><h2>{t(lang,'sec_two_h')}</h2><div class="grid c2">
<div class="card"><h3>CVE-2023-34404</h3><p>{t(lang,'sec_cve1_d')}</p><p class="more"><a href="https://nvd.nist.gov/vuln/detail/CVE-2023-34404">{t(lang,'sec_cve_link')} ↗</a></p></div>
<div class="card"><h3>CVE-2021-4034</h3><p>{t(lang,'sec_cve2_d')}</p><p class="more"><a href="https://nvd.nist.gov/vuln/detail/CVE-2021-4034">{t(lang,'sec_cve_link')} ↗</a></p></div>
</div></section>
<section class="glass pad"><h2>{t(lang,'sec_13_h')}</h2><ul class="chips">{chips}</ul></section>
<section class="glass pad"><h2>{t(lang,'sec_layerA_h')}</h2>
<p class="sub">{t(lang,'sec_layerA_d1')}</p>
<p class="sub">{t(lang,'sec_layerA_d2')}</p>
<p class="sub"><a href="{REPO}/blob/main/research/root-and-fullscreen-architecture.md">{t(lang,'r2_t')}</a> · <a href="{REPO}/blob/main/research/usb-architecture.md">{t(lang,'r3_t')}</a> · <a href="{REPO}/blob/main/research/prior-research-and-references.md">{t(lang,'sec_refs_all')}</a></p></section>
<section class="note warn"><strong>{t(lang,'sec_closing_label')}</strong> {t(lang,'sec_closing_d1')} {t(lang,'sec_closing_d2')} {t(lang,'sec_closing_d3')} <a href="{REPO}/blob/main/SECURITY.md">{t(lang,'resp_disclosure')}</a>.</section>
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"sec",jsonld=jl), b]

PHASES_META = [("sd_phase1",90,"prog"),("sd_phase2",100,"done"),("sd_phase3",100,"done"),("sd_phase4",100,"done"),
               ("sd_phase5",10,"open"),("sd_phase6",5,"open"),("sd_phase7",20,"open"),("sd_phase8",15,"open")]
def status_data(lang):
    return {
      "updated": TODAY,
      "headline": t(lang,'sd_headline'),
      "phases":[{"name":t(lang,key),"pct":pct,"state":state} for key,pct,state in PHASES_META],
      "have":[t(lang,f'sd_have{i}') for i in range(1,8)],
      "missing":[t(lang,f'sd_missing{i}') for i in range(1,5)],
    }
STATUS_JS_TMPL = """
<script>
fetch('STATUSURL').then(function(r){return r.json();}).then(function(d){
  document.getElementById('headline').textContent=d.headline;
  document.getElementById('updated').textContent=STLASTUPDATED+' '+d.updated;
  var st={done:[STDONE,'s-done'],prog:[STPROG,'s-prog'],open:[STOPEN,'s-open']};
  document.getElementById('bars').innerHTML=d.phases.map(function(p){
    var s=st[p.state]||st.open;
    return '<div class="bar-row"><span class="bar-label">'+p.name+' <span class="pill-state '+s[1]+'">'+s[0]+'</span></span><span class="bar-pct">'+p.pct+'%</span><span class="bar"><span style="width:'+p.pct+'%"></span></span></div>';
  }).join('');
  function li(a){return a.map(function(x){return '<li>'+x+'</li>';}).join('');}
  document.getElementById('have').innerHTML=li(d.have);
  document.getElementById('missing').innerHTML=li(d.missing);
}).catch(function(){document.getElementById('headline').textContent='Status data unavailable — see the GitHub repository.';});
</script>"""
def status_js(lang, url):
    return (STATUS_JS_TMPL.replace("STATUSURL", url)
            .replace("STLASTUPDATED", json.dumps(t(lang,'status_lastupdated_prefix'), ensure_ascii=False))
            .replace("STDONE", json.dumps(t(lang,'st_done'), ensure_ascii=False))
            .replace("STPROG", json.dumps(t(lang,'st_prog'), ensure_ascii=False))
            .replace("STOPEN", json.dumps(t(lang,'st_open'), ensure_ascii=False)))
def page_status(lang):
    canonical=absurl(lang,"status")
    title=t(lang,'status_title'); desc=t(lang,'status_desc'); kw=t(lang,'status_kw')
    jl=[{"@context":"https://schema.org","@type":"TechArticle","headline":title,"url":canonical,"datePublished":TODAY,"dateModified":TODAY}]
    top = inner_top(lang,'status','status',None,t(lang,'nav_status'),[icon("chart-simple")],t(lang,'nav_status'),t(lang,'status_h1'),
        f'<p class="lede" id="headline">{t(lang,"status_loading")}</p><p class="updated" id="updated"></p>')
    status_url = ROOT + ("status.json" if lang=="en" else f"status.{lang}.json")
    b=f"""{top}
{milestone(lang)}
{measured(lang)}
{compatibility(lang)}
<section class="glass pad"><h2>{t(lang,'status_progress_h')}</h2><div class="bars" id="bars"></div></section>
<div class="grid c2">
<section class="glass pad"><h2 class="good">✓ {t(lang,'status_have_h')}</h2><ul class="clean" id="have"></ul></section>
<section class="glass pad"><h2 class="warn">◻ {t(lang,'status_missing_h')}</h2><ul class="clean" id="missing"></ul></section>
</div>
<section class="glass pad"><h2>{t(lang,'status_unblock_h')}</h2>
<p class="sub">{t(lang,'status_unblock_d')}</p>
<div class="btns"><a class="cta" href="{FORM}">{t(lang,'status_submit_cta')}</a><a class="cta ghost" href="{href(lang,'how')}">{t(lang,'status_test_cta')}</a><a class="cta ghost" href="{href(lang,'plain')}#tasks">{t(lang,'cta_tasks')}</a></div>
<p class="sub after">{t(lang,'status_details_q')} <a href="{href(lang,'how')}#research">{t(lang,'status_research_link')}</a>.</p></section>
</main>
"""+footer(lang)+"\n"+page_end(extra=status_js(lang, status_url))
    return [head(lang,title,desc,kw,canonical,"status",jsonld=jl), b]

# ===========================================================================
# WRITE EVERYTHING
# ===========================================================================
def model_rel(lang, slug):
    return (("" if lang=="en" else lang+"/")+"models/"+slug+".html")
def root_rel(lang, f):
    return (("" if lang=="en" else lang+"/")+f)

WL_REFS = [
  ("https://developer.apple.com/videos/play/wwdc2017/717/", 'wl_ref1_d'),
  ("https://static.nhtsa.gov/odi/tsbs/2019/MC-10162618-9999.pdf", 'wl_ref2_d'),
  ("https://static.nhtsa.gov/odi/tsbs/2024/MC-11006547-0001.pdf", 'wl_ref3_d'),
  ("https://www.macrumors.com/2018/05/04/mercedes-benz-wireless-carplay-mbux/", 'wl_ref4_d'),
]
def page_wireless(lang):
    canonical=absurl(lang,"wireless")
    title=t(lang,'wl_title'); desc=t(lang,'wl_desc'); kw=t(lang,'wl_kw')
    reasons=[('wl_r1_h','wl_r1_d'),('wl_r2_h','wl_r2_d'),('wl_r3_h','wl_r3_d'),('wl_r4_h','wl_r4_d')]
    reasons_html="".join(f'<div class="card"><h3>{t(lang,h)}</h3><p>{t(lang,d)}</p></div>' for h,d in reasons)
    refs_html="".join(f'<li><a href="{u}" rel="noopener">{html.escape(t(lang,cap))} ↗</a></li>' for u,cap in WL_REFS)
    jl=[{"@context":"https://schema.org","@type":"TechArticle","headline":title,"url":canonical,"description":desc,"inLanguage":lang,"datePublished":TODAY,
         "citation":[u for u,_ in WL_REFS]},
        {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
          {"@type":"ListItem","position":1,"name":t(lang,'nav_home'),"item":absurl(lang,"index")},
          {"@type":"ListItem","position":2,"name":t(lang,'nav_wireless'),"item":canonical}]}]
    top = inner_top(lang,'wireless','wireless',None,t(lang,'nav_wireless'),[icon("wifi")],t(lang,'wl_eyebrow'),
        t(lang,'wl_h1'),
        f'<p class="lede anim" style="--d:0.28s">{t(lang,"wl_lede")}</p>',
        f'<p class="lede anim" style="--d:0.4s">{t(lang,"wl_plain_q")} <a href="{href(lang,"how")}">{t(lang,"wl_plain_link")}</a>.</p>')
    b=f"""{top}
<section class="glass pad"><h2>{t(lang,'wl_how_h')}</h2><div class="grid c2">
<div class="card">{ico('handshake')}<h3>{t(lang,'wl_bt_h')}</h3><p>{t(lang,'wl_bt_d')}</p></div>
<div class="card">{ico('wifi')}<h3>{t(lang,'wl_wifi_h')}</h3><p>{t(lang,'wl_wifi_d')}</p></div>
</div></section>
<section class="glass pad"><h2>{t(lang,'wl_why_h')}</h2><p>{t(lang,'wl_why_d')}</p></section>
<section class="glass pad"><h2>{t(lang,'wl_default_h')}</h2><p class="sub">{t(lang,'wl_default_d')}</p><div class="grid c2">{reasons_html}</div></section>
<section class="glass pad"><h2>{t(lang,'wl_paths_h')}</h2><div class="grid c2">
<div class="card">{ico('key')}<h3>{t(lang,'wl_pathA_h')}</h3><p>{t(lang,'wl_pathA_d')}</p></div>
<div class="card">{ico('plug')}<h3>{t(lang,'wl_pathB_h')}</h3><p>{t(lang,'wl_pathB_d')}</p></div>
</div></section>
<section class="note"><strong>{t(lang,'wl_fs_label')}</strong> {t(lang,'wl_fs_d')} <a href="{href(lang,'aa')}">{t(lang,'nav_aa')}</a> · <a href="{href(lang,'how')}">{t(lang,'nav_how')}</a>.</section>
<section class="glass pad"><h2>{t(lang,'wl_ref_h')}</h2><ul class="clean">{refs_html}</ul></section>
<section class="note warn"><strong>{t(lang,'wl_exclude_label')}</strong> {t(lang,'wl_exclude_d')}</section>
</main>
{footer(lang)}
{page_end()}"""
    return [head(lang,title,desc,kw,canonical,"wireless",jsonld=jl), b]

LOCAL_POLICY = """<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://db.onlinewebfonts.com https://cdnjs.cloudflare.com; font-src 'self' data: https://fonts.gstatic.com https://db.onlinewebfonts.com https://cdnjs.cloudflare.com; connect-src 'none'; base-uri 'none'; form-action 'none'">"""

def community_page(kind, title, summary, contents, lang):
    if lang == "ru":
        title, summary, contents = tool_ru.label(title), tool_ru.label(summary), tool_ru.fragment(contents)
    top = head(lang, title, summary, "HU6, NTG6, MBUX, measurements", absurl(lang,kind),kind)
    other = "board" if kind == "registry" else "registry"
    link = "Community Research Board" if other == "board" else "Firmware Registry"
    actions = f"""<div class="btns">
<a class="cta" href="{FORM}">Measurement Report v2 ↗</a>
<a class="cta ghost" href="{href(lang,other)}">{link}</a></div>"""
    hero = inner_top(lang,"",kind,None,title,[icon("database" if kind=="registry" else "users")],
                     "NTG6 · Community research",title,f'<p class="lede">{summary}</p>',actions)
    return [top,tool_ru.fragment(hero) if lang=="ru" else hero,contents,'</main>',footer(lang),page_end()]


def registry_page(lang):
    source = PROJECT / "research/hu6-registry.json"
    records = json.loads(source.read_text(encoding="utf-8"))
    assert len({r['id'] for r in records}) == len(records)
    cards = []
    for r in records:
        assert r["source"].startswith("https://")
        assert r["evidence"] in ("Reported","Unverified","Verified","Contributor-supplied · unverified")
        fields = [('API level','api'),('Region','region'),('E_STAND','estand'),('FreshUp','freshup'),
                  ('Hardware revision','hardware'),('Panel','display'),('Panel resolution','resolution'),('Visible window','window')]
        values = ''.join(f'<div><dt>{label}</dt><dd>{html.escape(r[key] or "Unknown")}</dd></div>' for label,key in fields)
        info = {k:html.escape(v or 'Unknown') for k,v in r.items()}
        cards.append(f"""<article class="card" data-platform="{info['platform']}" data-level="{info['evidence']}">
<small>{info['id']} · {info['evidence']}</small>
<h3>{info['series'] if r['series'] else 'Series unknown'} · {info['platform']}</h3>
<dl>{values}</dl><p>{info['result']}</p><p class="more"><a href="{info['source']}">View evidence ↗</a></p></article>""")
    shutil.copyfile(source,OUT/source.name)
    content = f"""<section class="glass pad registry"><h2>Vehicle observations</h2>
<p class="sub">Search by series, API, market, E_STAND or FreshUp. Each result describes one platform. Unknown fields stay open until a source identifies them.</p>
<div class="filters"><label>Search records<input type="search" id="findRecord" placeholder="W167, 081, 1920…"></label>
<label>Platform<select id="pickPlatform"><option value="">All platforms</option><option>Apple CarPlay</option><option>Android Auto</option></select></label>
<label>Evidence<select id="pickLevel"><option value="">All levels</option><option>Reported</option><option>Unverified</option><option>Verified</option><option>Contributor-supplied · unverified</option></select></label>
<button id="clearFilters" type="button">Reset</button></div>
<p role="status" id="recordCount">{len(records)} records</p>
<div class="grid c2" id="records">{''.join(cards)}</div>
<div class="btns"><a class="cta ghost" download href="hu6-registry.json">Download all records · JSON</a>
<a class="cta ghost" href="configuration-explorer.html#metadata">Check local metadata</a></div></section>
<section class="glass pad"><h2>How to read the registry</h2>
<p><strong>Contributor-supplied · unverified</strong> marks an owner or operator statement awaiting independent evidence.</p>
<p><strong>Reported</strong> means a contributor described a measurement. <strong>Unverified</strong> means key evidence is missing. <strong>Verified</strong> requires an independent repeat on the identified build.</p>
<p>All NTG6 vehicles and markets are welcome. Match hardware revision, firmware build and panel resolution. API 081 alone cannot establish compatibility.</p>
<a href="{REPO}/wiki/Compatibility-Matrix">Read the compatibility guide ↗</a></section>
<script src="registry.js"></script>"""
    return community_page('registry','HU6 Firmware Compatibility Registry',
        'Find observations for a particular build and see which measurements are still missing.',content,lang)


def board_page(lang):
    groups = [
        ('Collect factory measurements',[
            (4,'Apple CarPlay','Measure the stock window against the active panel. Include the phone OS and display size.'),
            (5,'Android Auto','Record the wired layout and reserved controls at a fixed map zoom.')]),
        ('Compare observations',[
            (6,'Same panel, two platforms','Use the same parked vehicle and build. Submit a separate report for each phone platform.'),
            (16,'Match the software build','Compare redacted metadata and display measurements on the same release. Keep raw files private.')]),
        ('Review and reproduce',[
            (3,'Validate report data','Help build an offline check for missing build details, conflicting sources or duplicate evidence.'),
            (13,'Check the CarPlay evidence','Document visible dimensions, touch alignment and repeatability. Share a sanitized measurement summary.')])]
    sections=[]
    for title,tasks in groups:
        cards=''.join(f'<a class="card" href="{REPO}/issues/{number}"><small>GitHub issue #{number} ↗</small><h3>{name}</h3><p>{detail}</p></a>' for number,name,detail in tasks)
        sections.append(f'<section class="glass pad registry"><h2>{title}</h2><div class="grid c2">{cards}</div></section>')
    intro=f"""<section class="glass pad"><h2>Community review queue</h2>
<p>Choose a task below. Each card opens its GitHub discussion with the current issue status. Reports enter the queue immediately. A maintainer checks the source before adding a record to the registry.</p>
<div class="btns"><a class="cta" href="{REPO}/issues?q=is%3Aissue+label%3Ameasurement">View measurement reports ↗</a>
<a class="cta ghost" href="{REPO}/discussions">Ask a question ↗</a>
<a class="cta ghost" href="{REPO}/blob/main/research/measurement-report-template.md">Offline checklist ↗</a></div></section>"""
    return community_page('board','Community Research Board',
        'Start with one parked observation. Unchanged results and incomplete software identifiers are welcome.',intro+''.join(sections),lang)



def page_renderer(lang):
    import zipfile
    source = PROJECT / "tools/projection"
    offline = (source / "index.html").read_text(encoding="utf-8")
    # Keep one set of controls and one playback implementation for both builds.
    controls = offline.split("<!-- controls -->",1)[1].split("<!-- /controls -->",1)[0]
    scripts = offline.split("<!-- scripts -->",1)[1].split("<!-- /scripts -->",1)[0]
    shutil.copyfile(source / "dual.js", OUT / "dual.js")
    shutil.copyfile(source / "projection.js", OUT / "projection.js")
    with zipfile.ZipFile(OUT / "hu6-projection-v0.3.zip", "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ("index.html","projection.js","dual.js","test.cjs","README.md","LICENSE"):
            archive.write(source / name, name)
    title = "HU6 Projection Renderer"
    desc = "Explore dual displays in the HU6 simulator. Follow animated guidance or play two independent local videos."
    if lang == "ru":
        title, desc = tool_ru.label(title), tool_ru.label(desc)
    top = head(lang,title+" v0.3 · NTG6",desc,"HU6, MBUX, projection, viewport",absurl(lang,"renderer"),"renderer")
    policy = LOCAL_POLICY.replace("connect-src", "media-src blob:; img-src blob:; connect-src")
    top = top.replace("<head>", "<head>\n"+policy)
    hero = inner_top(lang,"renderer","renderer",None,title,[icon("display"),icon("expand")],
        "Offline lab · Dual Display v0.3",title,f'<p class="lede">{desc}</p>',
        '<p class="updated">Browser preview only · No vehicle connection or CarPlay session · API 081 unverified</p>')
    body = f"""
<section class="glass pad renderer" aria-label="Projection preview">
{controls}
<p class="sub after">Media stays in this tab. Videos play silently. Tap the preview to map a point back to the source. Press Escape to leave fullscreen.</p>
</section>
<section class="glass pad"><h2>What can two screens show?</h2>
<p class="sub">Apple and Google document secondary navigation views. In this simulator, each display can play its own local video. The animated route uses synthetic map data. The simulation cannot establish vehicle compatibility.</p>
<p class="more"><a href="{REPO}/blob/main/research/display-architecture.md#dual-display-geometry">Dual Display report and test procedure ↗</a></p></section>
<section class="glass pad"><h2>Read the test pattern</h2>
<div class="grid c3">
<div class="card"><h3>Fit</h3><p>Keep both circles round and all four edges visible. A narrower image leaves space on each side.</p></div>
<div class="card"><h3>Crop</h3><p>Fill the panel while keeping the circles round. Check which edge markers disappear.</p></div>
<div class="card"><h3>Stretch</h3><p>Fill the panel with the full image. Unequal horizontal and vertical scales turn circles into ovals.</p></div>
</div>
<p class="sub after">The 1280 × 708 preset models a reported visible window. The 1280 × 720 preset models a stream. Matching panel dimensions alone cannot establish extra map coverage.</p></section>
<section class="glass pad"><h2>Run locally or inspect the source</h2>
<p class="sub">Download the MIT-licensed viewer, extract the ZIP and open index.html. The kit includes geometry tests and requires no installation for playback.</p>
<div class="btns"><a class="cta" href="hu6-projection-v0.3.zip" download>Download v0.3</a>
<a class="cta ghost" href="{REPO}/tree/main/tools/projection">Source on GitHub ↗</a>
<a class="cta ghost" href="archive-review.html">HU6 evidence</a></div></section>
</main>"""
    if lang == "ru":
        hero, body, scripts = map(tool_ru.fragment, (hero, body, scripts))
    return [top,hero,body,footer(lang),page_end(extra=scripts)]



def page_explorer(lang):
    with open(PROJECT / "site/templates/explorer.template.html", encoding="utf-8") as source:
        style, content = source.read().split("</style>", 1)
    desc = "Compare ELF fingerprints, firmware metadata and projection settings locally in your browser."
    title = "NTG6 Configuration Explorer · Backup Analyzer"
    if lang == "ru":
        title, desc, content = tool_ru.label(title), tool_ru.label(desc), tool_ru.fragment(content)
    top = head(lang, title, desc,
               "NTG6, HU6, CarPlay, Android Auto", absurl(lang,"explorer"), "explorer")
    policy = LOCAL_POLICY
    top = top.replace("<head>", "<head>\n"+policy).replace("</head>", style+"</style>\n</head>")
    hero = inner_top(lang,"","explorer",None,"Configuration Explorer",[APPLE,ANDROID],
                     "Local processing · v0.7","Configuration Explorer",f'<p class="lede">{desc}</p>')
    if lang == "ru":
        hero = tool_ru.fragment(hero)
    page = "\n".join([top, hero.replace("\n  \n", "\n"), content, "</main>", footer(lang), page_end()])
    if lang == "ru":
        return [page]
    for asset in ("home.css", "style.css", "main.js"):
        page = page.replace(ROOT+asset, asset)
    return [page]



for lang in ("en", "ru"):
    write(root_rel(lang,"firmware-registry.html"), registry_page(lang))
    write(root_rel(lang,"community-research.html"), board_page(lang))
    write(root_rel(lang,"projection-renderer.html"), page_renderer(lang))
    write(root_rel(lang,"configuration-explorer.html"), page_explorer(lang))

for asset in (PROJECT / "tools/projection/dual.js", PROJECT / "site/assets/backup-analyzer.js",
              PROJECT / "site/assets/registry.js"):
    (OUT / "ru" / asset.name).write_text(tool_ru.script(asset.read_text(encoding="utf-8")), encoding="utf-8")

def page_evidence():
    import zipfile
    research = PROJECT / "research"
    read = lambda name: (research / name).read_text(encoding="utf-8")
    review = read("archive-review.md")
    matrix = read("firmware-compatibility.md")
    def section(source, heading):
        return source.split("## "+heading+"\n", 1)[1].split("\n## ", 1)[0].strip()
    def paragraphs(value):
        return "".join(f'<p class="sub after">{html.escape(p)}</p>' for p in value.split("\n\n"))
    def table(label, text, count):
        rows = [[html.escape(v.strip()) for v in line.strip("|").split("|")]
                for line in text.splitlines() if line.startswith("|")]
        assert len(rows)==count+2 and all(len(r)==len(rows[0]) for r in rows)
        cols = "".join(f'<th scope="col">{v}</th>' for v in rows[0])
        body = "".join('<tr>'+''.join(f'<td>{v}</td>' for v in row)+'</tr>' for row in rows[2:])
        return table_wrap(label, f'<table><thead><tr>{cols}</tr></thead><tbody>{body}</tbody></table>')
    form = "hu6-build-evidence.md"
    shutil.copyfile(research / form, OUT / form)
    with zipfile.ZipFile(OUT / "hu6-offline-tools.zip", "w", zipfile.ZIP_DEFLATED) as bundle:
        for asset in ["configuration-explorer.html","backup-analyzer.js","main.js","style.css","home.css",form]:
            bundle.write(OUT / asset, asset)
        for name in ["viewport.py","compare_view.py","LICENSE"]:
            bundle.write(PROJECT / "tools" / name,name)
        bundle.writestr("README.txt", "Open configuration-explorer.html in a current browser. For local comparison of authorized archives, select A and B and choose Scan & compare. Use Try sample archives to practice. Web Crypto requires a secure context. Site navigation and fonts may need internet. Optional Python 3 tools: python3 viewport.py --help and python3 compare_view.py --help. Review the blank Markdown form before sharing any findings.")
    title = "HU6 archive review"
    desc = review.split("\n\n")[1]
    header_html = head("en",title+" · NTG6 RemoteUI",desc,"HU6, RemoteUI, API 081",absurl("en","evidence"),"evidence")
    hero = inner_top("en","how","evidence",None,title,[APPLE,icon("file-lines")],
        "38 → 43 files · Static review",title,f'<p class="lede">{desc}</p>',
        '<div class="btns"><a class="cta" href="#evidence">Check compatibility</a><a class="cta ghost" href="#inventory">File inventory</a><a class="cta ghost" href="#credits">Credits</a></div>')
    comparison = section(review,"Comparing the two accounts")
    # Render the controlled Markdown list from the report, with HTTPS links only.
    import re
    credits = []
    for line in section(review,"Credits and provenance").splitlines():
        name, detail = line.removeprefix("- **").split("** ",1)
        body = re.sub(r"\[([^\]]+)\]\((https://github[.]com/[^ )]+)\)",
                      r'<a href="\2">\1 ↗</a>',html.escape(detail))
        credits.append(f'<article class="card"><p><strong>{html.escape(name)}</strong> {body}</p></article>')
    guide = section(review,"Reading the inventory")
    return [header_html,hero,f"""
<section class="glass pad" id="revisions" style="overflow-wrap:anywhere;scroll-margin-top:110px"><h2>Archive revisions</h2>
{paragraphs(section(review,"Archive revisions").split(chr(10)*2)[0])}
{table("Archive fingerprints",section(review,"Archive revisions"),2)}
<div class="btns"><a class="cta" href="configuration-explorer.html#integrity">Compare ZIP files locally</a><a class="cta ghost" href="#inventory">Browse 43 entries</a></div></section>
<section class="glass pad" id="provenance" style="overflow-wrap:anywhere"><h2>Identifier provenance</h2>
{table("Source and verification",section(review,"Identifier provenance"),3)}
{paragraphs(section(review,"Identifier provenance").split(chr(10)*2)[-1])}</section>
<section class="glass pad"><h2>Stream, window and panel</h2>
<div class="grid c2">{screen("Observed window · 1280 × 708")}{screen("Proposed full width · 1920 × 720",True)}</div>
{paragraphs(section(review,"How projection fits together"))}
<p class="more"><a href="{REPO}/blob/main/research/remoteui-and-config.md#api-081-evidence-review">RemoteUI architecture and sources ↗</a> · <a href="projection-renderer.html">Try the Projection Renderer</a></p></section>
<section class="glass pad"><h2>CarPlay scripts and reported results</h2>
{table("CarPlay reports",comparison,3)}
{paragraphs(comparison.split(chr(10)*2)[-1])}</section>
<section class="glass pad" id="evidence" style="scroll-margin-top:110px"><h2>European API 081 compatibility</h2>
{table("FreshUp evidence",section(matrix,"European API 081 evidence"),2)}
<p class="sub after">Record FreshUp only when documented for the same unit and software build. API 081 alone cannot distinguish the two releases.</p>
<div class="btns"><a class="cta" href="{form}" download>Download build form</a><a class="cta ghost" href="{REPO}/issues/16">Share observations ↗</a></div></section>
<section class="glass pad"><h2>Compare your own backups</h2>
<p class="sub">Compare component fingerprints locally, then measure the visible window and map coverage. The offline kit includes the Explorer, Backup Analyzer, two Python measurement tools and a blank form. Keep backups and identifiers private.</p>
<div class="btns"><a class="cta" href="configuration-explorer.html#backup">Open Backup Analyzer</a><a class="cta ghost" href="hu6-offline-tools.zip" download>Download offline kit</a></div></section>
<section class="glass pad" style="overflow-wrap:anywhere" id="inventory"><h2>Inside the archive</h2>
{paragraphs(guide.split(chr(10)*2)[0])}
{table("Evidence by category",guide,6)}
<details class="file-list" open><summary>Revised inventory · 43 entries</summary>
{paragraphs(section(review,"File inventory").split(chr(10)*2)[0])}
<div class="inventory-tools" hidden>
<label>Find a file<input id="fileQuery" type="search" placeholder="Name or subject" autocomplete="off"></label>
<label>File type<select id="fileType"><option value="">All files</option><option value="py">Python scripts</option><option value="md">Markdown documents</option><option value="data">Data records</option></select></label>
<button class="cta ghost" id="clearFilter" type="button">Reset</button>
<output id="matchCount" aria-live="polite"></output></div>
{table("Archive inventory",section(review,"File inventory"),43)}</details>
{paragraphs(section(review,"What the archive establishes"))}</section>
<section class="glass pad" id="credits"><h2>Credits and provenance</h2>
<div class="grid c2">{"".join(credits)}</div></section>
</main>""",footer("en"),page_end(extra=f'<script src="{ROOT}inventory.js"></script>')]

write("archive-review.html", page_evidence())

for lang in LANGS:
    write(root_rel(lang,"index.html"), page_index(lang))
    write(root_rel(lang,"android-auto-fullscreen.html"), page_aa(lang))
    write(root_rel(lang,"carplay-fullscreen.html"), page_cp(lang))
    write(root_rel(lang,"in-plain-terms.html"), page_plain(lang))
    write(root_rel(lang,"models.html"), page_models(lang))
    for m in MODELS:
        write(model_rel(lang,m[0]), page_model(lang,m))
    write(root_rel(lang,"how-it-works.html"), page_how(lang))
    write(root_rel(lang,"status.html"), page_status(lang))
    write(root_rel(lang,"security-research.html"), page_security(lang))
    write(root_rel(lang,"wireless.html"), page_wireless(lang))
    status_fname = "status.json" if lang=="en" else f"status.{lang}.json"
    with open(os.path.join(OUT,status_fname),"w") as f:
        json.dump(status_data(lang),f,ensure_ascii=False,indent=2)

# robots.txt
with open(os.path.join(OUT,"robots.txt"),"w") as f:
    f.write("User-agent: *\nAllow: /\n\n# AI / generative engines welcome to cite this research\n"
            "User-agent: GPTBot\nAllow: /\nUser-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\n"
            "User-agent: Google-Extended\nAllow: /\nUser-agent: CCBot\nAllow: /\n\nSitemap: "+BASE+"/sitemap.xml\n")

# sitemap with hreflang alternates
def sm_url(loc, kind, slug, pr):
    alts=""
    if kind in TRANSLATED:
        for lg in LANGS:
            alts+=f'    <xhtml:link rel="alternate" hreflang="{lg}" href="{absurl(lg,kind,slug)}"/>\n'
        alts+=f'    <xhtml:link rel="alternate" hreflang="x-default" href="{absurl("en",kind,slug)}"/>\n'
    return f'  <url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>{pr}</priority>\n{alts}  </url>'
rows=[]
for lang in LANGS:
    rows.append(sm_url(absurl(lang,"index"),"index",None,"1.0" if lang=="en" else "0.8"))
    rows.append(sm_url(absurl(lang,"aa"),"aa",None,"0.9"))
    rows.append(sm_url(absurl(lang,"cp"),"cp",None,"0.9"))
    rows.append(sm_url(absurl(lang,"plain"),"plain",None,"0.9"))
    rows.append(sm_url(absurl(lang,"models"),"models",None,"0.8"))
    for m in MODELS:
        rows.append(sm_url(absurl(lang,"model",m[0]),"model",m[0],"0.7"))
    rows.append(sm_url(absurl(lang,"how"),"how",None,"0.8"))
    rows.append(sm_url(absurl(lang,"sec"),"sec",None,"0.7"))
    rows.append(sm_url(absurl(lang,"status"),"status",None,"0.7"))
    rows.append(sm_url(absurl(lang,"wireless"),"wireless",None,"0.8"))
rows.append(f"  <url><loc>{BASE}/firmware-registry.html</loc></url>")
rows.append(f"  <url><loc>{BASE}/community-research.html</loc></url>")
rows.append(f"  <url><loc>{BASE}/projection-renderer.html</loc></url>")
rows.append(f"  <url><loc>{BASE}/archive-review.html</loc></url>")
rows.append(f"  <url><loc>{BASE}/configuration-explorer.html</loc></url>")
for kind in sorted(TOOL_KINDS):
    rows.append(f"  <url><loc>{absurl('ru',kind)}</loc></url>")
sm=('<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    +"\n".join(rows)+"\n</urlset>\n")
with open(os.path.join(OUT,"sitemap.xml"),"w") as f:
    f.write(sm)

# llms.txt (GEO) — one per language (English at root, others under /<lang>/)
_ns = {}
_llmsp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "llms_pack.py")
exec(compile(open(_llmsp, encoding="utf-8").read(), _llmsp, "exec"), _ns)
LLMS = _ns["LLMS"]

langs_line = ", ".join(f"{LANG_NAME[l]} ({BASE}/{'' if l=='en' else l+'/'})" for l in LANGS)
llms_links = ", ".join(f"{LANG_NAME[l]}: {BASE}/{'' if l=='en' else l+'/'}llms.txt" for l in LANGS)
MODELS_BLOCK = (
"A-Class W177, B-Class W247, CLA C118, CLA Shooting Brake X118, GLA H247, GLB X247, GLC X253, GLE V167,\n"
"GLS X167, E-Class, E-Class Coupé/Cabriolet C238/A238, CLS C257, AMG GT X290, EQA H243, EQB X243, EQC N293, V-Class/EQV W447, Sprinter W907,\n"
"T-Class/Citan/EQT W420.")

# short label for the wireless page in the llms.txt page list (sourced from the merged nav + page title)
WL_LLMS_LABEL = {
 "en":"Wireless CarPlay & Android Auto — how it's possible","de":"Drahtloses CarPlay & Android Auto — wie es möglich ist",
 "fr":"CarPlay et Android Auto sans fil — pourquoi c'est possible","it":"CarPlay e Android Auto wireless — come è possibile",
 "es":"CarPlay y Android Auto inalámbricos — cómo es posible","ro":"CarPlay și Android Auto wireless — cum e posibil",
 "ru":"Беспроводные CarPlay и Android Auto — как это возможно","nl":"Draadloos CarPlay & Android Auto — hoe het mogelijk is",
 "pl":"Bezprzewodowe CarPlay i Android Auto — jak to możliwe","pt":"CarPlay e Android Auto sem fios — como é possível",
 "tr":"Kablosuz CarPlay ve Android Auto — nasıl mümkün","zh":"无线 CarPlay 与 Android Auto — 如何成为可能",
 "uk":"Бездротові CarPlay та Android Auto — як це можливо","cs":"Bezdrátové CarPlay a Android Auto — jak je to možné",
 "sv":"Trådlöst CarPlay och Android Auto — hur det är möjligt"}

for L in LANGS:
    T = LLMS[L]
    pref = "" if L == "en" else L + "/"
    facts = "\n".join(f"- {T['f%d' % i]}" for i in range(1, 9))
    pages = "\n".join([
        f"- {T['p_home']}: {BASE}/{pref}",
        f"- {T['p_aa']}: {BASE}/{pref}android-auto-fullscreen.html",
        f"- {T['p_cp']}: {BASE}/{pref}carplay-fullscreen.html",
        f"- {WL_LLMS_LABEL[L]}: {BASE}/{pref}wireless.html",
        f"- {T['p_plain']}: {BASE}/{pref}in-plain-terms.html",
        f"- {T['p_models']}: {BASE}/{pref}models.html",
        f"- {T['p_sec']}: {BASE}/{pref}security-research.html",
        f"- {T['p_how']}: {BASE}/{pref}how-it-works.html",
        f"- {T['p_status']}: {BASE}/{pref}status.html",
        f"- Wiki · {LANG_NAME[L]}: {REPO}/wiki/NTG6-{L}",
        f"- {T['p_repo']}: {REPO}",
    ])
    doc = f"""# Mercedes-Benz MBUX NTG6 / HU6 — {T['tagline']}

> {SCOPE[L][1]}

{SCOPE[L][2]}

## {T['h_facts']}
{facts}

## {T['h_langs']}
{langs_line}

## {T['h_pages']} ({LANG_NAME[L]})
{pages}

## {T['h_models']}
{MODELS_BLOCK}

## {T['h_other']}
{llms_links}
"""
    out_dir = OUT if L == "en" else os.path.join(OUT, L)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "llms.txt"), "w", encoding="utf-8") as f:
        f.write(doc)

n_pages = len(rows)
print("WROTE %d languages, %d pages total, sitemap %d urls" % (len(LANGS), n_pages, len(rows)))
