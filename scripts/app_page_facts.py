#!/usr/bin/env python3
"""Write the facts box, the FAQ and the app structured data on the English nurse and work pages.

The visible FAQ and the FAQPage JSON-LD are built from the same data below, so they always match.
Prices are the regular US App Store prices (checked in App Store Connect on 2026-12-08). Seasonal
sale prices are shown in the apps only and are not published here.

It also writes the same facts into the About page ("In brief" block) and into llms.txt and
llms-full.txt, so every place states the same name, description, prices and features.

Run again after changing anything below: only the marked blocks (<!-- app-facts -->, <!-- app-faq -->,
<!-- about-brief --> in HTML, <!-- facts:start/end --> in the llms files) and the MobileApplication /
About JSON-LD are replaced.
"""

from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://myshiftplanner.app"
CHECKED = "2026-12-08"

APPS = {
    "nurse/index.html": {
        "name": "My Nurse Shift Planner",
        "url": f"{BASE}/nurse/",
        "app_store": "https://apps.apple.com/app/my-nurse-shift-planner/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": f"{BASE}/assets/images/localized/en/nurse-calendar-800.webp",
        "monthly": "5.99",
        "yearly": "29.99",
        "languages": 14,
        "title": "My Nurse Shift Planner: Nurse Schedule App for iPhone &amp; iPad",
        "description": "Nurse schedule app for iPhone and iPad. Plan 12-hour, night and on-call shifts, track hours and overtime, and estimate your pay. 7-day free trial.",
        "lead": "My Nurse Shift Planner is a nurse schedule app for iPhone and iPad. Plan 12-hour, night and on-call shifts, apply your rotation, track hours and overtime, and see your estimated pay in one private calendar.",
        "schema_description": "A nurse schedule app for iPhone and iPad: a private shift calendar, work hours tracker and pay estimator for nurses and healthcare staff.",
        "features": [
            "Monthly nurse shift calendar",
            "Day, night, 12-hour, on-call, callback, overtime, PTO, sick and education shifts",
            "Rotation presets and quick multi-day adding",
            "Work hours, overtime and estimated gross pay with differentials and bonuses",
            "Up to 10 work profiles for hospitals, units, clinics or agencies",
            "Shift reminders and home screen widgets",
            "CSV and PDF exports",
            "No account needed; optional iCloud sync",
        ],
        "facts": [
            ("What it is", "A personal shift calendar, hours tracker and pay estimator for nurses and healthcare staff."),
            ("Works on", "iPhone and iPad with iOS or iPadOS 18 or later. There is no Android version."),
            ("Price", "Free download. Premium costs $5.99 a month or $29.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country and can be lower during seasonal sales."),
            ("Privacy", "No account needed. Your schedule is stored on your device, with optional iCloud sync through your Apple account."),
            ("Languages", "14 languages, including English, Spanish, French, German, Portuguese and Japanese."),
            ("Not for", "Hospital-wide staff scheduling or swapping shifts with coworkers. It plans your own shifts."),
        ],
        "faq": [
            ("What is the best shift planner app for nurses?",
             "It depends on what you need. If your hospital publishes the unit schedule in a team app such as NurseGrid, use that app to see coworkers and swap shifts. "
             "If you want a private calendar for your own shifts, hours and estimated pay on iPhone or iPad, My Nurse Shift Planner is built for that: 12-hour and night shifts, rotation presets, overtime, several workplaces, reminders and PDF or CSV exports, with no account to create."),
            ("How much does My Nurse Shift Planner cost?",
             "The app is free to download. Premium costs $5.99 a month or $29.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country."),
            ("Does it work for 12-hour shifts and night shifts?",
             "Yes. You can add day, night, 12-hour, on-call, callback, overtime, PTO, sick and education shifts, set your own start and end times, and apply a rotation preset to fill future weeks."),
            ("Can I track my hours and estimate my pay?",
             "Yes. The app adds up your monthly hours and overtime and estimates your gross pay from your hourly rate, night and weekend differentials, holiday pay, overtime and bonuses. It is an estimate for planning, not a payroll record."),
            ("Can I use it for more than one hospital or job?",
             "Yes. You can create up to 10 work profiles, for example one per hospital, unit, clinic or agency, and see all your shifts in one calendar."),
            ("Do I need an account, and where is my schedule stored?",
             "You don't need an account. Your schedule is stored on your iPhone or iPad. You can turn on iCloud sync to keep it on your other Apple devices through your own Apple account."),
        ],
    },
    "work/index.html": {
        "name": "My Work Shift Planner",
        "url": f"{BASE}/work/",
        "app_store": "https://apps.apple.com/app/my-work-shift-planner/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "4.99",
        "yearly": "24.99",
        "languages": 18,
        "title": "My Work Shift Planner: Shift Work Calendar App for iPhone",
        "description": "Shift work calendar app for iPhone and iPad. Plan rotating shifts, track hours and overtime, and estimate pay across several jobs. 7-day free trial.",
        "lead": "My Work Shift Planner is a shift work calendar app for iPhone and iPad. Plan rotating and changing shifts, track hours and overtime, and estimate your pay across one or several jobs in one private calendar.",
        "schema_description": "A shift work calendar app for iPhone and iPad: a private shift planner, work hours tracker and pay estimator for changing schedules and multiple jobs.",
        "features": [
            "Monthly shift calendar",
            "Day, evening, night, overtime, standby, on-call, split, double, training and leave shifts",
            "Rotation presets and quick multi-day adding",
            "Work hours, overtime and estimated pay with differentials and bonuses",
            "Up to 10 work profiles for jobs, sites or contracts",
            "Shift reminders and home screen widgets",
            "CSV and PDF exports",
            "No account needed; optional iCloud sync",
        ],
        "facts": [
            ("What it is", "A personal shift calendar, hours tracker and pay estimator for people whose work schedule changes."),
            ("Who it's for", "Shift workers in retail, hospitality, manufacturing, logistics, security, transport, public services and other jobs."),
            ("Works on", "iPhone and iPad with iOS or iPadOS 18 or later. There is no Android version."),
            ("Price", "Free download. Premium costs $4.99 a month or $24.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country and can be lower during seasonal sales."),
            ("Privacy", "No account needed. Your schedule is stored on your device, with optional iCloud sync through your Apple account."),
            ("Languages", "18 languages, including English, Spanish, French, German, Portuguese and Japanese."),
        ],
        "faq": [
            ("What is the best app to plan shift work?",
             "It depends on who makes the schedule. If your employer runs scheduling in a team app, use that app for swaps and approvals. "
             "If you want your own private calendar for changing shifts, hours and estimated pay on iPhone or iPad, My Work Shift Planner is built for that: rotation presets, many shift types, several jobs, reminders and PDF or CSV exports, with no account to create."),
            ("How much does My Work Shift Planner cost?",
             "The app is free to download. Premium costs $4.99 a month or $24.99 a year in the US, and both plans start with a 7-day free trial. Prices vary by country."),
            ("Can it handle rotating shifts like 2-2-3 or 4-on/4-off?",
             "Yes. Rotation presets fill future weeks from a start date, and you can still edit single days. To preview a pattern first, try the free rotating shift schedule generator on this site."),
            ("Can I track hours and pay for more than one job?",
             "Yes. You can create up to 10 work profiles, one per job, site or contract, and see all your shifts in one calendar. Set your hourly rate, differentials, overtime rules, unpaid breaks and bonuses, and the app estimates your hours and pay for the month. It is an estimate for planning, not a payroll record."),
            ("Do I need an account, and where is my schedule stored?",
             "You don't need an account. Your schedule is stored on your iPhone or iPad. You can turn on iCloud sync to keep it on your other Apple devices through your own Apple account."),
        ],
    },
}


# Localized app pages: facts box, FAQ and structured data in the page's language, with local
# prices (App Store Connect, checked on CHECKED). Title and description live in seo_meta.json and the
# rewritten hero text in copy_rewrites.json, so they are not touched here.
LABELS_IT = {"at_a_glance": "In breve", "key_facts": "Le informazioni principali su {name}, verificate il {date}.", "faq_title": "Domande frequenti", "trial_note": "Abbonamento con rinnovo automatico e 7 giorni di prova gratuita.", "free_download": "Download gratuito", "monthly": "Premium mensile", "yearly": "Premium annuale"}

LOCALIZED_APPS = {
    "de/work/index.html": {
        "name": "Mein Schichtplan",
        "url": f"{BASE}/de/work/",
        "app_store": "https://apps.apple.com/de/app/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "5.99",
        "yearly": "29.99",
        "currency": "EUR",
        "region": "DE",
        "in_language": "de",
        "checked_human": "8. Dezember 2026",
        "labels": {"at_a_glance": "Auf einen Blick", "key_facts": "Die wichtigsten Fakten zu {name}, geprüft am {date}.", "faq_title": "Häufige Fragen", "trial_note": "Automatisch verlängertes Abo mit 7 Tagen kostenlosem Test.", "free_download": "Kostenloser Download", "monthly": "Premium monatlich", "yearly": "Premium jährlich"},
        "schema_description": "Eine Schichtplan-App für iPhone und iPad: privater Schichtkalender, Arbeitszeiterfassung und Lohnrechner für wechselnde Schichten und mehrere Jobs.",
        "features": ["Monatlicher Schichtkalender", "Früh-, Spät- und Nachtschicht, Überstunden, Bereitschaft, Rufbereitschaft, geteilte Dienste, Doppelschichten, Schulungen und Urlaub", "Rotationsvorlagen und schnelles Eintragen über mehrere Tage", "Arbeitszeit, Überstunden und geschätzter Lohn mit Zuschlägen und Prämien", "Bis zu 10 Arbeitsprofile für Jobs, Einsatzorte oder Verträge", "Erinnerungen vor Schichten und Widgets für den Home-Bildschirm", "CSV- und PDF-Export", "Kein Konto nötig; optionale iCloud-Synchronisierung"],
        "facts": [("Was es ist", "Ein persönlicher Schichtkalender mit Arbeitszeiterfassung und Lohnrechner für alle, deren Arbeitszeiten sich ändern."), ("Für wen", "Schichtarbeit in Handel, Gastronomie, Produktion, Logistik, Sicherheit, Verkehr, öffentlichem Dienst und anderen Berufen."), ("Geräte", "iPhone und iPad mit iOS bzw. iPadOS 18 oder neuer. Eine Android-Version gibt es nicht."), ("Preis", "Kostenloser Download. Premium kostet in Deutschland 5,99 € im Monat oder 29,99 € im Jahr, beide mit 7 Tagen kostenlosem Test. Die Preise unterscheiden sich je nach Land und können bei Aktionen niedriger sein."), ("Datenschutz", "Kein Konto nötig. Ihr Schichtplan bleibt auf Ihrem Gerät, auf Wunsch mit iCloud-Synchronisierung über Ihre Apple-ID."), ("Sprachen", "18 Sprachen, darunter Deutsch, Englisch, Französisch, Spanisch, Portugiesisch und Japanisch.")],
        "faq": [("Welche App eignet sich am besten für Schichtarbeit?", "Das hängt davon ab, wer den Schichtplan macht. Wenn Ihr Arbeitgeber den Plan in einer Team-App verteilt, nutzen Sie diese für Tausch und Freigaben. Wenn Sie einen privaten Kalender für wechselnde Schichten, Arbeitszeit und Lohn auf iPhone oder iPad möchten, ist Mein Schichtplan dafür gemacht: Rotationsvorlagen, viele Schichtarten, mehrere Jobs, Erinnerungen sowie PDF- und CSV-Export, ganz ohne Konto."), ("Was kostet Mein Schichtplan?", "Der Download ist kostenlos. Premium kostet in Deutschland 5,99 € im Monat oder 29,99 € im Jahr, beide mit 7 Tagen kostenlosem Test. In anderen Ländern gelten andere Preise."), ("Kann ich wechselnde Schichtmodelle wie 2-2-3 eintragen?", "Ja. Rotationsvorlagen füllen die kommenden Wochen ab einem Startdatum, einzelne Tage können Sie trotzdem ändern."), ("Kann ich Arbeitszeit und Lohn für mehrere Jobs erfassen?", "Ja. Sie legen bis zu 10 Arbeitsprofile an, zum Beispiel pro Job, Einsatzort oder Vertrag, und sehen alle Schichten in einem Kalender. Aus Stundenlohn, Zuschlägen, Überstundenregeln, unbezahlten Pausen und Prämien schätzt die App Ihre Stunden und Ihren Lohn pro Monat. Es ist eine Schätzung zur Planung, keine Lohnabrechnung."), ("Brauche ich ein Konto, und wo werden meine Daten gespeichert?", "Nein, ein Konto ist nicht nötig. Ihr Schichtplan wird auf Ihrem iPhone oder iPad gespeichert. Auf Wunsch synchronisieren Sie ihn über iCloud mit Ihren anderen Apple-Geräten.")],
    },
    "fr/work/index.html": {
        "name": "Mon Planning de Travail",
        "url": f"{BASE}/fr/work/",
        "app_store": "https://apps.apple.com/fr/app/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "5.99",
        "yearly": "29.99",
        "currency": "EUR",
        "region": "FR",
        "in_language": "fr",
        "checked_human": "8 décembre 2026",
        "labels": {"at_a_glance": "En bref", "key_facts": "L'essentiel sur {name}, vérifié le {date}.", "faq_title": "Questions fréquentes", "trial_note": "Abonnement à renouvellement automatique avec 7 jours d'essai gratuit.", "free_download": "Téléchargement gratuit", "monthly": "Premium mensuel", "yearly": "Premium annuel"},
        "schema_description": "Une application de planning pour iPhone et iPad : planning de travail privé, suivi des heures et estimation de la paie pour les horaires qui changent et plusieurs emplois.",
        "features": ["Planning de travail mensuel", "Matin, soir, nuit, heures supplémentaires, veille, astreinte, postes coupés, doubles postes, formations et congés", "Roulements prédéfinis et ajout rapide sur plusieurs jours", "Heures, heures supplémentaires et paie estimée avec majorations et primes", "Jusqu'à 10 profils de travail pour emplois, sites ou contrats", "Rappels avant les postes et widgets pour l'écran d'accueil", "Export CSV et PDF", "Aucun compte nécessaire ; synchronisation iCloud facultative"],
        "facts": [("Ce que c'est", "Un planning personnel avec suivi des heures et estimation de la paie, pour celles et ceux dont les horaires changent."), ("Pour qui", "Le travail posté dans le commerce, la restauration, l'industrie, la logistique, la sécurité, les transports, le service public et d'autres métiers."), ("Appareils", "iPhone et iPad sous iOS ou iPadOS 18 ou plus récent. Il n'existe pas de version Android."), ("Prix", "Téléchargement gratuit. Premium coûte 5,99 € par mois ou 29,99 € par an en France, avec 7 jours d'essai gratuit pour les deux formules. Les prix varient selon le pays et peuvent baisser pendant les promotions."), ("Confidentialité", "Aucun compte nécessaire. Votre planning reste sur votre appareil, avec une synchronisation iCloud facultative via votre identifiant Apple."), ("Langues", "18 langues, dont le français, l'anglais, l'allemand, l'espagnol, le portugais et le japonais.")],
        "faq": [("Quelle est la meilleure application pour le travail posté ?", "Tout dépend de qui fait le planning. Si votre employeur diffuse le planning dans une application d'équipe, utilisez-la pour les échanges et les validations. Si vous voulez un calendrier privé pour vos horaires qui changent, vos heures et votre paie sur iPhone ou iPad, Mon Planning de Travail est fait pour cela : roulements, nombreux types de postes, plusieurs emplois, rappels et export PDF ou CSV, sans créer de compte."), ("Combien coûte Mon Planning de Travail ?", "Le téléchargement est gratuit. Premium coûte 5,99 € par mois ou 29,99 € par an en France, avec 7 jours d'essai gratuit pour les deux formules. Les prix varient selon le pays."), ("Puis-je saisir des roulements comme le 2-2-3 ?", "Oui. Les roulements prédéfinis remplissent les semaines suivantes à partir d'une date de début, et vous pouvez toujours modifier un jour à la main."), ("Puis-je suivre mes heures et ma paie pour plusieurs emplois ?", "Oui. Vous créez jusqu'à 10 profils de travail, par exemple un par emploi, site ou contrat, et voyez tous vos postes dans un seul calendrier. À partir du taux horaire, des majorations, des règles d'heures supplémentaires, des pauses non payées et des primes, l'application estime vos heures et votre paie du mois. C'est une estimation pour vous organiser, pas une fiche de paie."), ("Faut-il créer un compte, et où sont stockées mes données ?", "Non, aucun compte n'est nécessaire. Votre planning est enregistré sur votre iPhone ou iPad. Vous pouvez activer la synchronisation iCloud pour le retrouver sur vos autres appareils Apple.")],
    },
    "es/work/index.html": {
        "name": "Mis Turnos de Trabajo",
        "url": f"{BASE}/es/work/",
        "app_store": "https://apps.apple.com/es/app/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "5.99",
        "yearly": "29.99",
        "currency": "EUR",
        "region": "ES",
        "in_language": "es",
        "checked_human": "8 de diciembre de 2026",
        "labels": {"at_a_glance": "En resumen", "key_facts": "Lo esencial sobre {name}, comprobado el {date}.", "faq_title": "Preguntas frecuentes", "trial_note": "Suscripción con renovación automática y 7 días de prueba gratis.", "free_download": "Descarga gratuita", "monthly": "Premium mensual", "yearly": "Premium anual"},
        "schema_description": "Una app de turnos para iPhone y iPad: calendario de turnos privado, control de horas y estimación del sueldo para horarios que cambian y varios trabajos.",
        "features": ["Calendario mensual de turnos", "Mañana, tarde, noche, horas extra, disponibilidad, guardias, turnos partidos, dobles, formación y permisos", "Rotaciones predefinidas y alta rápida en varios días", "Horas, horas extra y sueldo estimado con pluses y bonificaciones", "Hasta 10 perfiles de trabajo para empleos, centros o contratos", "Recordatorios antes de cada turno y widgets en la pantalla de inicio", "Exportación CSV y PDF", "Sin cuenta; sincronización con iCloud opcional"],
        "facts": [("Qué es", "Un calendario de turnos personal con control de horas y estimación del sueldo para quien tiene horarios que cambian."), ("Para quién", "Trabajo a turnos en comercio, hostelería, industria, logística, seguridad, transporte, servicios públicos y otros sectores."), ("Dispositivos", "iPhone y iPad con iOS o iPadOS 18 o posterior. No hay versión para Android."), ("Precio", "Descarga gratuita. En España, Premium cuesta 5,99 € al mes o 29,99 € al año; en México, 99 MXN al mes o 499 MXN al año. Ambos planes incluyen 7 días de prueba gratis. El precio varía según el país y puede bajar en promociones."), ("Privacidad", "No necesitas cuenta. Tu calendario se guarda en tu dispositivo, con sincronización opcional con iCloud a través de tu cuenta de Apple."), ("Idiomas", "18 idiomas, entre ellos español, inglés, francés, alemán, portugués y japonés.")],
        "faq": [("¿Cuál es la mejor app para el trabajo a turnos?", "Depende de quién haga el cuadrante. Si tu empresa publica los turnos en una app de equipo, úsala para los cambios y las aprobaciones. Si quieres un calendario privado para tus turnos, tus horas y tu sueldo en iPhone o iPad, Mis Turnos de Trabajo está hecha para eso: rotaciones, muchos tipos de turno, varios trabajos, recordatorios y exportación PDF o CSV, sin crear una cuenta."), ("¿Cuánto cuesta Mis Turnos de Trabajo?", "La descarga es gratuita. En España, Premium cuesta 5,99 € al mes o 29,99 € al año; en México, 99 MXN al mes o 499 MXN al año, siempre con 7 días de prueba gratis. En otros países el precio es distinto."), ("¿Puedo apuntar rotaciones como la 2-2-3?", "Sí. Las rotaciones predefinidas rellenan las próximas semanas desde una fecha de inicio, y puedes seguir cambiando días sueltos."), ("¿Puedo controlar horas y sueldo de varios trabajos?", "Sí. Creas hasta 10 perfiles de trabajo, por ejemplo uno por empleo, centro o contrato, y ves todos tus turnos en un solo calendario. A partir de tu tarifa por hora, pluses, reglas de horas extra, descansos no pagados y bonificaciones, la app estima tus horas y tu sueldo del mes. Es una estimación para organizarte, no una nómina."), ("¿Necesito una cuenta y dónde se guardan mis datos?", "No necesitas cuenta. Tu calendario se guarda en tu iPhone o iPad. Puedes activar la sincronización con iCloud para tenerlo también en tus otros dispositivos Apple.")],
    },
    "pt-br/work/index.html": {
        "name": "Meus Turnos de Trabalho",
        "url": f"{BASE}/pt-br/work/",
        "app_store": "https://apps.apple.com/br/app/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "29.90",
        "yearly": "149.90",
        "currency": "BRL",
        "region": "BR",
        "in_language": "pt-BR",
        "checked_human": "8 de dezembro de 2026",
        "labels": {"at_a_glance": "Em resumo", "key_facts": "O essencial sobre o {name}, verificado em {date}.", "faq_title": "Perguntas frequentes", "trial_note": "Assinatura com renovação automática e 7 dias de teste grátis.", "free_download": "Download gratuito", "monthly": "Premium mensal", "yearly": "Premium anual"},
        "schema_description": "Um app de escala de trabalho para iPhone e iPad: escala de turnos privada, controle de horas e estimativa de salário para horários que mudam e mais de um emprego.",
        "features": ["Escala mensal de turnos", "Manhã, tarde, noite, horas extras, sobreaviso, plantão, turno dividido, dobra, treinamento e licença", "Escalas predefinidas e lançamento rápido em vários dias", "Horas, horas extras e salário estimado com adicionais e bônus", "Até 10 perfis de trabalho para empregos, locais ou contratos", "Lembretes antes dos turnos e widgets na tela de início", "Exportação CSV e PDF", "Sem conta; sincronização com o iCloud opcional"],
        "facts": [("O que é", "Uma escala de turnos pessoal com controle de horas e estimativa de salário para quem tem horários que mudam."), ("Para quem", "Quem trabalha em turnos no comércio, em bares e restaurantes, na indústria, logística, segurança, transporte, serviço público e outras áreas."), ("Aparelhos", "iPhone e iPad com iOS ou iPadOS 18 ou posterior. Não há versão para Android."), ("Preço", "Download gratuito. No Brasil, o Premium custa R$ 29,90 por mês ou R$ 149,90 por ano, com 7 dias de teste grátis nos dois planos. O preço muda conforme o país e pode cair em promoções."), ("Privacidade", "Não precisa de conta. Sua escala fica no seu aparelho, com sincronização opcional pelo iCloud usando seu ID Apple."), ("Idiomas", "18 idiomas, entre eles português, inglês, espanhol, francês, alemão e japonês.")],
        "faq": [("Qual é o melhor app para quem trabalha em turnos?", "Depende de quem monta a escala. Se a empresa publica a escala em um app da equipe, use esse app para trocas e aprovações. Se você quer um calendário privado para seus turnos, suas horas e seu salário no iPhone ou iPad, o Meus Turnos de Trabalho foi feito para isso: escalas, vários tipos de turno, mais de um emprego, lembretes e exportação em PDF ou CSV, sem criar conta."), ("Quanto custa o Meus Turnos de Trabalho?", "O download é gratuito. No Brasil, o Premium custa R$ 29,90 por mês ou R$ 149,90 por ano, com 7 dias de teste grátis nos dois planos. Em outros países o preço é diferente."), ("Dá para lançar escalas como 2-2-3 ou 4x4?", "Sim. As escalas predefinidas, como 5x2, 4x4, 2-2-3 e DuPont, ou um padrão semanal próprio, preenchem as próximas semanas a partir de uma data de início, e você ainda pode mudar dias avulsos."), ("Consigo controlar horas e salário de mais de um emprego?", "Sim. Você cria até 10 perfis de trabalho, por exemplo um por emprego, local ou contrato, e vê todos os turnos em um só calendário. Com o valor da hora, adicionais, regras de horas extras, intervalos não pagos e bônus, o app estima suas horas e seu salário do mês. É uma estimativa para você se organizar, não um holerite."), ("Preciso criar conta? Onde ficam meus dados?", "Não precisa de conta. Sua escala fica salva no seu iPhone ou iPad. Você pode ativar a sincronização com o iCloud para tê-la também nos seus outros aparelhos Apple.")],
    },
    "ja/work/index.html": {
        "name": "シフト管理・勤務表カレンダー",
        "url": f"{BASE}/ja/work/",
        "app_store": "https://apps.apple.com/jp/app/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "800",
        "yearly": "4000",
        "currency": "JPY",
        "region": "JP",
        "in_language": "ja",
        "checked_human": "2026年12月8日",
        "labels": {"at_a_glance": "ひと目でわかる", "key_facts": "{name}の基本情報（{date}確認）。", "faq_title": "よくある質問", "trial_note": "7日間の無料トライアル付き自動更新サブスクリプション。", "free_download": "無料ダウンロード", "monthly": "プレミアム（月額）", "yearly": "プレミアム（年額）"},
        "schema_description": "iPhone と iPad で使えるシフト勤務のための管理アプリ。勤務表、勤務時間の記録、掛け持ちを含めた給料の見込み計算をプライベートに管理できます。",
        "features": ["月間の勤務表", "早番・遅番・夜勤・残業・待機・オンコール・分割勤務・連続勤務・研修・休暇", "ローテーションのプリセットと複数日へのまとめて入力", "勤務時間、残業、手当とボーナスを含む給料の見込み", "勤務先・契約ごとに最大10件のプロフィール", "シフト前のリマインダーとホーム画面ウィジェット", "CSV・PDF の書き出し", "アカウント不要、iCloud 同期は任意"],
        "facts": [("どんなアプリ？", "シフトが変わる人のための、勤務表・勤務時間の記録・給料計算がひとつになった個人用アプリです。"), ("こんな人に", "小売、飲食、製造、物流、警備、運輸、公務など、シフト勤務で働く人。"), ("対応機種", "iOS／iPadOS 18 以降の iPhone と iPad。Android 版はありません。"), ("料金", "ダウンロードは無料。日本ではプレミアムが月額 800円、年額 4,000円で、どちらも7日間の無料トライアル付きです。料金は国によって異なり、セール中は安くなることがあります。"), ("プライバシー", "アカウント登録は不要です。勤務表は端末に保存され、Apple アカウントでの iCloud 同期は任意です。"), ("言語", "日本語、英語、スペイン語、フランス語、ドイツ語、ポルトガル語を含む18言語。")],
        "faq": [("シフト勤務におすすめの管理アプリは？", "勤務表を誰が作るかで変わります。勤務先がチーム用のアプリでシフトを配っている場合は、交換や承認にはそのアプリを使いましょう。自分のシフト、勤務時間、給料を iPhone や iPad でプライベートに管理したいなら、シフト管理・勤務表カレンダーがぴったりです。ローテーション、多くのシフト種別、掛け持ち、リマインダー、PDF・CSV の書き出しに対応し、アカウント登録も不要です。"), ("料金はいくらですか？", "ダウンロードは無料です。日本ではプレミアムが月額 800円、年額 4,000円で、どちらも7日間の無料トライアル付きです。ほかの国では料金が異なります。"), ("2-2-3 や4勤4休のようなローテーションを入れられますか？", "はい。ローテーションのプリセットで開始日から先の週まで埋められ、1日ずつの変更もできます。"), ("掛け持ちの勤務時間と給料も管理できますか？", "はい。勤務先や契約ごとにプロフィールを最大10件まで作成でき、すべてのシフトをひとつのカレンダーで確認できます。時給、手当、残業のルール、無給の休憩、ボーナスから、1か月の勤務時間と給料の見込みを計算します。あくまで目安で、給与明細ではありません。"), ("アカウントは必要ですか？データはどこに保存されますか？", "アカウントは不要です。勤務表は iPhone や iPad に保存されます。iCloud 同期をオンにすれば、ほかの Apple 製品でも同じ勤務表を使えます。")],
    },
    "ja/nurse/index.html": {
        "name": "看護師シフト管理",
        "url": f"{BASE}/ja/nurse/",
        "app_store": "https://apps.apple.com/jp/app/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": None,
        "monthly": "800",
        "yearly": "3900",
        "currency": "JPY",
        "region": "JP",
        "in_language": "ja",
        "checked_human": "2026年12月8日",
        "labels": {
            "at_a_glance": "ひと目でわかる",
            "key_facts": "{name}の基本情報（{date}確認）。",
            "faq_title": "よくある質問",
            "trial_note": "7日間の無料トライアル付き自動更新サブスクリプション。",
            "free_download": "無料ダウンロード",
            "monthly": "プレミアム（月額）",
            "yearly": "プレミアム（年額）",
        },
        "schema_description": "iPhone と iPad で使える看護師向けシフト管理アプリ。勤務表、勤務時間の記録、給料の見込み計算をプライベートに管理できます。",
        "features": [
            "看護師向けの月間勤務表",
            "日勤・夜勤・12時間勤務・オンコール・呼び出し出勤・残業・有休・病欠・研修",
            "ローテーションのプリセットと複数日へのまとめて入力",
            "勤務時間、残業、手当とボーナスを含む給料の見込み",
            "病院・病棟・クリニック・派遣先など最大10件の勤務先プロフィール",
            "シフト前のリマインダーとホーム画面ウィジェット",
            "CSV・PDF の書き出し",
            "アカウント不要、iCloud 同期は任意",
        ],
        "facts": [
            ("どんなアプリ？", "看護師と医療スタッフのための、勤務表・勤務時間の記録・給料計算がひとつになった個人用アプリです。"),
            ("対応機種", "iOS／iPadOS 18 以降の iPhone と iPad。Android 版はありません。"),
            ("料金", "ダウンロードは無料。日本ではプレミアムが月額 800円、年額 3,900円で、どちらも7日間の無料トライアル付きです。料金は国によって異なり、セール中は安くなることがあります。"),
            ("プライバシー", "アカウント登録は不要です。勤務表は端末に保存され、Apple アカウントでの iCloud 同期は任意です。"),
            ("言語", "日本語、英語、スペイン語、フランス語、ドイツ語、ポルトガル語を含む14言語。"),
            ("できないこと", "病院全体の勤務表作成や、同僚とのシフト交換はできません。あなた自身のシフトを管理するアプリです。"),
        ],
        "faq": [
            ("看護師におすすめのシフト管理アプリは？",
             "目的によって変わります。病院が独自のアプリで勤務表を配っている場合は、シフト交換やチームの確認にはそのアプリを使いましょう。"
             "自分のシフト、勤務時間、給料の見込みを iPhone や iPad でプライベートに管理したいなら、看護師シフト管理がぴったりです。12時間勤務や夜勤、ローテーション、残業、複数の勤務先、リマインダー、PDF・CSV の書き出しに対応し、アカウント登録も不要です。"),
            ("看護師シフト管理の料金は？",
             "ダウンロードは無料です。日本ではプレミアムが月額 800円、年額 3,900円で、どちらも7日間の無料トライアル付きです。ほかの国では料金が異なります。"),
            ("12時間勤務や夜勤にも使えますか？",
             "はい。日勤、夜勤、12時間勤務、オンコール、呼び出し出勤、残業、有休、病欠、研修を、自分の勤務時間で登録でき、ローテーションで先の週まで埋められます。"),
            ("勤務時間の記録や給料の計算はできますか？",
             "はい。1か月の勤務時間と残業を合計し、時給、夜勤・休日・祝日の手当、残業代、ボーナスから給料（総支給額）の見込みを計算します。あくまで予定を立てるための目安で、給与明細ではありません。"),
            ("複数の病院や勤務先で使えますか？",
             "はい。病院、病棟、クリニック、派遣先などの勤務先プロフィールを最大10件まで作成でき、すべてのシフトをひとつのカレンダーで確認できます。"),
            ("アカウントは必要ですか？データはどこに保存されますか？",
             "アカウントは不要です。勤務表は iPhone や iPad に保存されます。iCloud 同期をオンにすれば、ほかの Apple 製品でも同じ勤務表を使えます。"),
        ],
    },
    "pt-br/nurse/index.html": {
        "name": "Meus Plantões de Enfermagem",
        "url": f"{BASE}/pt-br/nurse/",
        "app_store": "https://apps.apple.com/br/app/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": None,
        "monthly": "21.90",
        "yearly": "105.90",
        "currency": "BRL",
        "region": "BR",
        "in_language": "pt-BR",
        "checked_human": "8 de dezembro de 2026",
        "labels": {
            "at_a_glance": "Em resumo",
            "key_facts": "O essencial sobre o {name}, verificado em {date}.",
            "faq_title": "Perguntas frequentes",
            "trial_note": "Assinatura com renovação automática e 7 dias de teste grátis.",
            "free_download": "Download gratuito",
            "monthly": "Premium mensal",
            "yearly": "Premium anual",
        },
        "schema_description": "Um app de escala de plantões para a enfermagem no iPhone e iPad: escala privada, controle de horas e estimativa de salário para profissionais de enfermagem e da saúde.",
        "features": [
            "Escala mensal de plantões de enfermagem",
            "Plantões diurnos, noturnos, de 12 horas, sobreaviso, acionamentos, horas extras, férias, atestados e capacitações",
            "Escalas predefinidas e lançamento rápido em vários dias",
            "Horas, horas extras e salário bruto estimado com adicionais e bônus",
            "Até 10 perfis de trabalho para hospitais, unidades, clínicas ou agências",
            "Lembretes antes dos plantões e widgets na tela de início",
            "Exportação CSV e PDF",
            "Sem conta; sincronização com o iCloud opcional",
        ],
        "facts": [
            ("O que é", "Uma escala de plantões pessoal com controle de horas e estimativa de salário para profissionais de enfermagem e da saúde."),
            ("Aparelhos", "iPhone e iPad com iOS ou iPadOS 18 ou posterior. Não há versão para Android."),
            ("Preço", "Download gratuito. No Brasil, o Premium custa R$ 21,90 por mês ou R$ 105,90 por ano, com 7 dias de teste grátis nos dois planos. O preço muda conforme o país e pode cair em promoções."),
            ("Privacidade", "Não precisa de conta. Sua escala fica no seu aparelho, com sincronização opcional pelo iCloud usando seu ID Apple."),
            ("Idiomas", "14 idiomas, entre eles português, inglês, espanhol, francês, alemão e japonês."),
            ("Não é para", "Montar a escala de um hospital inteiro nem trocar plantões com colegas. O app organiza os seus próprios plantões."),
        ],
        "faq": [
            ("Qual é o melhor app de escala de plantões para a enfermagem?",
             "Depende do que você precisa. Se o seu hospital publica a escala em um app próprio, use esse app para trocas de plantão e para ver a equipe. "
             "Se você quer um calendário privado para os seus plantões, suas horas e seu salário estimado no iPhone ou iPad, o Meus Plantões de Enfermagem foi feito para isso: plantões de 12 horas e noturnos, escalas, horas extras, mais de um vínculo, lembretes e exportação em PDF ou CSV, sem criar conta."),
            ("Quanto custa o Meus Plantões de Enfermagem?",
             "O download é gratuito. No Brasil, o Premium custa R$ 21,90 por mês ou R$ 105,90 por ano, com 7 dias de teste grátis nos dois planos. Em outros países o preço é diferente."),
            ("Serve para plantões de 12 horas e noturnos?",
             "Sim. Você lança plantões diurnos, noturnos, de 12 horas, sobreaviso, acionamentos, horas extras, férias, atestados e capacitações com seus próprios horários, e preenche as próximas semanas com uma escala."),
            ("Consigo controlar minhas horas e calcular meu salário?",
             "Sim. O app soma suas horas e horas extras do mês e estima seu salário bruto a partir do valor da hora, dos adicionais noturno, de fim de semana e de feriado, das horas extras e dos bônus. É uma estimativa para você se organizar, não um holerite."),
            ("Dá para usar com mais de um hospital ou vínculo?",
             "Sim. Você pode criar até 10 perfis de trabalho, por exemplo para um hospital, uma unidade, uma clínica ou uma agência, e ver todos os plantões em um só calendário."),
            ("Preciso criar conta? Onde ficam meus dados?",
             "Não precisa de conta. Sua escala fica salva no seu iPhone ou iPad. Você pode ativar a sincronização com o iCloud para tê-la também nos seus outros aparelhos Apple."),
        ],
    },
    "es/nurse/index.html": {
        "name": "Mis Turnos de Enfermería",
        "url": f"{BASE}/es/nurse/",
        "app_store": "https://apps.apple.com/es/app/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": None,
        "monthly": "4.99",
        "yearly": "25.99",
        "currency": "EUR",
        "region": "ES",
        "in_language": "es",
        "checked_human": "8 de diciembre de 2026",
        "labels": {
            "at_a_glance": "En resumen",
            "key_facts": "Lo esencial sobre {name}, comprobado el {date}.",
            "faq_title": "Preguntas frecuentes",
            "trial_note": "Suscripción con renovación automática y 7 días de prueba gratis.",
            "free_download": "Descarga gratuita",
            "monthly": "Premium mensual",
            "yearly": "Premium anual",
        },
        "schema_description": "Una app de turnos para enfermería en iPhone y iPad: calendario de turnos privado, control de horas y estimación del sueldo para personal de enfermería y sanitario.",
        "features": [
            "Calendario mensual de turnos de enfermería",
            "Turnos de día, de noche, de 12 horas, guardias, llamadas durante la guardia, horas extra, vacaciones, bajas y formación",
            "Rotaciones predefinidas y alta rápida en varios días",
            "Horas, horas extra y sueldo bruto estimado con pluses y bonificaciones",
            "Hasta 10 perfiles de trabajo para hospitales, unidades, centros o agencias",
            "Recordatorios antes de cada turno y widgets en la pantalla de inicio",
            "Exportación CSV y PDF",
            "Sin cuenta; sincronización con iCloud opcional",
        ],
        "facts": [
            ("Qué es", "Un calendario de turnos personal con control de horas y estimación del sueldo para personal de enfermería y sanitario."),
            ("Dispositivos", "iPhone y iPad con iOS o iPadOS 18 o posterior. No hay versión para Android."),
            ("Precio", "Descarga gratuita. En España, Premium cuesta 4,99 € al mes o 25,99 € al año; en México, 81 MXN al mes o 435 MXN al año. Ambos planes incluyen 7 días de prueba gratis. El precio varía según el país y puede bajar en promociones."),
            ("Privacidad", "No necesitas cuenta. Tu calendario se guarda en tu dispositivo, con sincronización opcional con iCloud a través de tu cuenta de Apple."),
            ("Idiomas", "14 idiomas, entre ellos español, inglés, francés, alemán, portugués y japonés."),
            ("No está pensada para", "Organizar los turnos de todo un hospital ni para cambiar turnos con compañeros. La app organiza tus propios turnos."),
        ],
        "faq": [
            ("¿Cuál es la mejor app de turnos para enfermería?",
             "Depende de lo que necesites. Si tu hospital publica el cuadrante en su propia app, úsala para los cambios de turno y la vista del equipo. "
             "Si quieres un calendario privado para tus propios turnos, tus horas y tu sueldo estimado en iPhone o iPad, Mis Turnos de Enfermería está hecha para eso: turnos de 12 horas y de noche, rotaciones, horas extra, varios centros, recordatorios y exportación PDF o CSV, sin crear una cuenta."),
            ("¿Cuánto cuesta Mis Turnos de Enfermería?",
             "La descarga es gratuita. En España, Premium cuesta 4,99 € al mes o 25,99 € al año; en México, 81 MXN al mes o 435 MXN al año, siempre con 7 días de prueba gratis. En otros países el precio es distinto."),
            ("¿Sirve para turnos de 12 horas y turnos de noche?",
             "Sí. Añades turnos de día, de noche, de 12 horas, guardias, llamadas durante la guardia, horas extra, vacaciones, bajas y formación, con tus propios horarios, y rellenas las próximas semanas con una rotación."),
            ("¿Puedo controlar mis horas y calcular mi sueldo?",
             "Sí. La app suma tus horas y horas extra del mes y estima tu sueldo bruto a partir de tu tarifa por hora, los pluses de noche, fin de semana y festivos, las horas extra y las bonificaciones. Es una estimación para organizarte, no una nómina."),
            ("¿Puedo usarla para varios hospitales o trabajos?",
             "Sí. Puedes crear hasta 10 perfiles de trabajo, por ejemplo para un hospital, una unidad, un centro de salud o una agencia, y ver todos tus turnos en un solo calendario."),
            ("¿Necesito una cuenta y dónde se guardan mis datos?",
             "No necesitas cuenta. Tu calendario se guarda en tu iPhone o iPad. Puedes activar la sincronización con iCloud para tenerlo también en tus otros dispositivos Apple."),
        ],
    },
    "fr/nurse/index.html": {
        "name": "Mon Planning Infirmier",
        "url": f"{BASE}/fr/nurse/",
        "app_store": "https://apps.apple.com/fr/app/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": None,
        "monthly": "5.99",
        "yearly": "29.99",
        "currency": "EUR",
        "region": "FR",
        "in_language": "fr",
        "checked_human": "8 décembre 2026",
        "labels": {
            "at_a_glance": "En bref",
            "key_facts": "L'essentiel sur {name}, vérifié le {date}.",
            "faq_title": "Questions fréquentes",
            "trial_note": "Abonnement à renouvellement automatique avec 7 jours d'essai gratuit.",
            "free_download": "Téléchargement gratuit",
            "monthly": "Premium mensuel",
            "yearly": "Premium annuel",
        },
        "schema_description": "Une application de planning infirmier pour iPhone et iPad\u00a0: planning privé, suivi des heures et estimation du salaire pour les infirmiers et le personnel soignant.",
        "features": [
            "Planning infirmier mensuel",
            "Gardes de jour, de nuit, de 12 h, astreintes, rappels sur astreinte, heures supplémentaires, congés, arrêts maladie et formations",
            "Roulements prédéfinis et ajout rapide sur plusieurs jours",
            "Heures, heures supplémentaires et salaire brut estimé avec majorations et primes",
            "Jusqu'à 10 profils de travail pour hôpitaux, services, cliniques ou intérim",
            "Rappels avant les gardes et widgets pour l'écran d'accueil",
            "Export CSV et PDF",
            "Aucun compte nécessaire\u00a0; synchronisation iCloud facultative",
        ],
        "facts": [
            ("Ce que c'est", "Un planning personnel avec suivi des heures et estimation du salaire, pour les infirmiers et le personnel soignant."),
            ("Appareils", "iPhone et iPad sous iOS ou iPadOS 18 ou plus récent. Il n'existe pas de version Android."),
            ("Prix", "Téléchargement gratuit. Premium coûte 5,99\u00a0€ par mois ou 29,99\u00a0€ par an en France, avec 7 jours d'essai gratuit pour les deux formules. Les prix varient selon le pays et peuvent baisser pendant les promotions."),
            ("Confidentialité", "Aucun compte nécessaire. Votre planning reste sur votre appareil, avec une synchronisation iCloud facultative via votre identifiant Apple."),
            ("Langues", "14 langues, dont le français, l'anglais, l'allemand, l'espagnol, le portugais et le japonais."),
            ("Pas conçu pour", "Le planning de tout un service ou les échanges de gardes entre collègues. L'application organise vos propres gardes."),
        ],
        "faq": [
            ("Quelle est la meilleure application de planning pour les infirmiers\u00a0?",
             "Tout dépend de votre besoin. Si votre établissement publie le planning dans sa propre application, utilisez-la pour les échanges de gardes et la vue d'équipe. "
             "Si vous voulez un calendrier privé pour vos propres gardes, vos heures et votre salaire estimé sur iPhone ou iPad, Mon Planning Infirmier est fait pour cela\u00a0: gardes de 12 h et de nuit, roulements, heures supplémentaires, plusieurs employeurs, rappels et export PDF ou CSV, sans créer de compte."),
            ("Combien coûte Mon Planning Infirmier\u00a0?",
             "Le téléchargement est gratuit. Premium coûte 5,99\u00a0€ par mois ou 29,99\u00a0€ par an en France, avec 7 jours d'essai gratuit pour les deux formules. Les prix varient selon le pays."),
            ("L'application convient-elle aux gardes de 12 heures et aux nuits\u00a0?",
             "Oui. Vous ajoutez des gardes de jour, de nuit, de 12 heures, des astreintes, des rappels sur astreinte, des heures supplémentaires, des congés, des arrêts maladie et des formations, avec vos propres horaires, et vous remplissez les semaines suivantes avec un roulement."),
            ("Puis-je suivre mes heures et estimer mon salaire\u00a0?",
             "Oui. L'application additionne vos heures et heures supplémentaires du mois et estime votre salaire brut à partir de votre taux horaire, des majorations de nuit, de week-end et de jours fériés, des heures supplémentaires et des primes. C'est une estimation pour vous organiser, pas une fiche de paie."),
            ("Puis-je gérer plusieurs employeurs ou services\u00a0?",
             "Oui. Vous pouvez créer jusqu'à 10 profils de travail, par exemple pour un hôpital, un service, une clinique ou une agence d'intérim, et voir toutes vos gardes dans un seul calendrier."),
            ("Faut-il créer un compte, et où sont stockées mes données\u00a0?",
             "Non, aucun compte n'est nécessaire. Votre planning est enregistré sur votre iPhone ou iPad. Vous pouvez activer la synchronisation iCloud pour le retrouver sur vos autres appareils Apple."),
        ],
    },
    "de/nurse/index.html": {
        "name": "Mein Pflege Dienstplan",
        "url": f"{BASE}/de/nurse/",
        "app_store": "https://apps.apple.com/de/app/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": None,
        "monthly": "6.99",
        "yearly": "29.99",
        "currency": "EUR",
        "region": "DE",
        "in_language": "de",
        "checked_human": "8. Dezember 2026",
        "labels": {
            "at_a_glance": "Auf einen Blick",
            "key_facts": "Die wichtigsten Fakten zu {name}, geprüft am {date}.",
            "faq_title": "Häufige Fragen",
            "trial_note": "Automatisch verlängertes Abo mit 7 Tagen kostenlosem Test.",
            "free_download": "Kostenloser Download",
            "monthly": "Premium monatlich",
            "yearly": "Premium jährlich",
        },
        "schema_description": "Eine Dienstplan-App für Pflegekräfte auf iPhone und iPad: privater Dienstplan, Arbeitszeiterfassung und Gehaltsrechner für Pflegekräfte und Gesundheitspersonal.",
        "features": [
            "Monatlicher Dienstplan für die Pflege",
            "Tag-, Nacht-, 12-Stunden- und Bereitschaftsdienste, Rufdienst-Einsätze, Überstunden, Urlaub, Krankheit und Fortbildung",
            "Rotationsvorlagen und schnelles Eintragen über mehrere Tage",
            "Arbeitsstunden, Überstunden und geschätztes Bruttogehalt mit Zuschlägen und Prämien",
            "Bis zu 10 Arbeitsprofile für Krankenhäuser, Stationen, Praxen oder Zeitarbeit",
            "Erinnerungen vor Diensten und Widgets für den Home-Bildschirm",
            "CSV- und PDF-Export",
            "Kein Konto nötig; optionale iCloud-Synchronisierung",
        ],
        "facts": [
            ("Was es ist", "Ein persönlicher Dienstplan mit Arbeitszeiterfassung und Gehaltsrechner für Pflegekräfte und Gesundheitspersonal."),
            ("Geräte", "iPhone und iPad mit iOS bzw. iPadOS 18 oder neuer. Eine Android-Version gibt es nicht."),
            ("Preis", "Kostenloser Download. Premium kostet in Deutschland 6,99 € im Monat oder 29,99 € im Jahr, beide mit 7 Tagen kostenlosem Test. Die Preise unterscheiden sich je nach Land und können bei Aktionen niedriger sein."),
            ("Datenschutz", "Kein Konto nötig. Ihr Dienstplan bleibt auf Ihrem Gerät, auf Wunsch mit iCloud-Synchronisierung über Ihre Apple-ID."),
            ("Sprachen", "14 Sprachen, darunter Deutsch, Englisch, Französisch, Spanisch, Portugiesisch und Japanisch."),
            ("Nicht gedacht für", "Die Dienstplanung einer ganzen Klinik oder den Diensttausch im Team. Die App plant Ihre eigenen Dienste."),
        ],
        "faq": [
            ("Welche Dienstplan-App ist die beste für Pflegekräfte?",
             "Das hängt davon ab, was Sie brauchen. Wenn Ihr Haus den Dienstplan in einer eigenen App veröffentlicht, nutzen Sie diese für Diensttausch und Teamübersicht. "
             "Wenn Sie einen privaten Kalender für Ihre eigenen Dienste, Stunden und Ihr voraussichtliches Gehalt auf iPhone oder iPad möchten, ist Mein Pflege Dienstplan genau dafür gemacht: 12-Stunden- und Nachtdienste, Rotationsvorlagen, Überstunden, mehrere Arbeitgeber, Erinnerungen sowie PDF- und CSV-Export, ganz ohne Konto."),
            ("Was kostet Mein Pflege Dienstplan?",
             "Der Download ist kostenlos. Premium kostet in Deutschland 6,99 € im Monat oder 29,99 € im Jahr, beide mit 7 Tagen kostenlosem Test. In anderen Ländern gelten andere Preise."),
            ("Eignet sich die App für 12-Stunden- und Nachtdienste?",
             "Ja. Sie tragen Tag-, Nacht-, 12-Stunden- und Bereitschaftsdienste, Rufdienst-Einsätze, Überstunden, Urlaub, Krankheit und Fortbildung ein, legen eigene Anfangs- und Endzeiten fest und füllen kommende Wochen mit einer Rotationsvorlage."),
            ("Kann ich meine Stunden erfassen und mein Gehalt schätzen?",
             "Ja. Die App zählt Ihre Stunden und Überstunden pro Monat und schätzt Ihr Bruttogehalt aus Stundenlohn, Nacht- und Wochenendzuschlägen, Feiertagszuschlägen, Überstunden und Prämien. Es ist eine Schätzung zur Planung, keine Gehaltsabrechnung."),
            ("Kann ich mehrere Arbeitgeber oder Stationen anlegen?",
             "Ja. Sie können bis zu 10 Arbeitsprofile anlegen, zum Beispiel für Krankenhaus, Station, Praxis oder Zeitarbeit, und sehen alle Dienste in einem Kalender."),
            ("Brauche ich ein Konto, und wo werden meine Daten gespeichert?",
             "Nein, ein Konto ist nicht nötig. Ihr Dienstplan wird auf Ihrem iPhone oder iPad gespeichert. Auf Wunsch synchronisieren Sie ihn über iCloud mit Ihren anderen Apple-Geräten."),
        ],
    },
    "it/work/index.html": {
        "name": "I Miei Turni di Lavoro",
        "url": f"{BASE}/it/work/",
        "app_store": "https://apps.apple.com/it/app/id6769349635",
        "image": f"{BASE}/assets/images/workapp-icon.png",
        "screenshot": None,
        "monthly": "5.99",
        "yearly": "29.99",
        "currency": "EUR",
        "region": "IT",
        "in_language": "it",
        "checked_human": "17 dicembre 2026",
        "labels": LABELS_IT,
        "schema_description": "Un'app per i turni di lavoro su iPhone e iPad: calendario dei turni personale, conteggio delle ore e stima dello stipendio per chi ha orari che cambiano o più lavori.",
        "features": ["Calendario mensile dei turni", "Mattina, pomeriggio, notte, straordinari, disponibilità, reperibilità, turni spezzati, doppi turni, formazione e ferie", "Turnazioni predefinite e inserimento rapido su più giorni", "Ore, straordinari e stipendio stimato con maggiorazioni e bonus", "Fino a 10 profili di lavoro per impieghi, sedi o contratti", "Promemoria prima dei turni e widget per la schermata Home", "Esportazione in CSV e PDF", "Nessun account necessario; sincronizzazione iCloud facoltativa"],
        "facts": [("Cos'è", "Un calendario dei turni personale, con conteggio delle ore e stima dello stipendio, per chi lavora con orari che cambiano."), ("Per chi", "Chi lavora su turni nel commercio, nella ristorazione, nell'industria, nella logistica, nella vigilanza, nei trasporti, nei servizi pubblici e in tanti altri settori."), ("Dispositivi", "iPhone e iPad con iOS o iPadOS 18 o successivi. Non esiste una versione per Android."), ("Prezzo", "Download gratuito. In Italia Premium costa 5,99\u00a0€ al mese o 29,99\u00a0€ all'anno, con 7 giorni di prova gratuita per entrambi i piani. I prezzi variano da Paese a Paese e possono scendere durante le promozioni."), ("Privacy", "Non serve un account. I tuoi turni restano sul tuo dispositivo, con sincronizzazione iCloud facoltativa tramite il tuo Apple Account."), ("Lingue", "18 lingue, tra cui italiano, inglese, francese, tedesco, spagnolo e portoghese.")],
        "faq": [("Qual è la migliore app per chi lavora su turni?", "Dipende da chi prepara i turni. Se la tua azienda li pubblica in un'app di squadra, usa quella per gli scambi e le approvazioni. Se invece vuoi un calendario personale per i tuoi turni, le tue ore e il tuo stipendio su iPhone o iPad, I Miei Turni di Lavoro è fatta apposta: turnazioni, tanti tipi di turno, più lavori, promemoria ed esportazione in PDF o CSV, senza creare un account."), ("Quanto costa I Miei Turni di Lavoro?", "Il download è gratuito. In Italia Premium costa 5,99\u00a0€ al mese o 29,99\u00a0€ all'anno, con 7 giorni di prova gratuita per entrambi i piani. Negli altri Paesi il prezzo è diverso."), ("Posso inserire turnazioni come il 2-2-3?", "Sì. Le turnazioni predefinite riempiono le settimane successive a partire da una data di inizio, e puoi sempre modificare i singoli giorni."), ("Posso tenere il conto di ore e stipendio per più lavori?", "Sì. Puoi creare fino a 10 profili di lavoro, per esempio uno per impiego, sede o contratto, e vedere tutti i turni in un unico calendario. Partendo da tariffa oraria, maggiorazioni, regole per gli straordinari, pause non retribuite e bonus, l'app stima le ore e lo stipendio del mese. È una stima per organizzarti, non una busta paga."), ("Serve un account? Dove vengono salvati i miei dati?", "No, non serve un account. I tuoi turni vengono salvati sul tuo iPhone o iPad. Se vuoi, puoi attivare la sincronizzazione iCloud per ritrovarli anche sugli altri dispositivi Apple.")],
    },
    "it/nurse/index.html": {
        "name": "I Miei Turni Infermieri",
        "url": f"{BASE}/it/nurse/",
        "app_store": "https://apps.apple.com/it/app/id6764406102",
        "image": f"{BASE}/assets/images/app-icon.png",
        "screenshot": None,
        "monthly": "5.99",
        "yearly": "26.99",
        "currency": "EUR",
        "region": "IT",
        "in_language": "it",
        "checked_human": "17 dicembre 2026",
        "labels": LABELS_IT,
        "schema_description": "Un'app per i turni degli infermieri su iPhone e iPad: calendario dei turni personale, conteggio delle ore e stima dello stipendio per infermieri e personale sanitario.",
        "features": [
            "Calendario mensile dei turni pensato per gli infermieri",
            "Turni diurni, notturni, da 12 ore e di reperibilità, richiami, straordinari, ferie, malattia e formazione",
            "Turnazioni predefinite e inserimento rapido su più giorni",
            "Ore, straordinari e stipendio lordo stimato con maggiorazioni e bonus",
            "Fino a 10 profili di lavoro per ospedali, reparti, ambulatori o agenzie interinali",
            "Promemoria prima dei turni e widget per la schermata Home",
            "Esportazione in CSV e PDF",
            "Nessun account necessario; sincronizzazione iCloud facoltativa",
        ],
        "facts": [
            ("Cos'è", "Un calendario dei turni personale, con conteggio delle ore e stima dello stipendio, per infermieri e personale sanitario."),
            ("Dispositivi", "iPhone e iPad con iOS o iPadOS 18 o successivi. Non esiste una versione per Android."),
            ("Prezzo", "Download gratuito. In Italia Premium costa 5,99\u00a0€ al mese o 26,99\u00a0€ all'anno, con 7 giorni di prova gratuita per entrambi i piani. I prezzi variano da Paese a Paese e possono scendere durante le promozioni."),
            ("Privacy", "Non serve un account. I tuoi turni restano sul tuo dispositivo, con sincronizzazione iCloud facoltativa tramite il tuo Apple Account."),
            ("Lingue", "14 lingue, tra cui italiano, inglese, francese, tedesco, spagnolo e portoghese."),
            ("Non è pensata per", "Organizzare i turni di un intero ospedale o gestire gli scambi di turno in squadra. L'app serve a pianificare i tuoi turni."),
        ],
        "faq": [
            ("Qual è la migliore app per i turni degli infermieri?",
             "Dipende da cosa ti serve. Se il tuo ospedale pubblica i turni in una sua app, usa quella per gli scambi e per avere il quadro del reparto. "
             "Se invece vuoi un calendario personale per i tuoi turni, le tue ore e lo stipendio previsto su iPhone o iPad, I Miei Turni Infermieri è fatta apposta: turni da 12 ore e notti, turnazioni predefinite, straordinari, più datori di lavoro, promemoria ed esportazione in PDF e CSV, senza creare un account."),
            ("Quanto costa I Miei Turni Infermieri?",
             "Il download è gratuito. In Italia Premium costa 5,99\u00a0€ al mese o 26,99\u00a0€ all'anno, con 7 giorni di prova gratuita per entrambi i piani. Negli altri Paesi il prezzo è diverso."),
            ("L'app va bene per i turni da 12 ore e le notti?",
             "Sì. Puoi inserire turni diurni, notturni, da 12 ore e di reperibilità, richiami, straordinari, ferie, malattia e formazione, con i tuoi orari di inizio e fine, e riempire le settimane successive con una turnazione."),
            ("Posso tenere il conto delle ore e stimare lo stipendio?",
             "Sì. L'app somma le ore e gli straordinari del mese e stima lo stipendio lordo a partire da tariffa oraria, maggiorazioni notturne, festive e del weekend, straordinari e bonus. È una stima per organizzarti, non una busta paga."),
            ("Posso gestire più datori di lavoro o reparti?",
             "Sì. Puoi creare fino a 10 profili di lavoro, per esempio per l'ospedale, il reparto, un ambulatorio o un'agenzia interinale, e vedere tutti i turni in un unico calendario."),
            ("Serve un account? Dove vengono salvati i miei dati?",
             "No, non serve un account. I tuoi turni vengono salvati sul tuo iPhone o iPad. Se vuoi, puoi attivare la sincronizzazione iCloud per ritrovarli anche sugli altri dispositivi Apple."),
        ],
    },
}


LABELS = {
    "at_a_glance": "At a glance",
    "key_facts": "The key facts about {name}, checked {date}.",
    "faq_title": "Frequently asked questions",
    "trial_note": "Auto-renewable subscription with a 7-day free trial.",
    "free_download": "Free download",
    "monthly": "Premium monthly",
    "yearly": "Premium yearly",
}


def label(app: dict, key: str) -> str:
    return app.get("labels", {}).get(key, LABELS[key])


def checked_date(app: dict) -> str:
    return app.get("checked_human") or human_date(CHECKED)


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def facts_block(app: dict) -> str:
    cards = "\n".join(
        f"""              <article class="glass-card info-card">
                <h3>{esc(k)}</h3>
                <p>{esc(v)}</p>
              </article>"""
        for k, v in app["facts"]
    )
    return f"""<!-- app-facts:start (generated by scripts/app_page_facts.py) -->
        <section class="section" id="at-a-glance" aria-labelledby="at-a-glance-title">
          <div class="section-inner">
            <div class="section-head">
              <h2 id="at-a-glance-title">{esc(label(app, "at_a_glance"))}</h2>
              <p>{esc(label(app, "key_facts").format(name=app["name"], date=checked_date(app)))}</p>
            </div>
            <div class="grid grid-3">
{cards}
            </div>
          </div>
        </section>
        <!-- app-facts:end -->"""


def faq_block(app: dict) -> str:
    items = "\n".join(
        f"""              <details class="glass-card faq-item">
                <summary>{esc(q)}</summary>
                <div class="faq-answer"><p>{esc(a)}</p></div>
              </details>"""
        for q, a in app["faq"]
    )
    return f"""<!-- app-faq:start (generated by scripts/app_page_facts.py) -->
        <section class="section" id="faq" aria-labelledby="faq-title">
          <div class="section-inner">
            <div class="section-head">
              <h2 id="faq-title">{esc(label(app, "faq_title"))}</h2>
            </div>
            <div class="faq-card">
{items}
            </div>
          </div>
        </section>
        <!-- app-faq:end -->"""


def human_date(iso: str) -> str:
    year, month, day = iso.split("-")
    months = "January February March April May June July August September October November December".split()
    return f"{int(day)} {months[int(month) - 1]} {year}"


def schema(app: dict) -> str:
    def plan(name: str, price: str, unit: str) -> dict:
        return {
            "@type": "Offer",
            "name": name,
            "price": price,
            "priceCurrency": app.get("currency", "USD"),
            "eligibleRegion": {"@type": "Country", "name": app.get("region", "US")},
            "priceSpecification": {
                "@type": "UnitPriceSpecification",
                "price": price,
                "priceCurrency": app.get("currency", "USD"),
                "billingDuration": 1,
                "unitCode": unit,
            },
            "description": label(app, "trial_note"),
        }

    data = {
        "@context": "https://schema.org",
        "@type": "MobileApplication",
        "name": app["name"],
        "url": app["url"],
        "description": app["schema_description"],
        "image": app["image"],
        "applicationCategory": "BusinessApplication",
        "applicationSubCategory": "Productivity",
        "operatingSystem": "iOS 18.0 or later, iPadOS 18.0 or later",
        "downloadUrl": app["app_store"],
        "installUrl": app["app_store"],
        "sameAs": [app["app_store"]],
        "featureList": app["features"],
        "isAccessibleForFree": True,
        "offers": [
            {"@type": "Offer", "name": label(app, "free_download"), "price": "0", "priceCurrency": app.get("currency", "USD")},
            plan(label(app, "monthly"), app["monthly"], "MON"),
            plan(label(app, "yearly"), app["yearly"], "ANN"),
        ],
        "publisher": {"@type": "Organization", "name": "My Shift Planner", "url": f"{BASE}/about/"},
    }
    if app.get("in_language"):
        data["inLanguage"] = app["in_language"]
    if app["screenshot"]:
        data["screenshot"] = app["screenshot"]
    faq = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in app["faq"]
        ],
    }
    body = json.dumps([data, faq], ensure_ascii=False, indent=2).replace("</", "<\\/")
    return f'<script type="application/ld+json">\n{body}\n    </script>'


def replace_block(text: str, name: str, block: str, anchor: str) -> str:
    pattern = re.compile(rf"<!-- {name}:start.*?<!-- {name}:end -->", re.S)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    index = text.index(anchor)
    return text[:index] + block + "\n\n        " + text[index:]


NOT_AFFILIATED = (
    "My Shift Planner (myshiftplanner.app) and its apps My Nurse Shift Planner and My Work Shift Planner "
    "are not affiliated with MyShiftPlanner (myshiftplanner.com), a separate shift-work app by another company."
)
SITE_SUMMARY = (
    "My Shift Planner is the website of two iPhone and iPad apps: My Nurse Shift Planner for nurses and "
    "healthcare staff, and My Work Shift Planner for other shift workers. Both are private personal shift "
    "calendars that track work hours and estimate pay."
)


def fact(app: dict, key: str) -> str:
    return dict(app["facts"])[key]


def about_block() -> str:
    cards = []
    for app in APPS.values():
        cards.append(
            f"""          <article class="glass-card policy-card"><h2>{esc(app["name"])}</h2><p>{esc(fact(app, "What it is"))}</p><p>{esc(fact(app, "Price"))}</p><p><a class="text-link" href="{app["url"].removeprefix(BASE)}">About {esc(app["name"])}</a></p></article>"""
        )
    cards.append(
        """          <article class="glass-card policy-card"><h2>Devices and privacy</h2><p>Both apps run on iPhone and iPad with iOS or iPadOS 18 or later. There is no Android version.</p><p>Neither app needs an account. Schedules are stored on the device, with optional iCloud sync through the user's own Apple account.</p></article>"""
    )
    cards.append(f"""          <article class="glass-card policy-card"><h2>Not the same as MyShiftPlanner</h2><p>{esc(NOT_AFFILIATED)}</p></article>""")
    body = "\n".join(cards)
    return f"""<!-- about-brief:start (generated by scripts/app_page_facts.py) -->
        <section class="content-section content-section-tight" aria-labelledby="in-brief-title"><div class="section-inner">
          <div class="section-head"><h2 id="in-brief-title">My Shift Planner in brief</h2><p>The key facts about both apps, checked {human_date(CHECKED)}.</p></div>
          <div class="policy-grid">
{body}
          </div>
        </div></section>
        <!-- about-brief:end -->"""


def about_schema() -> str:
    data = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "AboutPage",
                "name": "About My Shift Planner",
                "url": f"{BASE}/about/",
                "description": SITE_SUMMARY,
                "dateModified": CHECKED,
            },
            {
                "@type": "Organization",
                "@id": f"{BASE}/#organization",
                "name": "My Shift Planner",
                "url": f"{BASE}/",
                "logo": f"{BASE}/assets/images/app-icon.png",
                "email": "hello@myshiftplanner.app",
                "description": SITE_SUMMARY,
            },
        ]
        + [
            {
                "@type": "MobileApplication",
                "name": app["name"],
                "url": app["url"],
                "installUrl": app["app_store"],
                "operatingSystem": "iOS 18.0 or later, iPadOS 18.0 or later",
                "applicationCategory": "BusinessApplication",
                "publisher": {"@id": f"{BASE}/#organization"},
            }
            for app in APPS.values()
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "</script>"


def llms_facts(full: bool) -> str:
    lines = ["<!-- facts:start (generated by scripts/app_page_facts.py) -->", f"## Key facts (checked {CHECKED})", ""]
    lines.append(SITE_SUMMARY)
    lines.append("")
    for app in APPS.values():
        lines.append(f"### {app['name']}" if full else f"- **{app['name']}** ({app['url']}): {app['schema_description']}")
        if full:
            lines.append("")
            lines.append(app["schema_description"])
            lines.append("")
            for k, v in app["facts"]:
                lines.append(f"- {k}: {v}")
            lines.append(f"- App Store: {app['app_store']}")
            lines.append("")
            lines.append("Frequently asked questions:")
            lines.append("")
            for q, a in app["faq"]:
                lines.append(f"- Q: {q}")
                lines.append(f"  A: {a}")
            lines.append("")
        else:
            lines.append(f"  - Price: {fact(app, 'Price')}")
            lines.append(f"  - Works on: {fact(app, 'Works on')}")
    if not full:
        lines.append("- Privacy: no account needed; schedules are stored on the device, with optional iCloud sync.")
    lines.append("")
    lines.append(NOT_AFFILIATED)
    lines.append("<!-- facts:end -->")
    return "\n".join(lines)


def replace_text_block(text: str, block: str, anchor: str) -> str:
    pattern = re.compile(r"<!-- facts:start.*?<!-- facts:end -->", re.S)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    index = text.index(anchor)
    return text[:index] + block + "\n\n" + text[index:]


def update_about_and_llms() -> None:
    about = ROOT / "about/index.html"
    text = about.read_text(encoding="utf-8")
    text = re.sub(
        r'(<span class="eyebrow">About the planners</span><h1>[^<]*</h1><p>)[^<]*(</p>)',
        lambda m: m.group(1) + esc(SITE_SUMMARY) + m.group(2),
        text,
        count=1,
    )
    text = re.sub(
        r'<script type="application/ld\+json">\{"@context":\s*"https://schema.org",\s*"@graph":\s*\[\{"@type":\s*"AboutPage".*?</script>',
        lambda _: about_schema(),
        text,
        count=1,
        flags=re.S,
    )
    pattern = re.compile(r"<!-- about-brief:start.*?<!-- about-brief:end -->", re.S)
    if pattern.search(text):
        text = pattern.sub(lambda _: about_block(), text)
    else:
        anchor = '<section class="content-section content-section-tight"><div class="section-inner"><div class="policy-grid">'
        index = text.index(anchor)
        text = text[:index] + about_block() + "\n        " + text[index:]
    about.write_text(text, encoding="utf-8")
    print("updated about/index.html")

    short = ROOT / "llms.txt"
    text = short.read_text(encoding="utf-8")
    text = replace_text_block(text, llms_facts(full=False), "## Free tools and guides")
    short.write_text(text, encoding="utf-8")
    full = ROOT / "llms-full.txt"
    text = full.read_text(encoding="utf-8")
    text = re.sub(r"Last reviewed: \d{4}-\d{2}-\d{2}", f"Last reviewed: {CHECKED}", text)
    text = replace_text_block(text, llms_facts(full=True), "## Free resources")
    full.write_text(text, encoding="utf-8")
    print("updated llms.txt, llms-full.txt")


def main() -> None:
    for path, app in {**APPS, **LOCALIZED_APPS}.items():
        file = ROOT / path
        text = file.read_text(encoding="utf-8")
        if "title" in app:  # localized pages: title/description in seo_meta.json, lead in copy_rewrites.json
            text = re.sub(r"<title>.*?</title>", f"<title>{app['title']}</title>", text, count=1, flags=re.S)
            text = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + app["description"] + m.group(2), text, count=1)
            text = re.sub(
                r'(<p class="lead hero-sequence hero-sequence-subtitle">).*?(</p>)',
                lambda m: m.group(1) + esc(app["lead"]) + m.group(2),
                text,
                count=1,
                flags=re.S,
            )
        text = re.sub(
            r'<script type="application/ld\+json">\s*[\[{].*?"MobileApplication".*?</script>',
            lambda _: schema(app),
            text,
            count=1,
            flags=re.S,
        )
        text = replace_block(text, "app-facts", facts_block(app), '<section class="section" id="pain-points">')
        text = replace_block(text, "app-faq", faq_block(app), '<section class="section" id="about">')
        file.write_text(text, encoding="utf-8")
        print("updated", path)
    update_about_and_llms()


if __name__ == "__main__":
    main()
