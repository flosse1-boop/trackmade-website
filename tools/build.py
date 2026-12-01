#!/usr/bin/env python3
"""Baut alle Seiten von trackmade.de (DE + EN) aus einer Quelle. Aufruf: python3 tools/build.py

Stand 01.12.2026: an die App angepasst (Bau-Begleiter, Bibliothek, Automationen, Apple Health, Premium-Grenzen,
neue Wege in den Einstellungen) und optisch überarbeitet (Kachel-Mosaik, runde Schrift wie in der App, echte Bilder).
Wichtig: Seiten nicht von Hand ändern, sondern hier – sonst gehen Änderungen beim nächsten Bauen verloren.
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = "Florian Felix Scheuermann"
STREET = "Nördliche Auffahrtsallee 45"
CITY = "80638 München"
COUNTRY_DE, COUNTRY_EN = "Deutschland", "Germany"
MAIL = "support@trackmade.de"
TESTFLIGHT = "https://testflight.apple.com/join/fju6zgPs"
STAND_DE, STAND_EN = "Stand: 1. Dezember 2026", "Last updated: December 1, 2026"


def page(lang, title, description, body, other, current):
    """Rahmen jeder Seite. `other` = dieselbe Seite in der anderen Sprache, `current` = aktiver Menüpunkt."""
    up = "../" if lang == "en" else ""
    home = "./" if lang == "de" else "./"
    nav = ({"support": "support.html", "privacy": "datenschutz.html", "imprint": "impressum.html"} if lang == "de"
           else {"support": "support.html", "privacy": "privacy.html", "imprint": "imprint.html"})
    labels = ({"support": "Support", "privacy": "Datenschutz", "imprint": "Impressum"} if lang == "de"
              else {"support": "Support", "privacy": "Privacy", "imprint": "Legal Notice"})
    switch_label, switch_href = ("English", f"en/{other}") if lang == "de" else ("Deutsch", f"../{other}")

    def link(key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<a href="{nav[key]}"{cur}>{labels[key]}</a>'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="theme-color" content="#C8F04B">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://trackmade.de/img/icon-1024.png">
<link rel="stylesheet" href="{up}style.css">
<link rel="icon" href="{up}img/icon.png">
<link rel="apple-touch-icon" href="{up}img/apple-touch-icon.png">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="{home}"><img src="{up}img/icon.png" alt="" width="34" height="34"> Trackmade</a>
  <nav class="topnav">{link('support')}<a class="lang" href="{switch_href}" hreflang="{'en' if lang == 'de' else 'de'}">{switch_label}</a></nav>
</div></header>
{body}
<footer><div class="wrap">
  <span>© 2026 Trackmade</span>
  <nav>{link('support')}{link('privacy')}{link('imprint')}</nav>
</div></footer>
</body>
</html>
"""


def write(rel, html):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        f.write(html)
    print("✓", rel)


# ---------- Startseite ----------
# Kleine Kacheln rund ums iPhone: wie auf dem Startbildschirm der App (Farbe, Symbol, Zahl, kurzer Text).
def tile(color, glyph, value, label, cls=""):
    return (f'<div class="tile {cls}" style="--c:var(--{color})"><span class="glyph" aria-hidden="true">{glyph}</span>'
            f'<b>{value}</b><span>{label}</span></div>')


T = {
    "de": dict(
        title="Trackmade – deine eigene Tracking-App fürs iPhone",
        desc="Trackmade: Wasser, Training, Gewohnheiten, Schlaf, Abos und alles andere – als Module, die du selbst baust. Kein Konto, keine Werbung, deine Daten bleiben auf deinem iPhone.",
        h1="Track, was dir wichtig ist.<br>Genau so, wie du es willst.",
        lead="Wasser, Liegestütze, Schlaf, Abos, Lesen – oder etwas ganz Eigenes. Jedes Modul wird zu einer Kachel, und zusammen ergeben sie ein Bild von deinem Alltag.",
        cta="Jetzt in TestFlight testen",
        cta_note="Kostenlos. Vorher die App „TestFlight“ aus dem App Store laden.<br>Für iPhone mit iOS 27 oder neuer.",
        tiles=[tile("blue", "💧", "1,25 l", "Wasser heute", "t1"), tile("orange", "💪", "35 / 50", "Liegestütze", "t2"),
               tile("green", "🏃", "1,7 km", "Laufen", "t3"), tile("purple", "🧘", "5:00", "Meditation", "t4"),
               tile("pink", "🔥", "12 Tage", "Serie", "t5"), tile("teal", "😴", "7:40 h", "Schlaf", "t6")],
        alt_home="Startbildschirm von Trackmade mit Kacheln für Wasser, Liegestütze, Laufen, To-dos, Lesen und Meditation",
        steps_h="In drei Schritten zu deinem Modul",
        steps_lead="Kein leeres Blatt: Der Bau-Begleiter fragt dich, was du festhalten willst, und baut daraus ein fertiges Modul. Unten wächst die Vorschau bei jeder Antwort mit.",
        steps=[("Was genau?", "Tipp auf einen Vorschlag wie Liegestütze, Wasser oder Meditieren – oder gib einen eigenen Namen ein. Symbol, Farbe, Einheit und Knöpfe sind gleich passend gewählt.", "step1", "Erster Schritt: Vorschläge wie Liegestütze, Wasser, Zigaretten und Kaffee"),
               ("Was willst du sehen?", "Woche, Serie, Verlauf, Rekord, Kalender: Das Sinnvolle ist schon an. Jede Karte zeigt dir vorher, wie es aussieht.", "step3", "Ansichten zum Auswählen mit kleiner Vorschau"),
               ("Gestaltung – fertig.", "Startkachel, Farbe, Stil und Symbol wählen, „Modul anlegen“ tippen. Erinnerung, Notiz oder Foto kannst du jederzeit dazunehmen.", "step5", "Gestaltung mit Startkachel, Farbe und Vorschau")],
        more_h="Alles an einem Ort",
        more_lead="Jedes Modul ist eine eigene Seite aus Bausteinen – so groß oder klein, wie du willst.",
        alt_module="Modulseite Liegestütze mit Zähler, Woche, Serie, Rekord und Diagramm",
        features=[("Fast 30 Bausteine", "Zähler, Abhaken, Ziel, Stoppuhr, Diagramm, Kalender, Kennzahl, Notiz, Fotos, Checkliste und mehr. Halten, ziehen, an der Ecke größer ziehen – alles rastet sauber ein."),
                  ("Automationen", "Wenn … dann …: Ziel erreicht → abhaken, 20 Uhr und noch nichts eingetragen → erinnern. Auch über Module hinweg."),
                  ("Apple Health", "Schritte, Schlaf, Puls, Gewicht, Blutdruck und viele weitere Werte zeigt Trackmade direkt an – nur gelesen, nichts verändert."),
                  ("Widgets", "Deine Kacheln auch auf dem Home-Bildschirm, mit Knöpfen zum Eintragen, ohne die App zu öffnen."),
                  ("Eigene Tabs", "Ordne Module in Bereiche wie Fitness, Arbeit oder Zuhause – jeder Tab mit eigenem Startbildschirm."),
                  ("Deine Gestaltung", "Themen wie Schnee oder Polarlicht, eigene Hintergründe, eigene Farben und App-Icons.")],
        lib_h="Oder fertig aus der Bibliothek",
        lib_lead="Zwanzig Vorlagen von Fitness-Tagebuch über Abos bis Urlaub – jede mit echter Vorschau, mit einem Tipp hinzugefügt. Jeden Tag gibt es neue Empfehlungen.",
        alt_library="Bibliothek mit Filter, Empfehlung Fitness-Tagebuch und weiteren Vorlagen",
        privacy_h="Deine Daten bleiben deine.",
        privacy_text="Kein Konto, kein Server, keine Werbung, kein Tracking. Alles bleibt auf deinem iPhone – und, wenn du willst, in deiner eigenen iCloud.",
        privacy_link=("Datenschutzerklärung lesen", "datenschutz.html"),
        price_h="Kostenlos starten",
        free=("Kostenlos", ["4 Module", "Alle Bausteine und Vorlagen", "Automationen und Erinnerungen", "Apple Health und Widgets", "iCloud-Sicherung"]),
        prem=("Premium – einmal kaufen", ["Unbegrenzt Module", "Bis zu 4 eigene Tabs", "Themen wie Schnee und Polarlicht", "12 App-Icons", "Kein Abo, 7 Tage gratis testen"]),
        end_h="Bau dir deine App.",
    ),
    "en": dict(
        title="Trackmade – your own tracking app for iPhone",
        desc="Trackmade: water, workouts, habits, sleep, subscriptions and everything else – as modules you build yourself. No account, no ads, your data stays on your iPhone.",
        h1="Track what matters to you.<br>Exactly the way you want it.",
        lead="Water, push-ups, sleep, subscriptions, reading – or something all your own. Every module becomes a tile, and together they paint a picture of your day.",
        cta="Try it now in TestFlight",
        cta_note="Free. First get the “TestFlight” app from the App Store.<br>For iPhone with iOS 27 or later.",
        tiles=[tile("blue", "💧", "1.25 l", "Water today", "t1"), tile("orange", "💪", "35 / 50", "Push-ups", "t2"),
               tile("green", "🏃", "1.7 km", "Running", "t3"), tile("purple", "🧘", "5:00", "Meditation", "t4"),
               tile("pink", "🔥", "12 days", "Streak", "t5"), tile("teal", "😴", "7:40 h", "Sleep", "t6")],
        alt_home="Trackmade home screen with tiles for water, push-ups, running, to-dos, reading and meditation",
        steps_h="Your module in three steps",
        steps_lead="No blank page: the build guide asks what you want to track and turns your answers into a finished module. The preview grows with every answer.",
        steps=[("What exactly?", "Tap a suggestion like push-ups, water or meditation – or type your own name. Symbol, color, unit and buttons are picked to match.", "step1", "First step: suggestions like push-ups, water, cigarettes and coffee"),
               ("What do you want to see?", "Week, streak, history, record, calendar: the useful parts are already on. Every card shows you what it looks like first.", "step3", "Views to choose from, each with a small preview"),
               ("Design – done.", "Pick the home screen tile, color, style and symbol, then tap “Create Module”. Add a reminder, note or photo any time.", "step5", "Design step with home screen tile, color and preview")],
        more_h="Everything in one place",
        more_lead="Every module is its own page made of blocks – as big or small as you like.",
        alt_module="Push-ups module page with counter, week, streak, record and chart",
        features=[("Almost 30 blocks", "Counter, check-off, goal, stopwatch, chart, calendar, stat, note, photos, checklist and more. Hold, drag, pull a corner to resize – everything snaps into place."),
                  ("Automations", "If … then …: goal reached → check off, 8 pm and nothing logged yet → remind me. Even across modules."),
                  ("Apple Health", "Steps, sleep, heart rate, weight, blood pressure and many more values, shown right in Trackmade – read only, nothing changed."),
                  ("Widgets", "Your tiles on the Home Screen too, with buttons to log without opening the app."),
                  ("Your own tabs", "Sort modules into areas like fitness, work or home – each tab with its own home screen."),
                  ("Your design", "Themes like snow or aurora, your own backgrounds, custom colors and app icons.")],
        lib_h="Or ready-made from the library",
        lib_lead="Twenty templates from workout log to subscriptions to vacation – each with a real preview, added with one tap. New picks every day.",
        alt_library="Library with filter, featured workout log and more templates",
        privacy_h="Your data stays yours.",
        privacy_text="No account, no server, no ads, no tracking. Everything stays on your iPhone – and, if you like, in your own iCloud.",
        privacy_link=("Read the privacy policy", "privacy.html"),
        price_h="Start for free",
        free=("Free", ["4 modules", "All blocks and templates", "Automations and reminders", "Apple Health and widgets", "iCloud backup"]),
        prem=("Premium – buy once", ["Unlimited modules", "Up to 4 custom tabs", "Themes like snow and aurora", "12 app icons", "No subscription, 7-day free trial"]),
        end_h="Build your own app.",
    ),
}


def home(lang):
    t = T[lang]
    up = "../" if lang == "en" else ""

    def img(n):
        return f"{up}img/app/{lang}-{n}.jpg"

    def phone(n, alt, cls="", lazy=True):
        load = ' loading="lazy"' if lazy else ""
        return f'<img class="phone {cls}" src="{img(n)}" alt="{alt}" width="600" height="1300"{load}>'

    steps = "".join(
        f'<li class="step"><div class="shot">{phone(key, alt)}</div><div class="step-text"><span class="num" aria-hidden="true">{i}</span>'
        f'<h3>{h}</h3><p>{p}</p></div></li>'
        for i, (h, p, key, alt) in enumerate(t["steps"], start=1))
    features = "".join(f'<li><h3>{h}</h3><p>{p}</p></li>' for h, p in t["features"])

    def plan(name, items, cls):
        return f'<div class="plan {cls}"><h3>{name}</h3><ul>' + "".join(f"<li>{i}</li>" for i in items) + "</ul></div>"
    return f"""<main>
<section class="hero"><div class="wrap hero-grid">
  <div class="hero-text">
    <h1>{t['h1']}</h1>
    <p class="lead">{t['lead']}</p>
    <a class="cta" href="{TESTFLIGHT}">{t['cta']}</a>
    <p class="note">{t['cta_note']}</p>
  </div>
  <div class="hero-visual">
    <div class="mosaic" aria-hidden="true">{''.join(t['tiles'])}</div>
    {phone('home', t['alt_home'], 'hero-phone', lazy=False)}
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>{t['steps_h']}</h2>
  <p class="section-lead">{t['steps_lead']}</p>
  <ol class="steps">{steps}</ol>
</div></section>

<section class="band alt"><div class="wrap split">
  <div class="split-shot">{phone('module', t['alt_module'])}</div>
  <div>
    <h2>{t['more_h']}</h2>
    <p class="section-lead">{t['more_lead']}</p>
    <ul class="features">{features}</ul>
  </div>
</div></section>

<section class="band"><div class="wrap split reverse">
  <div>
    <h2>{t['lib_h']}</h2>
    <p class="section-lead">{t['lib_lead']}</p>
  </div>
  <div class="split-shot">{phone('library', t['alt_library'])}</div>
</div></section>

<section class="band privacy"><div class="wrap">
  <h2>{t['privacy_h']}</h2>
  <p>{t['privacy_text']}</p>
  <a class="text-link" href="{t['privacy_link'][1]}">{t['privacy_link'][0]}</a>
</div></section>

<section class="band"><div class="wrap">
  <h2>{t['price_h']}</h2>
  <div class="plans">{plan(t['free'][0], t['free'][1], 'free')}{plan(t['prem'][0], t['prem'][1], 'premium')}</div>
</div></section>

<section class="band end"><div class="wrap">
  <img class="end-icon" src="{up}img/icon-1024.png" alt="" width="96" height="96" loading="lazy">
  <h2>{t['end_h']}</h2>
  <a class="cta" href="{TESTFLIGHT}">{t['cta']}</a>
</div></section>
</main>"""


# ---------- Datenschutz ----------
HEALTH_DE = ("Aktivität (z. B. Schritte, Strecke, Stockwerke, aktive Kalorien, Trainingsminuten, Radfahren, Schwimmen), "
             "Körper (z. B. Gewicht, BMI, Körperfett, Taillenumfang), Herz (z. B. Puls, Ruhepuls, Herzfrequenzvariabilität, VO₂max), "
             "Vitalwerte (z. B. Blutdruck, Blutsauerstoff, Atemfrequenz, Körpertemperatur, Blutzucker), Schlaf und Achtsamkeit, "
             "Ernährung (z. B. Wasser, Koffein, Kalorien, Nährstoffe) sowie Mobilität (Gehgeschwindigkeit, Schrittlänge)")
HEALTH_EN = ("activity (e.g. steps, distance, flights climbed, active calories, exercise minutes, cycling, swimming), "
             "body (e.g. weight, BMI, body fat, waist circumference), heart (e.g. heart rate, resting heart rate, heart rate variability, VO₂ max), "
             "vitals (e.g. blood pressure, blood oxygen, respiratory rate, body temperature, blood glucose), sleep and mindfulness, "
             "nutrition (e.g. water, caffeine, calories, nutrients) and mobility (walking speed, step length)")

PRIV_DE = f"""<main class="wrap doc">
<h1>Datenschutzerklärung</h1>
<p class="stand">{STAND_DE}</p>

<div class="box">
<p><b>Kurz gesagt:</b> Trackmade hat kein Konto, keinen eigenen Server, keine Werbung und kein Tracking. Was du in der App einträgst, bleibt auf deinem iPhone – und, wenn du es einschaltest, in deiner eigenen iCloud. Wir sehen deine Daten nicht.</p>
</div>

<h2>1. Verantwortlicher</h2>
<p>{NAME}<br>{STREET}<br>{CITY}<br>{COUNTRY_DE}<br>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>

<h2>2. Daten in der App</h2>
<p>Module, Einträge, Fotos, Automationen, Vorlagen und Einstellungen speichert Trackmade ausschließlich lokal auf deinem Gerät. Damit die Widgets auf dem Home-Bildschirm dieselben Daten anzeigen, liegen sie in einem gemeinsamen Speicherbereich von App und Widget auf deinem iPhone. Trackmade baut keine Verbindung zu eigenen Servern auf und überträgt keine Inhalte an uns oder an Dritte.</p>

<h2>3. iCloud-Sicherung (freiwillig)</h2>
<p>Wenn du die iCloud-Sicherung einschaltest, legt Trackmade einmal am Tag eine Kopie deiner Daten in deinem eigenen iCloud Drive ab (Ordner „Trackmade“). Die Speicherung erfolgt bei Apple unter deinem Apple Account; wir haben darauf keinen Zugriff. Für die Verarbeitung durch Apple gilt die <a href="https://www.apple.com/legal/privacy/">Datenschutzrichtlinie von Apple</a>. Du kannst die Sicherung jederzeit in der App ausschalten und die Sicherungen in der Dateien-App löschen. Rechtsgrundlage: Art. 6 Abs. 1 lit. b DSGVO (von dir gewünschte Funktion).</p>

<h2>4. Apple Health</h2>
<p>Mit deiner Erlaubnis liest Trackmade Werte aus Apple Health, die du in einem Modul anzeigen lässt – zum Beispiel, wenn du beim Anlegen „Mit Apple Health verbinden“ wählst, einen Baustein auf einen Health-Wert stellst oder eine Vorlage wie „Schritte &amp; Bewegung“ oder „Körpergewicht“ nutzt. Möglich sind Werte aus den Bereichen {HEALTH_DE}. Gelesen wird nur, was ein Modul anzeigt. Das Körpergewicht wird außerdem genutzt, um ohne Apple Watch die Kalorien beim Gehen zu schätzen.</p>
<p>Trackmade schreibt nichts in Apple Health. Die Gesundheitsdaten werden nur auf deinem Gerät angezeigt, nicht weitergegeben und nicht für Werbung genutzt. Damit die Widgets auf dem Home-Bildschirm auch bei gesperrtem iPhone etwas anzeigen können, legt Trackmade die zuletzt gelesenen Werte zusätzlich in seinem eigenen Speicher auf deinem Gerät ab. Diese Kopie kommt nicht in die iCloud-Sicherung von Trackmade. Werte, die du selbst in Trackmade einträgst, sind normale Einträge wie in jedem anderen Modul (siehe Punkt 2). Du kannst den Zugriff jederzeit in den iPhone-Einstellungen unter „Health“ widerrufen. Rechtsgrundlage: deine Einwilligung (Art. 6 Abs. 1 lit. a und Art. 9 Abs. 2 lit. a DSGVO).</p>

<h2>5. Kamera und Fotos</h2>
<p>Für Foto-Felder kannst du mit deiner Erlaubnis Fotos aufnehmen oder aus deiner Mediathek wählen. Die Fotos werden nur in Trackmade auf deinem Gerät gespeichert (und, falls eingeschaltet, in deiner iCloud-Sicherung).</p>

<h2>6. Mitteilungen</h2>
<p>Tägliche Erinnerungen, die du für ein Modul einschaltest, Erinnerungen vor Abo-Abbuchungen oder für Aufgaben sowie Mitteilungen aus deinen Automationen (etwa zu einer Uhrzeit oder wenn ein Tagesziel erreicht ist) plant Trackmade direkt auf deinem iPhone. Dafür werden keine Daten an uns oder an Dritte gesendet. Du kannst Mitteilungen jederzeit in den iPhone-Einstellungen ausschalten.</p>

<h2>7. Käufe</h2>
<p>Trackmade Premium und die Testphase kaufst du über den App Store. Die Zahlung wickelt ausschließlich Apple ab; wir erhalten keine Zahlungs- oder Kontodaten. Die App fragt bei Apple nur ab, ob ein Kauf vorliegt. Es gilt die <a href="https://www.apple.com/legal/privacy/">Datenschutzrichtlinie von Apple</a>.</p>

<h2>8. Keine Analyse, keine Werbung</h2>
<p>Trackmade enthält keine Werbung, keine Analyse- oder Tracking-Werkzeuge und keine Software von Drittanbietern, die Daten über dich sammelt.</p>

<h2>9. Absturzberichte und TestFlight</h2>
<p>Wenn du in deinen iPhone-Einstellungen das Teilen von Analysedaten mit App-Entwicklern erlaubst, stellt Apple uns anonymisierte Absturzberichte zur Verfügung. Wenn du Trackmade über TestFlight testest, erhalten wir von Apple außerdem dein freiwilliges Feedback (mit Screenshots) sowie Absturzberichte und den Namen und die E-Mail-Adresse, mit der du eingeladen wurdest. Wir nutzen diese Angaben nur, um Fehler zu beheben und die App zu verbessern. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse an einer fehlerfreien App).</p>

<h2>10. Diese Website</h2>
<p>trackmade.de wird über GitHub Pages bereitgestellt (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA). Beim Aufruf verarbeitet GitHub technisch notwendige Daten wie deine IP-Adresse, Datum und Uhrzeit sowie den Browser, um die Seite auszuliefern und vor Missbrauch zu schützen. GitHub ist unter dem EU-US Data Privacy Framework zertifiziert. Die Website setzt keine Cookies, lädt keine Schriften oder Skripte von anderen Servern und verwendet keine Analyse-Werkzeuge. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO. Mehr dazu in der <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">Datenschutzerklärung von GitHub</a>.</p>

<h2>11. Kontakt per E-Mail</h2>
<p>Wenn du uns schreibst, verwenden wir deine E-Mail-Adresse und deine Nachricht nur, um dein Anliegen zu bearbeiten, und löschen sie, wenn sie dafür nicht mehr gebraucht werden. Rechtsgrundlage: Art. 6 Abs. 1 lit. b bzw. f DSGVO.</p>

<h2>12. Deine Daten löschen</h2>
<p>Alle Daten in der App löschst du, indem du Trackmade von deinem iPhone löschst. Sicherungen in iCloud löschst du in der Dateien-App unter iCloud Drive → Trackmade.</p>

<h2>13. Deine Rechte</h2>
<p>Du hast das Recht auf Auskunft, Berichtigung, Löschung und Einschränkung der Verarbeitung, auf Datenübertragbarkeit, auf Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen sowie das Recht, eine Einwilligung jederzeit für die Zukunft zu widerrufen. Da wir deine App-Daten nicht erhalten, betrifft das vor allem E-Mails und Angaben aus TestFlight. Du kannst dich außerdem bei einer Datenschutz-Aufsichtsbehörde beschweren, zum Beispiel beim Bayerischen Landesamt für Datenschutzaufsicht (BayLDA), Promenade 18, 91522 Ansbach.</p>

<h2>14. Änderungen</h2>
<p>Wenn sich die App oder die Rechtslage ändert, passen wir diese Datenschutzerklärung an. Es gilt die jeweils hier veröffentlichte Fassung.</p>
</main>"""

PRIV_EN = f"""<main class="wrap doc">
<h1>Privacy Policy</h1>
<p class="stand">{STAND_EN}</p>

<div class="box">
<p><b>In short:</b> Trackmade has no account, no server of its own, no ads and no tracking. What you enter in the app stays on your iPhone – and, if you turn it on, in your own iCloud. We never see your data.</p>
</div>

<h2>1. Controller</h2>
<p>{NAME}<br>{STREET}<br>{CITY}<br>{COUNTRY_EN}<br>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>

<h2>2. Data in the app</h2>
<p>Trackmade stores modules, entries, photos, automations, templates and settings only locally on your device. So that the Home Screen widgets can show the same data, it lives in a storage area shared by the app and its widget on your iPhone. Trackmade does not connect to any server of ours and does not send any content to us or to third parties.</p>

<h2>3. iCloud backup (optional)</h2>
<p>If you turn on iCloud backup, Trackmade saves a copy of your data to your own iCloud Drive once a day (folder “Trackmade”). It is stored by Apple under your Apple Account; we have no access to it. <a href="https://www.apple.com/legal/privacy/">Apple’s Privacy Policy</a> applies. You can turn the backup off in the app at any time and delete backups in the Files app. Legal basis: Art. 6(1)(b) GDPR (a feature you requested).</p>

<h2>4. Apple Health</h2>
<p>With your permission, Trackmade reads values from Apple Health that you choose to show in a module – for example when you pick “Connect with Apple Health” while creating a module, set a block to a Health value, or use a template like “Steps &amp; Activity” or “Body Weight”. Possible values come from {HEALTH_EN}. Only what a module shows is read. Your body weight is also used to estimate walking calories if you don’t have an Apple Watch.</p>
<p>Trackmade never writes to Apple Health. Health data is only displayed on your device; it is not shared or used for advertising. So that Home Screen widgets can show something while your iPhone is locked, Trackmade also keeps the most recently read values in its own storage on your device. This copy is not included in Trackmade’s iCloud backup. Values you enter yourself in Trackmade are regular entries like in any other module (see section 2). You can revoke access at any time in your iPhone settings under “Health”. Legal basis: your consent (Art. 6(1)(a) and Art. 9(2)(a) GDPR).</p>

<h2>5. Camera and photos</h2>
<p>For photo fields, you can take photos or pick them from your library with your permission. Photos are stored only within Trackmade on your device (and in your iCloud backup, if enabled).</p>

<h2>6. Notifications</h2>
<p>Daily reminders you turn on for a module, reminders before subscription charges or for tasks, and notifications from your automations (for example at a certain time or when a daily goal is reached) are scheduled directly on your iPhone. No data is sent to us or to third parties. You can turn notifications off at any time in your iPhone settings.</p>

<h2>7. Purchases</h2>
<p>You buy Trackmade Premium and the free trial through the App Store. Payment is handled entirely by Apple; we receive no payment or account details. The app only asks Apple whether a purchase exists. <a href="https://www.apple.com/legal/privacy/">Apple’s Privacy Policy</a> applies.</p>

<h2>8. No analytics, no ads</h2>
<p>Trackmade contains no ads, no analytics or tracking tools and no third-party software that collects data about you.</p>

<h2>9. Crash reports and TestFlight</h2>
<p>If you allow sharing analytics with app developers in your iPhone settings, Apple provides us with anonymized crash reports. If you test Trackmade via TestFlight, Apple also provides us with your voluntary feedback (including screenshots), crash reports, and the name and email address you were invited with. We use this information only to fix bugs and improve the app. Legal basis: Art. 6(1)(f) GDPR (legitimate interest in a bug-free app).</p>

<h2>10. This website</h2>
<p>trackmade.de is hosted on GitHub Pages (GitHub, Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA). When you visit, GitHub processes technically necessary data such as your IP address, date and time, and browser in order to deliver the site and protect it from abuse. GitHub is certified under the EU-US Data Privacy Framework. This website sets no cookies, loads no fonts or scripts from other servers and uses no analytics. Legal basis: Art. 6(1)(f) GDPR. See <a href="https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s Privacy Statement</a>.</p>

<h2>11. Contact by email</h2>
<p>If you email us, we use your email address and message only to handle your request and delete them once they are no longer needed. Legal basis: Art. 6(1)(b) or (f) GDPR.</p>

<h2>12. Deleting your data</h2>
<p>To delete all data in the app, delete Trackmade from your iPhone. To delete iCloud backups, use the Files app under iCloud Drive → Trackmade.</p>

<h2>13. Your rights</h2>
<p>You have the right of access, rectification, erasure, restriction of processing, data portability, to object to processing based on legitimate interests, and to withdraw consent at any time with effect for the future. Since we do not receive your app data, this mainly concerns emails and TestFlight information. You also have the right to lodge a complaint with a data protection supervisory authority, for example the Bavarian Data Protection Authority (BayLDA), Promenade 18, 91522 Ansbach, Germany.</p>

<h2>14. Changes</h2>
<p>If the app or the law changes, we will update this privacy policy. The version published here applies.</p>
</main>"""

# ---------- Impressum ----------
IMP_DE = f"""<main class="wrap doc">
<h1>Impressum</h1>
<h2>Angaben gemäß § 5 DDG</h2>
<p>{NAME}<br>{STREET}<br>{CITY}<br>{COUNTRY_DE}</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
</main>"""
IMP_EN = f"""<main class="wrap doc">
<h1>Legal Notice</h1>
<h2>Information according to § 5 DDG (German Digital Services Act)</h2>
<p>{NAME}<br>{STREET}<br>{CITY}<br>{COUNTRY_EN}</p>
<h2>Contact</h2>
<p>Email: <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>Consumer dispute resolution</h2>
<p>We are neither willing nor obliged to participate in dispute resolution proceedings before a consumer arbitration board.</p>
</main>"""


# ---------- Support ----------
def faq(groups):
    out = ""
    for title, items in groups:
        out += f"<h2>{title}</h2>" + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)
    return out


SUP_DE = f"""<main class="wrap doc faq">
<h1>Support</h1>
<p class="section-lead">Fragen, Fehler oder Wünsche? Schreib uns an <a href="mailto:{MAIL}"><b>{MAIL}</b></a> – wir antworten so schnell wie möglich.</p>
{faq([
 ("Loslegen", [
  ("Wie lege ich ein Modul an?", "Auf dem Startbildschirm oben auf „+“ → „Neues Modul“. Wähl aus, was du festhalten willst (zum Beispiel „Etwas zählen“), und beantworte die kurzen Fragen. Mit „Jetzt anlegen“ bist du jederzeit fertig – den Rest übernimmt der Bau-Begleiter."),
  ("Kann ich auch eine fertige Vorlage nehmen?", "Ja: Tab „Bibliothek“ → Vorlage antippen → „Hinzufügen“. Das Modul öffnet sich gleich. Über den Stift auf der Willkommenskarte oder „…“ → „Modul bearbeiten“ passt du es an."),
  ("Wie verbinde ich Apple Health?", "Beim Anlegen erscheint bei passenden Vorschlägen (zum Beispiel Puls, Schlaf, Schritte oder Laufen) „Mit Apple Health verbinden“. Deine bisherigen Werte sind dann sofort da. Bei bestehenden Modulen stellst du einen Baustein im Editor auf einen Health-Wert. Trackmade liest nur, es verändert nichts."),
  ("Wie bekomme ich eine tägliche Erinnerung?", "Beim Anlegen im Schritt „Noch etwas dazu?“ „Täglich erinnern“ einschalten – oder später im Modul über „…“ → „Automationen“. Die Erinnerung kommt nur, wenn du an dem Tag noch nichts eingetragen hast (bzw. dein Tagesziel noch offen ist)."),
 ]),
 ("Anpassen", [
  ("Was sind Automationen?", "Automationen erledigen Dinge nach dem Muster „Wenn … dann …“. Zum Beispiel: Ist dein Tagesziel erreicht, hakt Trackmade die Gewohnheit ab – oder es erinnert dich um 20 Uhr, falls du noch nichts eingetragen hast. Du findest sie im Modul unter „…“ → „Automationen“."),
  ("Wie ordne ich Kacheln oder Bausteine neu an?", "Startbildschirm: „…“ → „Startbildschirm bearbeiten“, dann eine Kachel kurz halten und ziehen. Im Modul-Editor genauso: Baustein kurz halten, dann ziehen. Wischen ohne Halten scrollt ganz normal."),
  ("Wie ändere ich die Größe?", "Im Bearbeiten-Modus hat jede Kachel und jeder Baustein unten rechts eine runde Ecke. Zieh daran – die Größe rastet am Raster ein. Bei Bausteinen geht es auch über Antippen → Größe."),
  ("Ich habe einen Baustein aus Versehen entfernt.", "Tippe direkt danach unten auf „Rückgängig“. Später geht es auch noch: Füg den Baustein neu hinzu – Trackmade bietet dir dann an, die früheren Einträge wieder anzuzeigen. Entfernen löscht keine Einträge."),
  ("Wie lege ich ein Widget auf den Home-Bildschirm?", "Home-Bildschirm lange drücken → „+“ → Trackmade → Größe wählen. Danach lange auf das Widget drücken → „Widget bearbeiten“ → Modul auswählen."),
 ]),
 ("Premium, Daten und Sprache", [
  ("Was ist kostenlos, was kostet Premium?", "Kostenlos sind 4 Module mit allen Bausteinen, Vorlagen, Automationen, Apple Health, Widgets und der iCloud-Sicherung. Premium kaufst du einmal, ohne Abo: unbegrenzt Module, bis zu 4 eigene Tabs, Themen und 12 App-Icons. Du kannst es 7 Tage kostenlos testen."),
  ("Wie bekomme ich Trackmade Premium?", "Startbildschirm: „…“ → „Einstellungen“ → ganz oben „Trackmade Premium“."),
  ("Ich habe Premium gekauft, es wird aber nicht angezeigt.", "„…“ → „Einstellungen“ → „Käufe wiederherstellen“. Achte darauf, mit derselben Apple-ID angemeldet zu sein, mit der du gekauft hast."),
  ("Wie sichere ich meine Daten?", "„…“ → „Einstellungen“ → „iCloud-Sicherung“ einschalten. Trackmade sichert dann einmal am Tag in deine iCloud. Auf einem neuen iPhone bietet Trackmade beim ersten Start an, die Sicherung zu laden."),
  ("Wie stelle ich die Sprache um?", "Trackmade folgt der Sprache deines iPhones (Deutsch oder Englisch). Nur für Trackmade änderst du sie in den iPhone-Einstellungen unter Apps → Trackmade → Sprache."),
  ("Wie lösche ich meine Daten?", "Lösch die App von deinem iPhone. iCloud-Sicherungen löschst du in der Dateien-App unter iCloud Drive → Trackmade."),
 ]),
])}
<p class="doc-links"><a href="datenschutz.html">Datenschutzerklärung</a> · <a href="impressum.html">Impressum</a></p>
</main>"""

SUP_EN = f"""<main class="wrap doc faq">
<h1>Support</h1>
<p class="section-lead">Questions, bugs or ideas? Email us at <a href="mailto:{MAIL}"><b>{MAIL}</b></a> – we’ll get back to you as soon as we can.</p>
{faq([
 ("Getting started", [
  ("How do I create a module?", "On the home screen, tap “+” at the top → “New Module”. Pick what you want to track (for example “Count something”) and answer the short questions. You can tap “Create now” at any point – the build guide takes care of the rest."),
  ("Can I use a ready-made template?", "Yes: “Library” tab → tap a template → “Add”. The module opens right away. Use the pencil on the welcome card or “…” → “Edit Module” to change it."),
  ("How do I connect Apple Health?", "When you create a module, matching suggestions (for example heart rate, sleep, steps or running) offer “Connect with Apple Health”. Your existing values show up right away. In existing modules, set a block to a Health value in the editor. Trackmade only reads – it never changes anything."),
  ("How do I get a daily reminder?", "While creating a module, turn on “Remind me daily” in the “Anything else?” step – or later in the module under “…” → “Automations”. The reminder only comes if you haven’t logged anything that day (or your daily goal is still open)."),
 ]),
 ("Customizing", [
  ("What are automations?", "Automations do things for you as “If … then …”. For example: when your daily goal is reached, Trackmade checks off your habit – or it reminds you at 8 pm if you haven’t logged anything yet. Find them in a module under “…” → “Automations”."),
  ("How do I rearrange tiles or blocks?", "Home screen: “…” → “Edit Home Screen”, then touch and hold a tile and drag it. In the module editor it works the same way: touch and hold a block, then drag. Swiping without holding scrolls as usual."),
  ("How do I change the size?", "In edit mode, every tile and block has a round handle in the bottom right corner. Drag it – the size snaps to the grid. For blocks you can also tap → Size."),
  ("I removed a block by accident.", "Tap “Undo” at the bottom right away. You can still fix it later: add the block again – Trackmade then offers to show the earlier entries again. Removing a block never deletes entries."),
  ("How do I add a widget to my Home Screen?", "Touch and hold your Home Screen → “+” → Trackmade → choose a size. Then touch and hold the widget → “Edit Widget” → choose a module."),
 ]),
 ("Premium, data and language", [
  ("What’s free, and what does Premium add?", "Free includes 4 modules with all blocks, templates, automations, Apple Health, widgets and iCloud backup. Premium is a one-time purchase, no subscription: unlimited modules, up to 4 custom tabs, themes and 12 app icons. You can try it free for 7 days."),
  ("How do I get Trackmade Premium?", "Home screen: “…” → “Settings” → “Trackmade Premium” at the top."),
  ("I bought Premium but it isn’t showing.", "“…” → “Settings” → “Restore Purchases”. Make sure you’re signed in with the same Apple Account you used to buy."),
  ("How do I back up my data?", "“…” → “Settings” → turn on “iCloud Backup”. Trackmade then backs up to your iCloud once a day. On a new iPhone, Trackmade offers to load the backup on first launch."),
  ("How do I change the language?", "Trackmade follows your iPhone’s language (German or English). To change it for Trackmade only, go to your iPhone settings → Apps → Trackmade → Language."),
  ("How do I delete my data?", "Delete the app from your iPhone. To delete iCloud backups, use the Files app under iCloud Drive → Trackmade."),
 ]),
])}
<p class="doc-links"><a href="privacy.html">Privacy Policy</a> · <a href="imprint.html">Legal Notice</a></p>
</main>"""


write("index.html", page("de", T["de"]["title"], T["de"]["desc"], home("de"), "", "home"))
write("en/index.html", page("en", T["en"]["title"], T["en"]["desc"], home("en"), "", "home"))
write("datenschutz.html", page("de", "Datenschutz – Trackmade", T["de"]["desc"], PRIV_DE, "privacy.html", "privacy"))
write("en/privacy.html", page("en", "Privacy Policy – Trackmade", T["en"]["desc"], PRIV_EN, "datenschutz.html", "privacy"))
write("impressum.html", page("de", "Impressum – Trackmade", T["de"]["desc"], IMP_DE, "imprint.html", "imprint"))
write("en/imprint.html", page("en", "Legal Notice – Trackmade", T["en"]["desc"], IMP_EN, "impressum.html", "imprint"))
write("support.html", page("de", "Support – Trackmade", T["de"]["desc"], SUP_DE, "support.html", "support"))
write("en/support.html", page("en", "Support – Trackmade", T["en"]["desc"], SUP_EN, "support.html", "support"))
with open(os.path.join(ROOT, "CNAME"), "w") as f:
    f.write("trackmade.de")   # wie bisher, ohne Zeilenende
