# -*- coding: utf-8 -*-
"""Kob House landing pages for paid social (Meta). Run: python3 build_lp.py

One page per book, English under /go/, French under /fr/go/ (only the books that exist in French).
Pages are noindex: they exist for ad traffic, the catalogue pages stay the SEO pages.

URL parameters, to match the ad the visitor clicked:
  ?v=gift | chess | mystery          Murder Mate hero variants, on every page
  ?v=elementary | matetwo | defi | soir (EN) and echec | dame | defi | soir (FR): series pages only
  utm_content of the ads already running picks the right headline even when several ads share a ?v= (UTM_V)
  ?v=gift | slow | city              Murder Map hero variants
  ?v=cadeau | enquete                French Murder Mate variants
  ?m=uk | us | fr | de | ca | au | se | ie | nl | be | es | it | pl   force the Amazon marketplace (default: browser language)
Example ad URL: https://kobhouse.com/go/murder-mate-india/?v=gift&m=uk&utm_source=meta&utm_campaign=xmas

Tracking: Meta pixel PIXEL_ID, loaded ONLY after the visitor accepts the cookie banner (choice kept 6 months
in localStorage, reopened from the footer link). Events: PageView + ViewContent on load, AmazonClick (custom)
on every Amazon button. Refused or no choice: nothing is loaded, nothing is sent.
"""
import os, json, html

H = os.path.dirname(os.path.abspath(__file__))
E = html.escape

PIXEL_ID = '1480439317584432'  # Kob House Pixel (Meta, portefeuille Kob House, created 08/12/2026)

FROG = '''<svg viewBox="0 0 120 100" aria-hidden="true"><g fill="currentColor"><circle cx="34" cy="26" r="22"/><circle cx="86" cy="26" r="22"/><path d="M6 46 Q60 14 114 46 L114 66 Q114 96 60 96 Q6 96 6 66 Z"/></g><g fill="#fff"><circle cx="34" cy="26" r="11"/><circle cx="86" cy="26" r="11"/></g><g fill="currentColor"><circle cx="38" cy="28" r="6"/><circle cx="90" cy="28" r="6"/></g><path d="M28 70 Q60 92 92 70" stroke="#fff" stroke-width="6" fill="none" stroke-linecap="round"/></svg>'''
CART = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3h2l2.4 12.5a2 2 0 0 0 2 1.5h8.6a2 2 0 0 0 2-1.5L22 7H6"/><circle cx="10" cy="21" r="1"/><circle cx="18" cy="21" r="1"/></svg>'

# Prices shown on the page, by marketplace (from the project summary, 06/11/2026). Other markets: no price shown.
PRICES = {
    'mate': {'amazon.com': '$11.99', 'amazon.co.uk': '£10.99'},
    'map': {'amazon.com': '$13.99', 'amazon.co.uk': '£11.99'},
    'matefr': {'amazon.fr': 'moins de 12 €'},
}

# ------------------------------------------------------------------ data
MATE = {
 'india': dict(name='India', asin='B0HL6LYHMQ', bg='#0F7B5F', acc='#CDB8F5', cover='/assets/lp/cover-india.webp',
   anatomy='/assets/lp/anatomy-india.webp', page='/murder-mate/', setting='Udaipur · 1932', kindle=True,
   hook=('The king is dead.', 'Which piece did it?'),
   blurb='Udaipur, 1932. The monsoon has cut the palace off from the world, the telephone line is down, and guests keep dying at a rate of roughly one per evening. Inspector Rao of the Bombay police was only supposed to stay for the weekend.',
   rule='The weapon is the mate',
   twist=('The rules in one minute', 'Find every mate. Then believe the witnesses.', [
     ('The killer acts alone', 'Only one white piece moves. Black answers with anything he likes, and the killer still mates in the number of moves the case states. Several suspects can usually manage it. That is the point.'),
     ('Three sentences, no gossip', '"X never left the Library." "Nobody set foot in the Stepwell." "Somebody went through the Kitchens." Each one is defined in the rules, so nothing is vague.'),
     ('Who, where, how', 'Name the guest, the room where the mating move lands, and the kind of mate. From Chief Inspector on, one witness is lying: find out who.')]),
   levels=[('Rookie', 'Mate in one.', '01-08 · 5-10 min'), ('Detective', 'Mate in two, and the first move is rarely a check.', '09-20 · 15-30 min'),
           ('Chief Inspector', 'Mate in two, and one witness is lying.', '21-33 · 30-40 min'), ('Commissioner', 'Mate in three. One liar.', '34-40 · 30-45 min')]),
 'uzbekistan': dict(name='Uzbekistan', asin='B0HLXFT9VK', bg='#0E6E8C', acc='#F6C28B', cover='/assets/lp/cover-uzbekistan.webp',
   anatomy='/assets/lp/anatomy-uzbekistan.webp', page='/murder-mate/uzbekistan/', setting='Samarkand · 1403', kindle=True,
   hook=('One of the guards', 'is a suspect.'),
   blurb='Samarkand, 1403. The Emir has ridden to war and left behind a garden palace, a treasury and a mosque still in scaffolding. Muhtasib Karim, inspector of the markets, was asked to keep order. Then the guards started lying, and one of them was never a guard at all.',
   rule='Promotion: the impostor pawn',
   twist=('The twist · Promotion', 'Guards never kill. Except this one.', [
     ('Guards never kill', 'The white pawns are the palace guards. They stand still, they block, they protect. They never deliver the mate.'),
     ('Except this one', 'A pawn marked "?" is someone in disguise. It moves like a pawn, and on the last rank it becomes a queen. Then it can kill.'),
     ('Killer or decoy', 'In 21 of the 40 cases, a guard is not what he seems. Sometimes he is the killer. Sometimes he is there to make you look the wrong way.')]),
   levels=[('Rookie', 'Mate in one. The impostor may already be on the board.', '01-08 · 5-10 min'), ('Detective', 'Mate in two, and the first move is rarely a check.', '09-20 · 15-30 min'),
           ('Chief Inspector', 'Three suspects or more can kill, and one witness is lying.', '21-33 · 25-35 min'), ('Commissioner', 'Mate in three. One liar.', '34-40 · 30-40 min')]),
 'persia': dict(name='Persia', asin='B0HM5JGK2Y', bg='#243A8C', acc='#F4A3B8', cover='/assets/lp/cover-persia.webp',
   anatomy='/assets/lp/anatomy-persia.webp', page='/murder-mate/persia/', setting='Isfahan · 1611', kindle=False,
   hook=('One piece moved.', 'Another one killed.'),
   blurb='Isfahan, 1611. The Shah is away at war, and his palace on the great square is full of envoys, merchants and relatives waiting out the winter. Night after night, one of them dies. Darugha Farhad, chief of the city watch, keeps order. This time, the killer may not have worked alone.',
   rule='Discovered check: the accomplice',
   twist=('The twist · Discovered check', 'This time, the killer had help.', [
     ('The killer gives mate', 'On the last move, the piece that moves is the piece that gives check. That piece is the killer.'),
     ('The accomplice opens the door', 'Sometimes another guest moved first: one move, then never again. In a mate in one, the accomplice simply steps out of the line, and the killer mates without moving.'),
     ('Name them both', '15 of the 40 cases have an accomplice. Every pair is a possible plan, and the witnesses must rule them all out.')]),
   levels=[('Rookie', 'Mate in one. Sometimes someone steps out of the killer\'s way.', '01-08 · 5-10 min'), ('Detective', 'Mate in two. One suspect alone, or a pair.', '09-20 · 15-25 min'),
           ('Chief Inspector', 'More pairs to rule out, and one witness is lying.', '21-33 · 25-30 min'), ('Commissioner', 'Mate in three. Any two guests could have held the door.', '34-40 · 30-45 min')]),
 'usa': dict(name='USA', asin='B0HMYR86ZJ', bg='#4E5B31', acc='#FF7B61', cover='/assets/lp/cover-usa.webp',
   anatomy='/assets/lp/anatomy-usa.webp', page='/murder-mate/usa/', setting='Reno · 1985', kindle=False,
   hook=('A pawn ran past.', 'Who was watching?'),
   blurb='Reno, Nevada, 1985. Americans and Soviets play a friendship chess match under the casino lights of the Golden Pawn, and morning after morning somebody in the hotel misses breakfast for good. The FBI sent Special Agent Ruth Calder to keep the peace. She is running out of peace.',
   rule='En passant: just passing by',
   twist=('The twist · En passant', 'The hardest book of the series.', [
     ('Black\'s last move', 'Every case shows it with an arrow: a black pawn has just run two squares, straight past one of the security agents.'),
     ('One chance, on move one', 'For that first move only, the agent beside it may take en passant. Then it keeps moving like a pawn, and may even become a queen.'),
     ('Built to be hard', 'From Chief Inspector on, several suspects often break exactly one testimony each. Only careful reasoning tells you which one is the lie.')]),
   levels=[('Rookie', 'Mate in one. Sometimes the agent beside the arrow did it.', '01-08 · 5-10 min'), ('Detective', 'Mate in two. The witnesses must rule suspects out together.', '09-20 · 20-35 min'),
           ('Chief Inspector', 'Mate in two, and one witness is lying.', '21-33 · 30-60 min'), ('Commissioner', 'Mate in three, one liar, more than one suspect who almost fits.', '34-40 · 45-90 min')]),
}

MATE_FR = {
 'inde': dict(name='Inde', asin='B0HQS48C8X', bg='#0F7B5F', acc='#CDB8F5', cover='/assets/lp/cover-inde-fr.webp', cover_bare=True,
   anatomy='/assets/lp/anatomy-inde-fr.webp', setting='Udaipur · 1932', en='india',
   hook=('Le roi est mort.', 'Quelle pièce a tué ?'),
   blurb='Udaipur, 1932. La mousson a coupé le palais du monde, le téléphone ne répond plus, et les invités meurent au rythme d\'environ un par soir. L\'inspecteur Rao, de la police de Bombay, ne devait rester que le week-end.',
   rule='L\'arme du crime, c\'est le mat',
   twist=('Les règles en une minute', 'Trouvez tous les mats. Puis croyez les témoins.', [
     ('Le tueur agit seul', 'Une seule pièce blanche bouge. Les Noirs répondent ce qu\'ils veulent, et le tueur mate quand même dans le nombre de coups annoncé. Plusieurs suspects en sont souvent capables : c\'est tout le jeu.'),
     ('Trois phrases, pas de ragots', '« X n\'a jamais quitté la bibliothèque. » « Personne n\'est entré dans le puits à degrés. » Chaque phrase est définie dans les règles : rien n\'est flou.'),
     ('Qui, où, comment', 'Nommez l\'invité, la pièce du palais où tombe le coup de mat, et le type de mat. À partir d\'Inspecteur principal, un témoin ment : trouvez lequel.')]),
   levels=[('Recrue', 'Mat en un.', '01 à 08 · 5 à 10 min'), ('Inspecteur', 'Mat en deux.', '09 à 20 · 15 à 30 min'),
           ('Inspecteur principal', 'Mat en deux, un mensonge.', '21 à 33 · 30 à 40 min'), ('Commissaire', 'Mat en trois, un mensonge.', '34 à 40 · 30 à 45 min')]),
 'ouzbekistan': dict(name='Ouzbékistan', asin='B0HQTLWZDM', bg='#0E6E8C', acc='#F6C28B', cover='/assets/lp/cover-ouzbekistan-fr.webp', cover_bare=True,
   anatomy='/assets/lp/anatomy-ouzbekistan-fr.webp', setting='Samarcande · 1403', en='uzbekistan',
   hook=('L\'un des gardes', 'est un suspect.'),
   blurb='Samarcande, 1403. L\'Émir est parti en guerre et a laissé derrière lui un palais-jardin, un trésor et une mosquée encore en échafaudages. Le muhtasib Karim doit maintenir l\'ordre jusqu\'à son retour. Puis les gardes se sont mis à mentir, et l\'un d\'eux n\'a jamais été un garde.',
   rule='La promotion : le pion imposteur',
   twist=('Le twist · La promotion', 'Les gardes ne tuent jamais. Sauf celui-là.', [
     ('Les gardes ne tuent jamais', 'Les pions blancs sont les gardes du palais. Ils restent en place, ils bloquent, ils protègent. Ils ne donnent jamais le mat.'),
     ('Sauf celui-là', 'Un pion marqué « ? » est quelqu\'un de déguisé. Il avance comme un pion et, sur la dernière rangée, devient dame. Alors il peut tuer.'),
     ('Tueur ou leurre', 'Dans 21 affaires sur 40, un garde n\'est pas celui qu\'il prétend. Parfois c\'est le tueur. Parfois il est là pour vous faire regarder ailleurs.')]),
   levels=[('Recrue', 'Mat en un.', '01 à 08 · 5 à 10 min'), ('Inspecteur', 'Mat en deux.', '09 à 20 · 15 à 30 min'),
           ('Inspecteur principal', 'Mat en deux, un mensonge.', '21 à 33 · 25 à 35 min'), ('Commissaire', 'Mat en trois, un mensonge.', '34 à 40 · 30 à 40 min')]),
}

MAP = {
 'paris': dict(city='Paris', asin='B0HKYJG39P', bg='#1F6BED', acc='#F4FF1E', cover='/assets/lp/cover-paris.webp', page='/paris/',
   addresses='14,400', real='/assets/lp/real-paris.webp', why='/assets/lp/why-paris.webp', twist=None,
   hook=('One city. 14,400 doors.', 'One killer.'), city_hook=('Solve a murder in Paris', 'without leaving your sofa.'),
   tags=['3 cases', '20 real arrondissements', 'About 2 hours per case', 'One solution'],
   lead='Inspector Marchetti retired to Biarritz and left you her notebook: three murders, sixteen witness statements each, and a real map of Paris. Every witness tells the truth. Cross out the city until one door is left.',
   unit='arrondissements'),
 'tokyo': dict(city='Tokyo', asin='B0HLXV6W7W', bg='#F26A4B', acc='#D9F2E3', cover='/assets/lp/cover-tokyo.webp', page='/tokyo/',
   addresses='16,560', real='/assets/lp/real-tokyo.webp', why='/assets/lp/why-tokyo.webp',
   twist=('The Yamanote twist', 'This time, the train is a witness.', 'The Yamanote loop circles the city with 30 stations. Witnesses tell you how far someone rode, clockwise or against the clock. Count the stations, cross out the wards they serve, and the loop closes in on the killer.', '/assets/lp/twist-tokyo.webp'),
   hook=('16,560 doors. One loop line.', 'One killer.'), city_hook=('The killer took', 'the Yamanote line.'),
   tags=['3 cases', '23 real wards', 'The Yamanote twist', 'One solution'],
   lead='Three case files found in an unclaimed umbrella at the Lost and Found, inspired by Japanese ghost stories. Twenty-three real wards, one loop line, and a station that is not on the map.',
   unit='wards'),
 'newyork': dict(city='New York', asin='B0HL6TNCSW', bg='#FBBA16', acc='#F7F1E1', cover='/assets/lp/cover-newyork.webp', page='/new-york/',
   addresses='17,280', real='/assets/lp/real-newyork.webp', why='/assets/lp/why-newyork.webp',
   twist=('The grid twist', 'This time, count the blocks.', 'Manhattan is cut into squares lettered A to F and numbered 1 to 22. Witnesses tell you how far they walked, up, down or across, never diagonally. Count the squares and strike out everything too near or too far.', '/assets/lp/twist-newyork.webp'),
   hook=('17,280 doors. One grid.', 'One killer.'), city_hook=('Nobody in Manhattan walks diagonally.', 'Neither did the killer.'),
   tags=['3 cases', '24 real neighborhoods', 'The grid twist', 'One solution'],
   lead='Three cases inspired by New York urban legends, pencilled into a taxi driver\'s street atlas. Twenty-four real neighborhoods, and a grid nobody walks diagonally.',
   unit='neighborhoods'),
}
MAP_SLUG = {'paris': 'murder-map-paris', 'tokyo': 'murder-map-tokyo', 'newyork': 'murder-map-new-york'}

# ------------------------------------------------------------------ CSS / JS
CSS = '''
@font-face{font-family:'Anton';src:url(/assets/fonts/Anton-Regular.woff2) format('woff2');font-display:swap}
@font-face{font-family:'Nunito';font-weight:400;src:url(/assets/fonts/Nunito-Regular.woff2) format('woff2');font-display:swap}
@font-face{font-family:'Nunito';font-weight:700;src:url(/assets/fonts/Nunito-Bold.woff2) format('woff2');font-display:swap}
@font-face{font-family:'Space Mono';font-weight:700;src:url(/assets/fonts/SpaceMono-Bold.woff2) format('woff2');font-display:swap}
:root{--bg:@BG@;--acc:@ACC@;--fg:@FG@}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:'Nunito',system-ui,sans-serif;color:#000;background:#EFE8D6;line-height:1.5;-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.d{font-family:'Anton',Impact,sans-serif;text-transform:uppercase;line-height:.98;font-weight:400;letter-spacing:.3px;margin:0}
.mono{font-family:'Space Mono',monospace;font-weight:700;letter-spacing:2.5px;text-transform:uppercase;font-size:12px}
.top{background:var(--bg);border-bottom:3px solid #000}
.top .wrap{display:flex;align-items:center;justify-content:space-between;padding-top:12px;padding-bottom:12px}
.logo{display:flex;flex-direction:column;text-decoration:none;color:var(--fg);line-height:1}
.logo .k{display:flex;align-items:center;font-family:'Anton',Impact,sans-serif;font-size:30px}
.logo .k svg{width:27px;margin:0 2px}
.logo .h{font-family:'Space Mono',monospace;font-weight:700;font-size:8px;letter-spacing:5px;margin-left:4px;margin-top:2px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--acc);color:#000;text-decoration:none;font-family:'Anton',Impact,sans-serif;text-transform:uppercase;font-size:21px;letter-spacing:.6px;padding:15px 24px;border:3px solid #000;box-shadow:6px 6px 0 #000;transition:transform .12s,box-shadow .12s;cursor:pointer}
.btn .nw{white-space:nowrap}
.btn:hover{transform:translate(-2px,-2px);box-shadow:8px 8px 0 #000}
.btn svg{width:22px;height:22px;flex:none}
.btn.sm{font-size:15px;padding:8px 14px;box-shadow:4px 4px 0 #000}
.btn.ink{background:#000;color:#fff;box-shadow:6px 6px 0 var(--acc)}
.hero{background:var(--bg);color:var(--fg);padding:34px 0 46px;border-bottom:3px solid #000;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:40px;align-items:center}
.eyebrow{display:inline-block;background:#000;color:#fff;padding:6px 10px 5px;margin-bottom:16px}
.hero .d{font-size:clamp(40px,7.4vw,76px)}
.hero .d span{display:block}
.hero .d .b{color:var(--acc);text-shadow:3px 3px 0 #000}
.hero .buy{margin-top:20px}
.hero .sub{font-size:19px;max-width:560px;margin:20px 0 16px}
.what{background:#fff;color:#000;border:3px solid #000;box-shadow:5px 5px 0 #000;padding:12px 14px;font-size:17px;line-height:1.4;max-width:560px;margin:18px 0 0;transform:rotate(-.6deg)}
.what b{font-family:'Anton',Impact,sans-serif;font-weight:400;text-transform:uppercase;letter-spacing:.4px;font-size:18px}
.tags{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 24px;padding:0;list-style:none}
.tags li{background:#fff;color:#000;border:2px solid #000;font-family:'Space Mono',monospace;font-weight:700;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;padding:6px 9px 4px}
.buy{display:flex;flex-wrap:wrap;align-items:center;gap:18px}
.price{font-family:'Anton',Impact,sans-serif;font-size:30px}
.price:empty{display:none}
.note{font-size:13px;margin-top:14px;opacity:.9}
.note a{font-weight:700}
.cover{justify-self:center;max-width:330px;width:100%;transform:rotate(3deg)}
.cover img{border:3px solid #000;box-shadow:14px 14px 0 #000}
.cover.bare img{border:0;box-shadow:none}
.sticker{position:relative}
.sticker span{position:absolute;left:-18px;bottom:34px;background:#fff;color:#000;border:3px solid #000;font-family:'Space Mono',monospace;font-weight:700;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;padding:8px 10px;transform:rotate(-8deg);box-shadow:4px 4px 0 #000;z-index:2;max-width:170px;line-height:1.3}
section.s{padding:56px 0}
section.w{background:#fff;border-top:3px solid #000;border-bottom:3px solid #000}
.s h2{font-size:clamp(32px,5vw,52px);margin:10px 0 14px}
.s .lead{font-size:18px;max-width:720px;margin:0 0 26px}
.kick{display:inline-block;border:3px solid #000;background:var(--acc);padding:5px 9px 3px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.card{background:#fff;border:3px solid #000;box-shadow:6px 6px 0 #000;padding:18px}
.card h3{font-family:'Anton',Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:23px;line-height:1.05;margin:6px 0 8px}
.card p{margin:0;font-size:15.5px}
.card .n{display:inline-flex;width:34px;height:34px;align-items:center;justify-content:center;background:var(--bg);color:var(--fg);border:3px solid #000;font-family:'Anton',Impact,sans-serif;font-size:19px}
.card.c2{background:var(--acc)}
.fig{border:3px solid #000;box-shadow:10px 10px 0 #000;background:var(--bg)}
.fig img{width:100%}
.lv .mono{font-size:11px;opacity:.8}
.lv .kings{font-size:20px;letter-spacing:2px}
.who .card .mono{color:#000;opacity:.7;font-size:11px}
.faq details{background:#fff;border:3px solid #000;margin-bottom:12px;box-shadow:4px 4px 0 #000}
.faq summary{cursor:pointer;font-weight:700;font-size:17px;padding:14px 16px;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:'+';float:right;font-family:'Anton',Impact,sans-serif;font-size:22px;line-height:1}
.faq details[open] summary:after{content:'–'}
.faq details p{margin:0;padding:0 16px 16px}
.series{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.vol{text-decoration:none;color:#000}
.vol img{border:3px solid #000;box-shadow:6px 6px 0 #000;margin-bottom:10px}
.vol b{font-family:'Anton',Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:22px;display:block}
.vol span{font-size:14px;display:block}
.vol em{font-style:normal;font-family:'Space Mono',monospace;font-weight:700;font-size:11px;letter-spacing:1px;text-transform:uppercase}
.final{background:var(--bg);color:var(--fg);text-align:center;border-top:3px solid #000}
.final h2{margin-left:auto;margin-right:auto;max-width:820px}
.final .buy{justify-content:center}
.final .price{color:var(--fg)}
footer{background:#000;color:#fff;font-size:13px;padding:22px 0 90px}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:20;background:#fff;border-top:3px solid #000;padding:10px 14px;display:flex;align-items:center;gap:12px;transform:translateY(110%);transition:transform .25s}
.bar.on{transform:none}
.bar img{width:38px;border:2px solid #000}
.bar .t{flex:1;min-width:0;line-height:1.15}
.bar .t b{font-family:'Anton',Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:17px;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.bar .t span{font-size:13px}
.bar .btn{font-size:16px;padding:10px 14px;box-shadow:4px 4px 0 #000}
@media(min-width:861px){.bar{display:none}}
@media(max-width:860px){
 .hero .wrap{grid-template-columns:1fr;gap:16px}
 .hero{padding:16px 0 34px}
 .cover{grid-row:1;max-width:142px;margin-top:0}
 .hero .sticker span{display:none}
 .hero .eyebrow{display:none}
 .top .wrap{padding-top:8px;padding-bottom:8px}
 .sticker span{font-size:9px;padding:5px 7px;left:-30px;bottom:14px;max-width:120px}
 .hero .d{font-size:clamp(32px,9.6vw,39px)}
 .hero .buy{margin-top:14px;flex-wrap:nowrap;gap:14px}.hero .buy .btn{width:auto;flex:1;padding:13px 12px;font-size:20px}.hero .price{font-size:22px;line-height:1.05;max-width:84px}
 .hero .sub{font-size:17px}
 .what{font-size:15.5px}
 .grid3,.grid4{grid-template-columns:1fr}
 .series{grid-template-columns:1fr 1fr}
 .buy .btn{width:100%}
 section.s{padding:38px 0}
}
.ck{position:fixed;left:12px;right:12px;bottom:12px;z-index:40;max-width:620px;margin:0 auto;background:#fff;color:#000;border:3px solid #000;box-shadow:6px 6px 0 #000;padding:16px 18px;font-size:14.5px;line-height:1.45}
.ck p{margin:0 0 12px}
.ck a{color:#000}
.ck .r{display:flex;gap:10px;flex-wrap:wrap}
.ck button{flex:1;min-width:130px;min-height:44px;font:700 15px 'Nunito',system-ui,sans-serif;border:3px solid #000;background:#fff;color:#000;cursor:pointer;padding:8px 12px}
.ck button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
@media(max-width:860px){.ck{left:0;right:0;bottom:0;border-width:3px 0 0;box-shadow:none;padding:9px 14px calc(9px + env(safe-area-inset-bottom));font-size:13px;line-height:1.3}.ck p{margin:0 0 7px}.ck button{padding:3px 10px;border-width:2px;font-size:14px}}
.cklink{background:none;border:0;color:inherit;font:inherit;text-decoration:underline;cursor:pointer;padding:0}
.vid .vidin{display:grid;grid-template-columns:340px 1fr;gap:48px;align-items:center}
.vidbox{position:relative;border:3px solid #000;box-shadow:10px 10px 0 #000;background:#000;transform:rotate(-1.5deg)}
.vidbox video{display:block;width:100%;height:auto;aspect-ratio:9/16}
.snd{position:absolute;left:12px;bottom:12px;background:#fff;color:#000;border:3px solid #000;font-family:'Space Mono',monospace;font-weight:700;font-size:11px;letter-spacing:1.5px;text-transform:uppercase;padding:7px 10px;cursor:pointer;box-shadow:3px 3px 0 #000}
.vpts{list-style:none;padding:0;margin:18px 0 0}
.vpts li{border-left:6px solid var(--bg);padding:4px 0 4px 14px;margin-bottom:14px;font-size:16.5px}
.vpts b{display:block;font-family:'Anton',Impact,sans-serif;font-weight:400;text-transform:uppercase;font-size:21px;letter-spacing:.3px}
.vnote{font-size:13px;opacity:.75;margin:6px 0 0}
@media(max-width:860px){.vid .vidin{grid-template-columns:1fr;gap:28px}.vidbox{max-width:300px;margin:0 auto}}
.proof{margin-top:48px}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:14px}
.stat{background:#fff;border:3px solid #000;box-shadow:5px 5px 0 #000;padding:14px 12px;text-align:center}
.stat b{display:block;font-family:'Anton',Impact,sans-serif;font-weight:400;font-size:46px;line-height:1;color:var(--bg);-webkit-text-stroke:1.5px #000}
.stat span{display:block;font-family:'Space Mono',monospace;font-weight:700;font-size:11px;letter-spacing:1.2px;text-transform:uppercase;margin-top:8px}
.badges{list-style:none;padding:0;margin:20px 0 0;display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.badges li{border:2px solid #000;background:var(--acc);padding:8px 12px 7px;font-weight:700;font-size:14px}
.badges li:before{content:'\\2713\\00a0';font-weight:700}
.badges a{text-decoration:underline}
@media(max-width:860px){.stats{grid-template-columns:1fr 1fr}.stat b{font-size:38px}.proof{margin-top:34px}}
/* Murder Mate v2 */
h2.d,.mh .d{text-wrap:balance}
html[lang=fr] .s h2.d{line-height:1.17}
.mh{background:var(--bg);color:var(--fg);border-bottom:3px solid #000}
.mh .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);min-height:min(640px,82vh)}
.mh .tx{align-self:center;justify-self:end;width:100%;max-width:560px;padding:36px 36px 36px 20px}
.mh .d,.s h2.d{line-height:1.06}
.mh .d{font-size:clamp(44px,5.6vw,80px)}
.mh .d span{display:block}.mh .d .b{color:var(--acc);text-shadow:3px 3px 0 #000}
.mh .d.long{font-size:clamp(38px,4.3vw,60px)}
.mh .wh{font-size:20px;line-height:1.35;margin:16px 0 0;max-width:500px;font-weight:700}
.mh .buy{margin:22px 0 0}
.mh .sub{font-size:17px;margin:20px 0 0;max-width:500px}
.mh .price{font-size:26px}
.mh .note{margin-top:10px}
.mh .ph{position:relative;border-left:3px solid #000;background:#000}
.mh .ph [data-show]{position:absolute;inset:0}
.mh .ph img{width:100%;height:100%;object-fit:cover}
.case{display:grid;grid-template-columns:minmax(0,440px) minmax(0,1fr);column-gap:44px}
.case .bd{grid-column:1;grid-row:1/3;align-self:center}.case .tt{align-self:end}
.bd{display:grid;grid-template-columns:repeat(8,1fr);border:3px solid #000;box-shadow:8px 8px 0 #000;aspect-ratio:1;background:#fff}
.bd i{position:relative;display:block;aspect-ratio:1}
.bd i.k{background:var(--acc)}
.bd i svg{position:absolute;inset:4%;width:92%;height:92%}
.bd i b{position:absolute;right:0;top:0;background:#000;color:#fff;font:700 11px/16px 'Space Mono',monospace;width:16px;text-align:center;z-index:2}
.bd i.on{box-shadow:inset 0 0 0 4px #D62828}
.bd i.dead svg{transform:rotate(90deg)}
.sus{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:0 0 16px}
.sus button{display:flex;align-items:center;gap:10px;min-height:52px;background:#fff;border:3px solid #000;box-shadow:4px 4px 0 #000;font:400 19px/1 'Anton',Impact,sans-serif;text-transform:uppercase;padding:8px 12px;cursor:pointer;text-align:left;color:#000}
.sus button b{background:#000;color:#fff;font:700 13px/22px 'Space Mono',monospace;width:22px;text-align:center;flex:none}
.sus button[aria-pressed=true]{background:#E9E3D3;box-shadow:none}
.sus button.ok{background:#1F9D55;color:#fff}
.sus button:focus-visible,.btn:focus-visible{outline:3px solid #000;outline-offset:3px}
.vd{min-height:52px;font-size:17px;margin:0}
.vd b{font-weight:700}
.vk{margin-top:14px}.vk p{margin:0 0 14px;font-size:17px}
.case .lead{margin-bottom:16px}
.how{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:44px;align-items:center}
.how ol{list-style:none;margin:0;padding:0;counter-reset:n}
.how li{counter-increment:n;position:relative;padding:0 0 16px 50px;font-size:16px}
.how li:before{content:counter(n);position:absolute;left:0;top:0;width:34px;height:34px;display:flex;align-items:center;justify-content:center;background:var(--bg);color:var(--fg);border:3px solid #000;font:400 18px/1 'Anton',Impact,sans-serif}
.how li b{display:block;font:400 21px/1.15 'Anton',Impact,sans-serif;text-transform:uppercase}
.band{background:var(--acc);border-top:3px solid #000;border-bottom:3px solid #000;padding:26px 0}
.band .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap}
.band .d{font-size:clamp(26px,3.6vw,40px)}
.band .btn{background:#000;color:#fff;box-shadow:none}
.lvl{list-style:none;margin:0;padding:0;border-top:3px solid #000}
.lvl li{display:grid;grid-template-columns:230px 1fr auto;gap:18px;align-items:baseline;border-bottom:3px solid #000;padding:12px 2px}
.lvl b{font:400 22px/1.1 'Anton',Impact,sans-serif;text-transform:uppercase}
.lvl .mono{font-size:11px;letter-spacing:1px}
.bks{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.bks.two{grid-template-columns:1fr 1fr;gap:36px}
.bks>div{display:flex;flex-direction:column}
.bks img{border:3px solid #000;box-shadow:6px 6px 0 #000;margin-bottom:14px;width:100%}
.bks b{font:400 23px/1.05 'Anton',Impact,sans-serif;text-transform:uppercase}
.bks p{margin:4px 0 12px;font-size:15px;flex:1}
@media(min-width:861px){.bks.two>div{display:grid;grid-template-columns:210px 1fr;grid-template-rows:auto auto auto 1fr;column-gap:26px;align-items:start}.bks.two>div>a:first-child{grid-row:1/5}.bks.two b{font-size:32px}.bks.two p{font-size:17px}.bks.two .btn{justify-self:start}}
.vid .badges{justify-content:flex-start}
.tws{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
.tws b{display:block;font:400 21px/1.15 'Anton',Impact,sans-serif;text-transform:uppercase;border-top:6px solid var(--bg);padding-top:10px;margin-bottom:6px}
.tws p{margin:0;font-size:16px}
@media(max-width:860px){
 .mh .in{display:flex;flex-direction:column;min-height:0}
 .mh .ph{order:-1;border-left:0;border-bottom:3px solid #000}
 .mh .ph [data-show]{position:static}
 .mh .ph img{height:min(var(--mh,66vw),44vh)}
 .mh .tx{max-width:none;padding:12px 16px 28px}
 .mh .d,.mh .d.long{font-size:clamp(30px,9.6vw,39px)}
 .mh .d.long{font-size:clamp(25px,7.6vw,31px)}
 .mh .wh{font-size:15.5px;line-height:1.3;margin-top:7px}
 .mh .buy{margin-top:11px;flex-wrap:nowrap;gap:12px}
 .mh .buy .btn{width:auto;flex:1;padding:11px 10px;font-size:19px;box-shadow:4px 4px 0 #000}
 .mh .price{font-size:21px;line-height:1.05;max-width:80px}
 .mh .sub{font-size:16px;margin-top:16px}
 .case,.how{grid-template-columns:1fr;gap:22px}
 .case .bd{grid-column:auto;grid-row:auto;width:100%;max-width:440px}.case .lead{margin-bottom:0}.case{gap:18px}
 .how .fig{overflow:hidden}.how .fig img{height:87vw;object-fit:cover;object-position:0 50%}
 .lvl li{grid-template-columns:1fr auto;gap:2px 10px}.lvl li span:nth-child(2){grid-row:2;grid-column:1/3;font-size:15px}
 .bks,.bks.two{grid-template-columns:1fr 1fr;gap:22px 16px}
 .bks .btn{width:100%;padding:10px 4px;gap:7px;font-size:14.5px}
 .tws{grid-template-columns:1fr;gap:18px}
 .band .btn{width:100%}
 .vidbox{max-width:250px}
}
@media(max-width:860px) and (max-height:600px){.mh .ph img{height:34vh}.mh .wh{font-size:14.5px}.cover{max-width:96px}.ck{font-size:12px}}
@media(max-width:340px){.btn,.mh .buy .btn{font-size:16px;padding-left:8px;padding-right:8px;gap:7px}.mh .price{font-size:18px}.mh .d,.mh .d.long{font-size:25px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

JS = r'''
(function(){
var Q=new URLSearchParams(location.search);
var HOSTS={us:"amazon.com",uk:"amazon.co.uk",gb:"amazon.co.uk",fr:"amazon.fr",de:"amazon.de",ca:"amazon.ca",au:"amazon.com.au",se:"amazon.se",ie:"amazon.ie",nl:"amazon.nl",be:"amazon.com.be",es:"amazon.es",it:"amazon.it",pl:"amazon.pl"};
function langHost(){
  var l=(navigator.language||"en").toLowerCase();
  if(l==="en-gb"||l==="en-ie")return "amazon.co.uk";
  if(l==="en-ca"||l==="fr-ca")return "amazon.ca";
  if(l==="en-au")return "amazon.com.au";
  var M={fr:"amazon.fr",de:"amazon.de",it:"amazon.it",es:"amazon.es",nl:"amazon.nl",sv:"amazon.se",pl:"amazon.pl"};
  return M[l.split("-")[0]]||"amazon.com";
}
var FIXED=document.body.getAttribute("data-host");
var host=FIXED||HOSTS[(Q.get("m")||"").toLowerCase()]||langHost();
var PRICES=@PRICES@;
var label=host.replace("amazon","Amazon");
/* Amazon Attribution : tags appliqués seulement au trafic venu de la pub Meta (utm_source=meta, gardé pour la session) */
var ATTR={"amazon.co.uk":{q:"maas=maas_adg_3795F67471E536320D6C6250B34ABE00_afap_abs&ref_=aa_maas&tag=maas",asins:["B0HL6LYHMQ","B0HLXFT9VK","B0HM5JGK2Y","B0HMYR86ZJ"]},"amazon.fr":{q:"maas=maas_adg_1720BA3194C9CA7E66180DC9E85BC70A_afap_abs&ref_=aa_maas&tag=maas",asins:["B0HQS48C8X","B0HQTLWZDM"]}};
var fromMeta=(Q.get("utm_source")||"").toLowerCase()==="meta";
try{if(fromMeta)sessionStorage.setItem("kh_src","meta");else fromMeta=sessionStorage.getItem("kh_src")==="meta";}catch(e){}
function attrQ(asin){var t=ATTR[host];return (fromMeta&&t&&t.asins.indexOf(asin)>-1)?"?"+t.q:"";}
document.querySelectorAll("[data-asin]").forEach(function(a){
  a.href="https://www."+host+"/dp/"+a.getAttribute("data-asin")+attrQ(a.getAttribute("data-asin"));
  a.rel="noopener";
  var mk=a.querySelector(".mk"); if(mk)mk.textContent=label;
  a.addEventListener("click",function(ev){
    var p={book:a.getAttribute("data-book")||"",market:host,variant:Q.get("v")||"default",place:a.getAttribute("data-place")||""};
    var sent=false;
    try{if(window.fbq){fbq("trackCustom","AmazonClick",p);sent=true;}}catch(e){}
    try{if(window.gtag)gtag("event","amazon_click",p);}catch(e){}
    if(sent&&!ev.ctrlKey&&!ev.metaKey&&!ev.shiftKey&&ev.button===0){ev.preventDefault();var u=a.href;setTimeout(function(){location.href=u;},250);}
  });
});
document.querySelectorAll("[data-price]").forEach(function(s){
  var t=(PRICES[s.getAttribute("data-price")]||{})[host]; s.textContent=t||"";
});
/* consent + Meta pixel */
var PID="@PIXEL@", KEY="kh_consent", ck=document.getElementById("ck");
function getC(){try{var c=JSON.parse(localStorage.getItem(KEY)||"null");if(c&&Date.now()-c.t<15552e6)return c.v;}catch(e){}return null;}
function setC(v){try{localStorage.setItem(KEY,JSON.stringify({v:v,t:Date.now()}));}catch(e){}}
function pixel(){
  if(window.fbq)return;
  !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version="2.0";n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,"script","https://connect.facebook.net/en_US/fbevents.js");
  fbq("init",PID);fbq("track","PageView");
  var be=document.querySelector("[data-book]"),bk=be?be.getAttribute("data-book"):"";
  fbq("track","ViewContent",{content_name:bk||"",content_category:"book",variant:Q.get("v")||"default",market:host});
}
function show(){if(ck)ck.hidden=false;}
function choose(v){setC(v);if(ck)ck.hidden=true;if(v==="yes")pixel();else if(window.fbq){location.reload();}}
if(ck){
  ck.querySelector("[data-ck=yes]").addEventListener("click",function(){choose("yes");});
  ck.querySelector("[data-ck=no]").addEventListener("click",function(){choose("no");});
}
document.querySelectorAll(".cklink").forEach(function(b){b.addEventListener("click",show);});
var c0=getC(); if(c0==="yes")pixel(); else if(c0===null)show();
var bar=document.querySelector(".bar"), hb=document.querySelector(".hero .btn");
if(bar&&hb&&"IntersectionObserver" in window){
  new IntersectionObserver(function(e){bar.classList.toggle("on",!e[0].isIntersecting);}).observe(hb);
}

document.querySelectorAll('.vidbox').forEach(function(b){
  var v=b.querySelector('video'), btn=b.querySelector('.snd');
  function load(){ if(!v.src){ v.src=v.getAttribute('data-src'); } var p=v.play(); if(p&&p.catch)p.catch(function(){}); }
  if('IntersectionObserver' in window){ new IntersectionObserver(function(e){ e.forEach(function(x){ if(x.isIntersecting)load(); else if(v.src)v.pause(); }); },{threshold:.35}).observe(v); } else { load(); }
  btn.addEventListener('click',function(){ load(); v.muted=!v.muted; if(!v.muted){v.currentTime=0;} btn.textContent=v.muted?btn.getAttribute('data-on'):btn.getAttribute('data-off'); });
  btn.setAttribute('data-on',btn.textContent); btn.setAttribute('data-off', document.documentElement.lang==='fr'?'Couper le son':'Mute');
});
})();
'''

# Ads that share a ?v= but not a headline: the ad number (utm_content) decides.
UTM_V = {'13': 'd', '18': 'elementary', '30': 'elementary', '28': 'matetwo', '29': 'mystery', '23': 'enquete', '26': 'enquete', '27': 'enquete', '24': 'echec', '25': 'dame', '07': 'd', '22': 'd'}
# Murder Mate pages only (JS above is shared with lp_atlas.py, which patches it by exact string)
CASE_JS = r'''
/* the little case: four suspects, one mate */
document.querySelectorAll(".case").forEach(function(c){
  var vd=c.querySelector(".vd"),vk=c.querySelector(".vk");
  c.querySelectorAll(".sus button").forEach(function(b){b.addEventListener("click",function(){
    c.querySelectorAll(".sus button").forEach(function(x){x.setAttribute("aria-pressed",x===b);});
    vd.innerHTML=b.getAttribute("data-t");
    if(b.hasAttribute("data-ok")){b.classList.add("ok");vk.hidden=false;var r=c.querySelector("[data-sq=d3]"),t=c.querySelector("[data-sq=d8]"),k=c.querySelector("[data-sq=g8]");if(!t.innerHTML){t.innerHTML=r.innerHTML;r.innerHTML="";}t.classList.add("on");k.classList.add("dead");}
  });});
});
'''

HEAD_JS = '''(function(){var q=new URLSearchParams(location.search),v=q.get("v"),u=''' + json.dumps(UTM_V, separators=(',', ':')) + '''[q.get("utm_content")];if(u&&q.get("utm_source")==="meta")v=u;if(v&&/^[a-z]+$/.test(v))document.documentElement.setAttribute("data-v",v);})();'''


def variant_css(keys):
    out = '[data-show]:not([data-show="d"]){display:none}'
    for k in keys:
        out += 'html[data-v="%s"] [data-show="d"]{display:none}html[data-v="%s"] [data-show="%s"]{display:block}' % (k, k, k)
    return out


def frsp(t):
    """French punctuation never starts a line."""
    for c in '?!:;»':
        t = t.replace(' ' + c, '\u00a0' + c)
    return t.replace('« ', '«\u00a0')


def doc(lang, title, desc, url, image, bg, acc, fg, body, variants, host='', alternates=None, preload=''):
    css = CSS.replace('@BG@', bg).replace('@ACC@', acc).replace('@FG@', fg) + variant_css(variants)
    alt = ''
    for hl, href in (alternates or []):
        alt += '<link rel="alternate" hreflang="%s" href="https://kobhouse.com%s">\n' % (hl, href)
    return '''<!doctype html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>%s</title>
<meta name="description" content="%s">
<meta property="og:type" content="product">
<meta property="og:title" content="%s">
<meta property="og:description" content="%s">
<meta property="og:image" content="https://kobhouse.com%s">
<meta property="og:url" content="https://kobhouse.com%s">
<meta name="theme-color" content="%s">
<link rel="canonical" href="https://kobhouse.com%s">
%s<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
%s
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/Anton-Regular.woff2" crossorigin>
<script>%s</script>
<style>%s</style>
</head>
<body%s>
%s
<script>%s</script>
</body>
</html>
''' % (lang, E(title), E(desc), E(title), E(desc), image, url, bg, url, alt, '' if preload == ' ' else '<link rel="preload" as="image" href="%s">' % (preload or image), HEAD_JS, css,
       (' data-host="%s"' % host) if host else '', frsp(body + consent(lang)) if lang == 'fr' else body + consent(lang), JS.replace('@PRICES@', json.dumps(PRICES, ensure_ascii=False)).replace('@PIXEL@', PIXEL_ID).replace('document.querySelector(".hero .btn")', 'document.querySelector(".hero .btn,.mh .btn")').replace('variant:Q.get("v")||"default"', 'variant:document.documentElement.getAttribute("data-v")||"default"') + CASE_JS)


def top(fg_cta, asin, book, lang):
    lab = 'Acheter' if lang == 'fr' else 'Buy'
    dom = 'amazon.fr' if lang == 'fr' else 'amazon.com'
    return '<div class="top"><div class="wrap"><a class="logo" href="/" aria-label="Kob House"><span class="k">K%sB</span><span class="h">HOUSE</span></a><a class="btn sm" data-asin="%s" data-book="%s" data-place="top" href="https://www.%s/dp/%s">%s %s</a></div></div>' % (FROG, asin, book, dom, asin, CART, lab)


def buy_btn(asin, book, place, lang, ink=False):
    lab = 'Acheter sur' if lang == 'fr' else 'Buy on'
    dom = 'amazon.fr' if lang == 'fr' else 'amazon.com'
    return '<a class="btn%s" data-asin="%s" data-book="%s" data-place="%s" href="https://www.%s/dp/%s">%s <span class="nw">%s <span class="mk">Amazon</span></span></a>' % (' ink' if ink else '', asin, book, place, dom, asin, CART, lab)


def hero(eyebrow, variants, tags, asin, book, pkey, cover, cover_alt, sticker, note, lang, bare=False, what=''):
    """variants: list of (key, line1, line2, sub); first one is the default ('d')."""
    hs = subs = ''
    for i, (k, l1, l2, sub) in enumerate(variants):
        key = 'd' if i == 0 else k
        tag = 'h1' if i == 0 else 'p'
        hs += '<div data-show="%s"><%s class="d"><span>%s</span><span class="b">%s</span></%s></div>' % (key, tag, E(l1), E(l2), tag)
        subs += '<p class="sub" data-show="%s">%s</p>' % (key, sub)
    tg = ''.join('<li>%s</li>' % E(t) for t in tags)
    return '''<section class="hero"><div class="wrap">
<div><span class="mono eyebrow">%s</span>%s
<div class="buy">%s<span class="price" data-price="%s"></span></div>%s<ul class="tags">%s</ul>
<p class="note">%s</p></div>
<div class="cover sticker%s"><span>%s</span><img src="%s" width="%s" height="%s" alt="%s" fetchpriority="high"></div>
</div></section>''' % (E(eyebrow), hs, buy_btn(asin, book, 'hero', lang), pkey, subs, tg, note, ' bare' if bare else '', E(sticker), cover, 422 if bare else 640, 572 if bare else 960, E(cover_alt))


def video_block(kind, lang, note='', addresses=''):
    """Real footage of the book (TikTok POV, cut before the 'link in bio' card). Loads only when scrolled into view."""
    src = '/assets/lp/video-%s.mp4' % kind
    poster = '/assets/lp/video-%s-poster.webp' % kind
    if lang == 'fr':
        kick, title = 'Murder Mate', 'Progressez aux échecs en menant l\'enquête.'
        pts = [('40 meurtres à résoudre', 'Du mat en un à 1800 Elo : des heures de jeu, une affaire à la fois.'), ('Pas besoin d\'échiquier', 'Chaque affaire s\'ouvre sur votre téléphone grâce à un QR code, ou se joue sur un vrai plateau.'), ('Le cadeau idéal', 'Pour le joueur d\'échecs qui a déjà tous les livres : une histoire, des suspects et un témoin qui ment.')]
        snd = 'Activer le son'
    elif kind == 'mate':
        kick, title = 'Murder Mate', 'Get better at chess while you solve murders.'
        pts = [('40 murders to solve', 'From mate in one to 1800+. Hours of play, one case at a time.'), ('No board needed', 'Every case opens on your phone with a QR code, or play it on a real set.'), ('The perfect chess gift', 'Not another tactics manual: a story, suspects and one lying witness.')]
        snd = 'Tap for sound'
    else:
        kick, title = 'Murder Map', 'One city. One killer. Your pen.'
        pts = [('3 cases, 2 hours each', 'Long, satisfying deduction, not a ten-minute puzzle.'), ('A real city map', 'Thousands of real addresses. Cross them out until one door is left.'), ('The screen-free gift', 'For puzzle lovers who finish everything too fast.')]
        snd = 'Tap for sound'
    lis = ''.join('<li><b>%s</b>%s</li>' % (E(a), E(b)) for a, b in pts)
    return ('<section class="s vid"><div class="wrap"><div class="vidin">'
            '<div class="vidbox"><video data-src="%s" poster="%s" muted loop playsinline preload="none" width="540" height="960" aria-label="%s"></video>'
            '<button type="button" class="snd">%s</button></div>'
            '<div><span class="mono kick">%s</span><h2 class="d">%s</h2><ul class="vpts">%s</ul>%s</div>'
            '</div>%s</div></section>') % (src, poster, E(title), snd, E(kick), E(title), lis, ('<p class="vnote">%s</p>' % E(note)) if note else '', proof(kind, lang, addresses))


def proof(kind, lang, addresses=''):
    """True figures and reassurance badges only. No reviews or sales counts until they are real."""
    if lang == 'fr':
        stats = [('40', 'meurtres par livre'), ('2', 'livres en français'), ('1', 'seule solution par affaire'), ('1800+', 'Elo pour les affaires les plus dures')]
        badges = ['Imprimé et livré par Amazon', 'Solutions complètes à la fin', 'Pas besoin d\'échiquier']
    elif kind == 'mate':
        stats = [('40', 'murders per book'), ('4', 'countries to investigate'), ('1', 'solution per case'), ('1800+', 'Elo for the hardest cases')]
        badges = ['Printed and shipped by Amazon', 'Full solutions at the back', 'No chessboard needed', '<a href="/murder-mate/free-case/">Try a free case first</a>']
    else:
        stats = [('3', 'murders per book'), ('2 h', 'of play per case'), (addresses, 'real addresses'), ('1', 'door left at the end')]
        badges = ['Printed and shipped by Amazon', 'Full solutions at the back', 'Just you and a pen']
    if kind == 'mate':  # the figures are already in the three points beside the video
        return '<ul class="badges">%s</ul>' % ''.join('<li>%s</li>' % (b if b.startswith('<a') else E(b)) for b in badges)
    st = ''.join('<div class="stat"><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in stats)
    bd = ''.join('<li>%s</li>' % (b if b.startswith('<a') else E(b)) for b in badges)
    return '<div class="proof"><div class="stats">%s</div><ul class="badges">%s</ul></div>' % (st, bd)


def cards(items, cls='grid3', numbered=False, extra=''):
    out = ''
    for i, it in enumerate(items):
        h, p = it[0], it[1]
        pre = '<span class="n">%d</span>' % (i + 1) if numbered else ('<span class="mono">%s</span>' % E(it[2]) if len(it) > 2 and it[2] else '')
        out += '<div class="card%s">%s<h3>%s</h3><p>%s</p></div>' % (extra, pre, E(h), E(p))
    return '<div class="%s">%s</div>' % (cls, out)


def section(inner, white=False, sid=''):
    return '<section class="s%s"%s><div class="wrap">%s</div></section>' % (' w' if white else '', (' id="%s"' % sid) if sid else '', inner)


def head2(kicker, title, lead=''):
    return '<span class="mono kick">%s</span><h2 class="d">%s</h2>%s' % (E(kicker), E(title), ('<p class="lead">%s</p>' % lead) if lead else '')


def faq(items):
    return '<div class="faq">%s</div>' % ''.join('<details><summary>%s</summary><p>%s</p></details>' % (E(q), a) for q, a in items)


def levels(lv, lang):
    out = ''
    for i, (n, d, c) in enumerate(lv):
        out += '<div class="card lv%s"><span class="kings" aria-hidden="true">%s</span><h3>%s</h3><p>%s</p><p class="mono" style="margin-top:10px">%s %s</p></div>' % (' c2' if i % 2 == 0 else '', '♚︎' * (i + 1), E(n), E(d), 'Affaires' if lang == 'fr' else 'Cases', E(c))
    return '<div class="grid4">%s</div>' % out


def bar(cover, name, sub, asin, book, lang):
    lab = 'Commander' if lang == 'fr' else 'Buy'
    dom = 'amazon.fr' if lang == 'fr' else 'amazon.com'
    return '<div class="bar" aria-hidden="false"><img src="%s" width="38" height="57" alt=""><div class="t"><b>%s</b><span>%s</span></div><a class="btn" data-asin="%s" data-book="%s" data-place="bar" href="https://www.%s/dp/%s">%s</a></div>' % (cover, E(name), sub, asin, book, dom, asin, lab)


def consent(lang):
    t, more, no, yes = {'fr': ('Acceptez-vous le pixel Meta (cookies) pour mesurer nos pubs ? Sans accord, rien n’est déposé.', 'En savoir plus', 'Refuser', 'Accepter'),
                        'en': ('May we use the Meta pixel (cookies) to measure our ads? Without consent, nothing is stored.', 'Learn more', 'Decline', 'Accept')}[lang]
    return '<div class="ck" id="ck" role="region" aria-label="Cookies" hidden><p>%s <a href="/legal.html">%s</a></p><div class="r"><button type="button" data-ck="no">%s</button><button type="button" data-ck="yes">%s</button></div></div>' % (t, more, no, yes)


def footer(lang):
    if lang == 'fr':
        return '<footer><div class="wrap"><div>© 2026 Kob House · Livres-jeux à résoudre au stylo, une seule solution.</div><div><a href="/legal.html">Mentions légales</a> · <button type="button" class="cklink">Cookies</button> · <a href="mailto:contact@kobhouse.com">contact@kobhouse.com</a></div></div></footer>'
    return '<footer><div class="wrap"><div>© 2026 Kob House · Pen-and-paper mysteries with exactly one solution.</div><div><a href="/legal.html">Legal notice</a> · <button type="button" class="cklink">Cookies</button> · <a href="mailto:contact@kobhouse.com">contact@kobhouse.com</a></div></div></footer>'


def write(path, content):
    full = os.path.join(H, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(content)
    return path

# ------------------------------------------------------------------ Murder Mate, EN and FR (v2, 23/12/2026)
# Photo of the real covers, headline of the ad, one line, button and price on the first phone screen; then a case to solve.
MM_SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><linearGradient id="gw" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".62" stop-color="#f6f6f6"/><stop offset=".63" stop-color="#dcdcdc"/><stop offset="1" stop-color="#d2d2d2"/></linearGradient><linearGradient id="gb" x1="0" x2="1"><stop offset="0" stop-color="#6b6b6b"/><stop offset=".62" stop-color="#5a5a5a"/><stop offset=".63" stop-color="#3f3f3f"/><stop offset="1" stop-color="#383838"/></linearGradient><symbol id="wP" viewBox="0 0 100 100"><g fill="url(#gw)" stroke="#3a3a3a" stroke-width="3.6" stroke-linejoin="round"><circle cx="50" cy="29" r="13"/><rect x="36" y="42" width="28" height="9" rx="4"/><path d="M39 51 C39 61 34 69 28 76 L72 76 C66 69 61 61 61 51 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g></symbol><symbol id="wR" viewBox="0 0 100 100"><g fill="url(#gw)" stroke="#3a3a3a" stroke-width="3.6" stroke-linejoin="round"><path d="M27 16 H38 V24 H45 V16 H55 V24 H62 V16 H73 V36 H27 Z"/><path d="M34 36 H66 L63 64 H37 Z"/><rect x="29" y="62" width="42" height="10" rx="3"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><path d="M33 36 H67" fill="none" stroke="#3a3a3a" stroke-width="3.2" stroke-linecap="round"/></symbol><symbol id="wB" viewBox="0 0 100 100"><g fill="url(#gw)" stroke="#3a3a3a" stroke-width="3.6" stroke-linejoin="round"><circle cx="50" cy="13" r="6"/><path d="M50 19 C33 31 31 47 37 57 H63 C69 47 67 31 50 19 Z"/><rect x="33" y="55" width="34" height="9" rx="4"/><path d="M41 64 C41 70 35 73 29 76 H71 C65 73 59 70 59 64 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><path d="M55 30 L46 43" fill="none" stroke="#3a3a3a" stroke-width="3.2" stroke-linecap="round"/><path d="M50 7 V9" fill="none" stroke="#3a3a3a" stroke-width="3.2" stroke-linecap="round"/></symbol><symbol id="wN" viewBox="0 0 100 100"><g fill="url(#gw)" stroke="#3a3a3a" stroke-width="3.6" stroke-linejoin="round"><path d="M70 76 H31 C31 64 38 57 47 51 C42 49 36 50 31 54 C25 58 19 54 21 48 C23 41 34 35 38 29 C40 23 44 19 48 15 L51 7 L58 16 C71 20 78 33 78 48 C78 60 72 68 70 76 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><circle cx="46" cy="30" r="3.2" fill="#3a3a3a"/><path d="M58 18 C68 26 72 38 71 54" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity=".7"/></symbol><symbol id="wQ" viewBox="0 0 100 100"><g fill="url(#gw)" stroke="#3a3a3a" stroke-width="3.6" stroke-linejoin="round"><circle cx="18" cy="25" r="6"/><circle cx="34" cy="16" r="6"/><circle cx="50" cy="12" r="6"/><circle cx="66" cy="16" r="6"/><circle cx="82" cy="25" r="6"/><path d="M20 29 L30 60 H70 L80 29 L66 44 L65 21 L50 42 L35 21 L34 44 Z"/><rect x="27" y="58" width="46" height="9" rx="4"/><path d="M34 67 C34 71 30 74 26 76 H74 C70 74 66 71 66 67 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g></symbol><symbol id="wK" viewBox="0 0 100 100"><g fill="url(#gw)" stroke="#3a3a3a" stroke-width="3.6" stroke-linejoin="round"><rect x="45.5" y="4" width="9" height="24" rx="2"/><rect x="39" y="9" width="22" height="9" rx="2"/><path d="M26 38 C21 22 41 20 50 33 C59 20 79 22 74 38 L67 60 H33 Z"/><rect x="28" y="58" width="44" height="9" rx="4"/><path d="M34 67 C34 71 30 74 26 76 H74 C70 74 66 71 66 67 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><path d="M50 34 V56" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity=".7"/></symbol><symbol id="bP" viewBox="0 0 100 100"><g fill="url(#gb)" stroke="#1f1f1f" stroke-width="3.6" stroke-linejoin="round"><circle cx="50" cy="29" r="13"/><rect x="36" y="42" width="28" height="9" rx="4"/><path d="M39 51 C39 61 34 69 28 76 L72 76 C66 69 61 61 61 51 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g></symbol><symbol id="bR" viewBox="0 0 100 100"><g fill="url(#gb)" stroke="#1f1f1f" stroke-width="3.6" stroke-linejoin="round"><path d="M27 16 H38 V24 H45 V16 H55 V24 H62 V16 H73 V36 H27 Z"/><path d="M34 36 H66 L63 64 H37 Z"/><rect x="29" y="62" width="42" height="10" rx="3"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><path d="M33 36 H67" fill="none" stroke="#1f1f1f" stroke-width="3.2" stroke-linecap="round"/></symbol><symbol id="bB" viewBox="0 0 100 100"><g fill="url(#gb)" stroke="#1f1f1f" stroke-width="3.6" stroke-linejoin="round"><circle cx="50" cy="13" r="6"/><path d="M50 19 C33 31 31 47 37 57 H63 C69 47 67 31 50 19 Z"/><rect x="33" y="55" width="34" height="9" rx="4"/><path d="M41 64 C41 70 35 73 29 76 H71 C65 73 59 70 59 64 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><path d="M55 30 L46 43" fill="none" stroke="#1f1f1f" stroke-width="3.2" stroke-linecap="round"/><path d="M50 7 V9" fill="none" stroke="#1f1f1f" stroke-width="3.2" stroke-linecap="round"/></symbol><symbol id="bN" viewBox="0 0 100 100"><g fill="url(#gb)" stroke="#1f1f1f" stroke-width="3.6" stroke-linejoin="round"><path d="M70 76 H31 C31 64 38 57 47 51 C42 49 36 50 31 54 C25 58 19 54 21 48 C23 41 34 35 38 29 C40 23 44 19 48 15 L51 7 L58 16 C71 20 78 33 78 48 C78 60 72 68 70 76 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><circle cx="46" cy="30" r="3.2" fill="#1f1f1f"/><path d="M58 18 C68 26 72 38 71 54" fill="none" stroke="#8c8c8c" stroke-width="3" stroke-linecap="round" opacity=".7"/></symbol><symbol id="bQ" viewBox="0 0 100 100"><g fill="url(#gb)" stroke="#1f1f1f" stroke-width="3.6" stroke-linejoin="round"><circle cx="18" cy="25" r="6"/><circle cx="34" cy="16" r="6"/><circle cx="50" cy="12" r="6"/><circle cx="66" cy="16" r="6"/><circle cx="82" cy="25" r="6"/><path d="M20 29 L30 60 H70 L80 29 L66 44 L65 21 L50 42 L35 21 L34 44 Z"/><rect x="27" y="58" width="46" height="9" rx="4"/><path d="M34 67 C34 71 30 74 26 76 H74 C70 74 66 71 66 67 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g></symbol><symbol id="bK" viewBox="0 0 100 100"><g fill="url(#gb)" stroke="#1f1f1f" stroke-width="3.6" stroke-linejoin="round"><rect x="45.5" y="4" width="9" height="24" rx="2"/><rect x="39" y="9" width="22" height="9" rx="2"/><path d="M26 38 C21 22 41 20 50 33 C59 20 79 22 74 38 L67 60 H33 Z"/><rect x="28" y="58" width="44" height="9" rx="4"/><path d="M34 67 C34 71 30 74 26 76 H74 C70 74 66 71 66 67 Z"/><rect x="21" y="75" width="58" height="14" rx="6"/></g><path d="M50 34 V56" fill="none" stroke="#8c8c8c" stroke-width="3" stroke-linecap="round" opacity=".7"/></symbol></defs></svg>'''
MM_FEN = '6k1/1Q3ppp/2r5/2n5/4N3/1B1R4/5PPP/6K1'  # new position, not in the books. Only 1.Rd8 mates (checked with python-chess).
MM_NUM = {'b7': 1, 'd3': 2, 'b3': 3, 'e4': 4}
MM_MH = {'persia': '71vw', 'uzbekistan': '70vw', 'gift': '70vw'}  # phone height of the photo, so that the whole cover shows

T_MM = {
 'en': dict(
   what='A murder mystery played on a chessboard. Find the mate, name the piece that did it.',
   note='Paperback, printed and shipped by Amazon', cover='Murder Mate: %s cover', of='The black king knocked over next to ',
   ck='Case 00', ct='The king is dead. Who did it?', cl='White moved once and it was mate. Four suspects could give check. Only one could kill. Tap a suspect.',
   sus=[('The queen', 'Not her. On the back rank the black rook steps in, and on f7 the king just walks away.', 0),
        ('The rook', '<b>Guilty.</b> Rook to d8 is mate: the king is walled in by his own pawns, and nobody can block.', 1),
        ('The bishop', 'Not him. He takes on f7 with check, and the king steps aside.', 0),
        ('The knight', 'Not him. He checks on f6, and a pawn takes him.', 0)],
   cw='Pick a suspect.', cn='That was an easy one. In the book, several suspects could have done it: the witnesses tell you who did. Then one of them starts lying.',
   more='40 more cases on Amazon', ik='Inside the book', it='Two pages, one murder.',
   steps=[('Set up the board', 'On a real set, or scan the QR code and play it on your phone.'), ('Find every mate', 'Several suspects can usually pull it off. List them all.'),
          ('Read the witnesses', 'They saw who went where. In the harder cases, one is lying.'), ('Name the killer', 'Who, where and how. One answer per case, checked by an independent solver.')],
   alt='A Murder Mate case: the board on the left page, the suspects and the witnesses on the right', band='Case 01 is waiting.',
   lk='Four levels, one book', lt='Start easy. End at 1800.', cases='Cases', fk='Questions', ft='Before you buy.', fin='The king is dead. Which piece did it?'),
 'fr': dict(
   what='Un polar qui se joue sur un échiquier. Trouvez le mat, démasquez la pièce qui a tué.',
   note='Livre broché, en français, imprimé et livré par Amazon', cover='Couverture de Murder Mate : %s', of='Le roi noir renversé à côté de ',
   ck='Affaire 00', ct='Le roi est mort. Qui l’a tué ?', cl='Les Blancs ont joué un coup, et c’était mat. Quatre suspects pouvaient donner échec. Un seul pouvait tuer. Touchez un suspect.',
   sus=[('La dame', 'Pas elle. Sur la dernière rangée, la tour noire s’interpose, et sur f7 le roi s’en va.', 0),
        ('La tour', '<b>Coupable.</b> Tour en d8, mat : le roi est enfermé par ses propres pions, et personne ne peut s’interposer.', 1),
        ('Le fou', 'Pas lui. Il prend en f7 avec échec, et le roi fait un pas de côté.', 0),
        ('Le cavalier', 'Pas lui. Il donne échec en f6, et un pion le capture.', 0)],
   cw='Choisissez un suspect.', cn='Celle-ci était facile. Dans le livre, plusieurs suspects pouvaient tuer : ce sont les témoins qui désignent le coupable. Puis l’un d’eux se met à mentir.',
   more='40 autres affaires sur Amazon', ik='Dans le livre', it='Deux pages, un meurtre.',
   steps=[('Installez la position', 'Sur un vrai échiquier, ou scannez le QR code et jouez sur votre téléphone.'), ('Trouvez tous les mats', 'Plusieurs suspects en sont souvent capables. Listez-les tous.'),
          ('Écoutez les témoins', 'Ils ont vu qui est passé où. Dans les affaires difficiles, l’un d’eux ment.'), ('Nommez le coupable', 'Qui, où et comment. Une seule réponse par affaire, vérifiée par un solveur indépendant.')],
   alt='Une affaire de Murder Mate : l’échiquier sur la page de gauche, les suspects et les témoins à droite', band='L’affaire 01 vous attend.',
   lk='Quatre niveaux, un seul livre', lt='Commencez par votre premier mat. Finissez à 1800.', cases='Affaires', fk='Questions', ft='Avant de commander.', fin='Le roi est mort. Quelle pièce a tué ?'),
}


def mm_photo(n, alt, first):
    return '<img src="/assets/lp/mm-%s.webp" srcset="/assets/lp/mm-%s-sm.webp 760w, /assets/lp/mm-%s.webp 1100w" sizes="(max-width:860px) 100vw, 50vw" width="1100" height="1100" alt="%s"%s style="--mh:%s">' % (n, n, n, E(alt), ' fetchpriority="high"' if first else ' loading="lazy"', MM_MH.get(n, '66vw'))


def mm_hero(L, variants, asin, book, pkey, note=''):
    """variants: (key, line 1, line 2, longer text, photo, alt). The first one is the default."""
    t, h, sb, ph = T_MM[L], '', '', ''
    seen = {}
    for i, (k, l1, l2, sub, im, alt) in enumerate(variants):
        key, tag = ('d', 'h1') if i == 0 else (k, 'p')
        h += '<div data-show="%s"><%s class="d%s"><span>%s</span><span class="b">%s</span></%s></div>' % (key, tag, ' long' if max(len(l1), len(l2)) > 19 else '', E(l1), E(l2), tag)
        sb += '<p class="sub" data-show="%s">%s</p>' % (key, E(sub))
        ph += '<div data-show="%s">%s</div>' % (key, mm_photo(im, alt, i == 0))
    return ('<section class="mh"><div class="in"><div class="tx">%s<p class="wh">%s</p><div class="buy">%s<span class="price" data-price="%s"></span></div><p class="note">%s</p>%s</div><div class="ph">%s</div></div></section>'
            % (h, E(t['what']), buy_btn(asin, book, 'hero', L), pkey, note or t['note'], sb, ph))


def mm_case(L, asin, book):
    t, cells = T_MM[L], ''
    for r, row in enumerate(MM_FEN.split('/')):
        f = 0
        for ch in row:
            if ch.isdigit():
                for _ in range(int(ch)):
                    cells += '<i%s data-sq="%s%d"></i>' % (' class="k"' if (r + f) % 2 else '', 'abcdefgh'[f], 8 - r); f += 1
            else:
                sq = '%s%d' % ('abcdefgh'[f], 8 - r)
                cells += '<i%s data-sq="%s">%s<svg viewBox="0 0 100 100"><use href="#%s%s"/></svg></i>' % (' class="k"' if (r + f) % 2 else '', sq, ('<b>%d</b>' % MM_NUM[sq]) if sq in MM_NUM else '', 'w' if ch.isupper() else 'b', ch.upper()); f += 1
    bs = ''.join('<button type="button" aria-pressed="false" data-t="%s"%s><b>%d</b>%s</button>' % (E(x), ' data-ok' if ok else '', i + 1, E(n)) for i, (n, x, ok) in enumerate(t['sus']))
    dom = 'amazon.fr' if L == 'fr' else 'amazon.com'
    return section(MM_SPRITE + '<div class="case"><div class="tt"><span class="mono kick">%s</span><h2 class="d">%s</h2><p class="lead">%s</p></div><div class="bd" role="img" aria-label="%s">%s</div><div class="qa"><div class="sus">%s</div><p class="vd" aria-live="polite">%s</p><div class="vk" hidden><p>%s</p><a class="btn" data-asin="%s" data-book="%s" data-place="case" href="https://www.%s/dp/%s">%s %s</a></div></div></div>'
                   % (E(t['ck']), E(t['ct']), E(t['cl']), 'Blancs : roi g1, dame b7, tour d3, fou b3, cavalier e4, pions f2 g2 h2. Noirs : roi g8, tour c6, cavalier c5, pions f7 g7 h7.' if L == 'fr' else 'White: king g1, queen b7, rook d3, bishop b3, knight e4, pawns f2 g2 h2. Black: king g8, rook c6, knight c5, pawns f7 g7 h7.',
                      cells, bs, E(t['cw']), E(t['cn']), asin, book, dom, asin, CART, E(t['more'])), white=True, sid='case')


def mm_inside(L, img, asin, book):
    t = T_MM[L]
    w, h = (970, 600) if L == 'fr' else (1400, 866)
    lis = ''.join('<li><b>%s</b>%s</li>' % (E(a), E(b)) for a, b in t['steps'])
    return (section(head2(t['ik'], t['it']) + '<div class="how"><div class="fig"><img src="%s" width="%d" height="%d" alt="%s" loading="lazy"></div><ol>%s</ol></div>' % (img, w, h, E(t['alt']), lis), white=True)
            + '<div class="band"><div class="wrap"><p class="d">%s</p>%s</div></div>' % (E(t['band']), buy_btn(asin, book, 'mid', L)))


def mm_levels(L, lv):
    t = T_MM[L]
    return section(head2(t['lk'], t['lt']) + '<ul class="lvl">%s</ul>' % ''.join('<li><b>%s</b><span>%s</span><span class="mono">%s %s</span></li>' % (E(n), E(d), t['cases'], E(c)) for n, d, c in lv))


def mm_twist(b, kick):
    tw = b['twist']
    return section(head2(kick, tw[1], E(b['blurb'])) + '<div class="tws">%s</div>' % ''.join('<div><b>%s</b><p>%s</p></div>' % (E(a), E(p)) for a, p in tw[2]), white=True)


def mm_books(L, keys):
    D, out = (MATE_FR if L == 'fr' else MATE), ''
    for k in keys:
        b = D[k]
        url = ('/fr/go/murder-mate-%s/' if L == 'fr' else '/go/murder-mate-%s/') % k
        out += '<div><a href="%s"><img src="%s" width="640" height="960" alt="%s" loading="lazy"></a><b>%s</b><p>%s<br>%s</p><a class="btn sm" data-asin="%s" data-book="%s%s" data-place="series" href="https://www.%s/dp/%s">%s %s</a></div>' % (
            url, b.get('flat', b['cover']), E(T_MM[L]['cover'] % b['name']), E(b['name']), E(b['setting']), E(b['rule']), b['asin'], 'mate-fr-' if L == 'fr' else 'mate-', k, 'amazon.fr' if L == 'fr' else 'amazon.com', b['asin'], CART, 'Commander' if L == 'fr' else 'Buy')
    return '<div class="bks%s">%s</div>' % (' two' if L == 'fr' else '', out)


def mm_final(L, line, lead, asin, book, pkey):
    return '<section class="s final"><div class="wrap"><h2 class="d" style="font-size:clamp(34px,6vw,60px)">%s</h2><p class="lead" style="margin:14px auto 26px">%s</p><div class="buy">%s<span class="price" data-price="%s"></span></div></div></section>' % (E(line), E(lead), buy_btn(asin, book, 'final', L, ink=True), pkey)


def mm_faq(L, items):
    f = faq(items).replace('<details>', '<details open>', 1)
    return section(head2(T_MM[L]['fk'], T_MM[L]['ft']) + f)


FAQ_EN = [('How good at chess do I need to be?', 'You only need to know how the pieces move. Cases 01 to 08 are mate in one. The last cases are built for players around 1800 and above, so the book lasts.'),
          ('Do I need a chessboard?', 'No. Every case has a printed diagram and a QR code that opens the position on your phone, ready to play, with no engine to spoil it. A real board is more fun.'),
          ('Is it a good gift?', 'It is made for it: a chess gift that is not another tactics manual, with a story and forty murders. It ships from Amazon like any other book.'),
          ('What if I get stuck?', 'Full solutions at the back, with the reasoning: who could mate, which witness rules them out, and who the liar was.'),
          ('Do I need to read the series in order?', 'No. Each book stands alone and adds its own chess rule to the crime. India is the classic one if you want to start at the start. The USA is the hardest.')]
FAQ_FR = [('Faut-il bien jouer aux échecs ?', 'Il suffit de connaître la marche des pièces. Les affaires 01 à 08 sont des mats en un. Les dernières visent les joueurs autour de 1800 Elo et plus : le livre dure.'),
          ('Le livre est-il en français ?', 'Oui, entièrement, avec la notation française (R, D, T, F, C). Les pages ouvertes par les QR codes sont en français aussi.'),
          ('Faut-il un échiquier ?', 'Non. Chaque affaire a son diagramme imprimé et un QR code qui ouvre la position sur votre téléphone, prête à jouer, sans moteur pour gâcher le plaisir. Un vrai échiquier, c’est encore mieux.'),
          ('C’est une bonne idée de cadeau ?', 'C’est fait pour : un cadeau d’échecs avec une histoire et quarante meurtres, pas un énième recueil d’exercices. Il est livré par Amazon comme n’importe quel livre.'),
          ('Et si je bloque ?', 'Toutes les solutions sont à la fin, avec le raisonnement : qui pouvait mater, quel témoin l’innocente, et qui mentait.'),
          ('Faut-il lire les livres dans l’ordre ?', 'Non. Chaque livre se lit seul et ajoute sa propre règle d’échecs au crime. L’Inde reprend les règles classiques.')]
FREE_EN = 'Paperback, printed and shipped by Amazon. <a href="/murder-mate/free-case/">Try a full case free</a>'
VNOTE_FR = 'Vidéo tournée avec l’édition anglaise : l’édition française a la même mise en page, entièrement en français.'
for _k in MATE_FR:
    MATE_FR[_k]['flat'] = '/assets/lp/cover-%s-fr-flat.webp' % _k


def mate_page(key):
    b = MATE[key]
    book, slug = 'mate-' + key, '/go/murder-mate-%s/' % key
    al = T_MM['en']['of'] + 'Murder Mate: ' + b['name']
    g = ('gift', 'Murder Mate: India, just unwrapped') if key == 'india' else (key, al)
    vs = [('d', 'The Cluedo', 'of chess.', '%s: 40 cases, from mate in one to 1800+. If you know how the pieces move, you can solve the first one tonight.' % b['setting'], key, al),
          ('chess', 'It’s not a blunder.', 'It’s murder.', 'Forty cases built on real chess positions, from mate in one to 1800+.', key, al),
          ('gift', 'The gift for the chess player', 'who has everything.', 'Forty cases, from mate in one to 1800+. No board needed: every case opens on the phone with a QR code.') + g,
          ('mystery', 'Check. Mate.', 'Murder.', 'If you know how the pieces move, you can solve the first case tonight. Then the witnesses start lying, and it gets hard.', key, al)]
    body = top('', b['asin'], book, 'en') + mm_hero('en', vs, b['asin'], book, 'mate', FREE_EN)
    body += mm_case('en', b['asin'], book) + video_block('mate', 'en') + mm_inside('en', b['anatomy'], b['asin'], book)
    body += mm_levels('en', b['levels']) + mm_twist(b, b['setting'])
    body += mm_faq('en', FAQ_EN + ([('Is there an ebook?', 'Yes, a Kindle edition exists too. The paperback is better: you can write your verdict on the page.')] if b.get('kindle') else []))
    body += section(head2('The series', 'One country per book. One chess rule per crime.', 'Each book stands alone.') + mm_books('en', MATE), white=True)
    body += mm_final('en', ' '.join(b['hook']), '40 cases, full solutions, paperback.', b['asin'], book, 'mate')
    body += footer('en') + bar(b['cover'], 'Murder Mate: ' + b['name'], '<span data-price="mate"></span> Paperback', b['asin'], book, 'en')
    alts = [x for fk, fb in MATE_FR.items() if fb['en'] == key for x in (('en', slug), ('fr', '/fr/go/murder-mate-%s/' % fk))]
    return write(slug, doc('en', 'Murder Mate: %s · Chess murder mysteries · Kob House' % b['name'],
                           'Murder Mate: %s. 40 chess murder mysteries: find every mate, then let the witnesses name the killer. From mate in one to 1800+. Paperback on Amazon.' % b['name'],
                           slug, b['cover'], b['bg'], b['acc'], '#fff', body, ['chess', 'gift', 'mystery'], alternates=alts, preload=' '))


def mate_series():
    slug, f = '/go/murder-mate/', MATE['india']
    al = 'The four Murder Mate books on a detective’s desk, a black king knocked over in front'
    vs = [('d', 'The Cluedo', 'of chess.', 'Four books, 160 cases, from mate in one to 1800+. Each book stands alone.', 'four', al),
          ('mystery', 'Check. Mate.', 'Murder.', 'Four books, 160 cases. If you know how the pieces move, you can solve the first one tonight. Then it gets hard.', 'four', al),
          ('gift', 'The gift for the chess player', 'who has everything.', 'From mate in one to 1800+. No board needed: every case opens on the phone with a QR code.', 'gift', 'Murder Mate: India, just unwrapped'),
          ('chess', 'It’s not a blunder.', 'It’s murder.', 'Four books, 160 cases built on real chess positions, four levels in each. Start anywhere.', 'four', al),
          ('elementary', 'Elementary,', 'my dear Bishop.', 'Four books, 160 cases. If you know how the pieces move, you can solve the first one tonight.', 'four', al),
          ('matetwo', 'Mate in 2.', 'Killer in 3.', 'Four books, 160 cases, from mate in one to 1800+. Each book stands alone.', 'four', al),
          ('defi', '40 murders.', 'Can you solve them all?', 'Forty cases per book, from mate in one to 1800+. Each book stands alone.', 'four', al),
          ('soir', 'Tonight’s case:', 'the king is dead.', 'If you know how the pieces move, you can solve the first case tonight.', 'four', al)]
    body = top('', f['asin'], 'mate-india', 'en') + mm_hero('en', vs, f['asin'], 'mate-india', 'mate', FREE_EN)
    body += mm_case('en', f['asin'], 'mate-india') + video_block('mate', 'en')
    body += section(head2('The four books', 'Pick a country. Each adds one chess rule.', 'New here? Start with India, the classic rules. The USA is the hardest.') + mm_books('en', MATE))
    body += mm_inside('en', f['anatomy'], f['asin'], 'mate-india') + mm_faq('en', FAQ_EN)
    body += mm_final('en', T_MM['en']['fin'], 'Start with India, then pick your next country.', f['asin'], 'mate-india', 'mate')
    body += footer('en') + bar(f['cover'], 'Murder Mate: India', '<span data-price="mate"></span> Start here', f['asin'], 'mate-india', 'en')
    return write(slug, doc('en', 'Murder Mate · Chess murder mysteries · Kob House',
                           'Murder Mate: chess murder mysteries in India, Uzbekistan, Persia and the USA. 40 cases per book, from mate in one to 1800+. Paperbacks on Amazon.',
                           slug, f['cover'], f['bg'], f['acc'], '#fff', body, [v[0] for v in vs[1:]], alternates=[('en', slug), ('fr', '/fr/go/murder-mate/')], preload=' '))


def mate_fr_page(key):
    b = MATE_FR[key]
    book, slug = 'mate-fr-' + key, '/fr/go/murder-mate-%s/' % key
    al = T_MM['fr']['of'] + 'Murder Mate : ' + b['name']
    g = ('cadeau', 'Murder Mate : Inde, tout juste déballé') if key == 'inde' else (key, al)
    vs = [('d', 'Le Cluedo', 'des échecs.', '%s : 40 affaires, du mat en un à 1800 Elo. Si vous connaissez la marche des pièces, vous résolvez la première ce soir.' % b['setting'], key, al),
          ('enquete', 'Le roi est mort.', 'Qui l’a tué ?', 'Si vous connaissez la marche des pièces, vous résolvez la première affaire ce soir. Ensuite les témoins se mettent à mentir, et ça se corse.', key, al),
          ('cadeau', 'Le cadeau pour le joueur', 'qui a déjà tous les livres.', '40 affaires criminelles qui se résolvent aux échecs, du mat en un à 1800 Elo. Pas besoin d’échiquier : chaque affaire s’ouvre sur le téléphone.') + g,
          ('chess', 'Ce n’est pas une gaffe.', 'C’est un meurtre.', 'Quarante affaires bâties sur de vraies positions d’échecs, du mat en un à 1800 Elo.', key, al)]
    body = top('', b['asin'], book, 'fr') + mm_hero('fr', vs, b['asin'], book, 'matefr')
    body += mm_case('fr', b['asin'], book) + video_block('mate', 'fr', VNOTE_FR) + mm_inside('fr', b['anatomy'], b['asin'], book)
    body += mm_levels('fr', b['levels']) + mm_twist(b, b['setting']) + mm_faq('fr', FAQ_FR)
    body += section(head2('En français', 'Un pays par livre. Une règle d’échecs par crime.', 'Chaque livre se lit seul.') + mm_books('fr', MATE_FR), white=True)
    body += mm_final('fr', ' '.join(b['hook']), '40 affaires, toutes les solutions, livre broché.', b['asin'], book, 'matefr')
    body += footer('fr') + bar(b['flat'], 'Murder Mate : ' + b['name'], '<span data-price="matefr"></span>', b['asin'], book, 'fr')
    return write(slug, doc('fr', 'Murder Mate : %s · Enquêtes criminelles aux échecs · Kob House' % b['name'],
                           'Murder Mate : %s. 40 enquêtes criminelles aux échecs : trouvez le mat, démasquez le coupable. Du mat en un à 1800 Elo. Livre broché en français sur Amazon.fr.' % b['name'],
                           slug, b['cover'], b['bg'], b['acc'], '#fff', body, ['enquete', 'cadeau', 'chess'], host='amazon.fr', alternates=[('fr', slug), ('en', '/go/murder-mate-%s/' % b['en'])], preload=' '))


def mate_fr_series():
    slug, f = '/fr/go/murder-mate/', MATE_FR['inde']
    al = 'Les deux Murder Mate en français dans un salon parisien, le roi noir renversé sur l’échiquier'
    s0 = 'Deux livres en français, 80 affaires, du mat en un à 1800 Elo. Chaque livre se lit seul.'
    vs = [('d', 'Le Cluedo', 'des échecs.', s0, 'frduo', al),
          ('enquete', 'Le roi est mort.', 'Qui l’a tué ?', 'Deux livres en français, 80 affaires. Si vous connaissez la marche des pièces, vous résolvez la première ce soir. Ensuite, ça se corse.', 'frduo', al),
          ('cadeau', 'Le cadeau pour le joueur', 'qui a déjà tous les livres.', 'Du mat en un à 1800 Elo. Pas besoin d’échiquier : chaque affaire s’ouvre sur le téléphone.', 'cadeau', 'Murder Mate : Inde, tout juste déballé'),
          ('echec', 'Échec', 'et meurtre.', s0, 'frduo', al),
          ('dame', 'La dame a un alibi.', 'Le cavalier, non.', s0, 'frduo', al),
          ('defi', '40 meurtres.', 'À vous de jouer.', '40 affaires par livre, du mat en un à 1800 Elo.', 'frduo', al),
          ('soir', 'Ce soir, pas de série.', 'Une enquête.', 'Si vous connaissez la marche des pièces, vous résolvez la première affaire ce soir.', 'frduo', al)]
    body = top('', f['asin'], 'mate-fr-inde', 'fr') + mm_hero('fr', vs, f['asin'], 'mate-fr-inde', 'matefr')
    body += mm_case('fr', f['asin'], 'mate-fr-inde') + video_block('mate', 'fr', VNOTE_FR)
    body += section(head2('Les deux livres', 'Choisissez votre pays.', 'Pour commencer : l’Inde, avec les règles classiques. En Ouzbékistan, un pion imposteur se cache parmi les gardes.') + mm_books('fr', MATE_FR))
    body += mm_inside('fr', f['anatomy'], f['asin'], 'mate-fr-inde') + mm_faq('fr', FAQ_FR)
    body += mm_final('fr', T_MM['fr']['fin'], 'Commencez par l’Inde, puis passez à l’Ouzbékistan.', f['asin'], 'mate-fr-inde', 'matefr')
    body += footer('fr') + bar(f['flat'], 'Murder Mate : Inde', '<span data-price="matefr"></span>', f['asin'], 'mate-fr-inde', 'fr')
    return write(slug, doc('fr', 'Murder Mate · Enquêtes criminelles aux échecs · Kob House',
                           'Murder Mate : enquêtes criminelles aux échecs, en français. Inde et Ouzbékistan, 40 affaires chacun, du mat en un à 1800 Elo. Livres brochés sur Amazon.fr.',
                           slug, f['cover'], f['bg'], f['acc'], '#fff', body, [v[0] for v in vs[1:]], host='amazon.fr', alternates=[('fr', slug), ('en', '/go/murder-mate/')], preload=' '))


# ------------------------------------------------------------------ Murder Map EN
MAP_STEPS = [('Read the statement', 'Every witness gives you one fact. None of them lies. Each fact rules out part of the city.'),
             ('Strike out districts', 'Hatch the districts the clue eliminates on the printed map. Each case has its own map, so you can write all over it.'),
             ('Strike out streets', 'Six real streets per district. Cross out the ones that no longer fit.'),
             ('Cross out the doors', 'Numbers 1 to 120 on every street. Keep going until a single door survives, then check the verification code.')]
WHY = [('Calm is a method', 'A clear task, a simple gesture, progress you can see. Cross out the city one line at a time and let the rest of the day wait.', 'Calm'),
       ('Two hours, no screen', 'Paper, pen, sixteen statements. Nothing to swipe, nothing to check, nothing to charge.', 'Focus'),
       ('You earn the ending', 'Every hatched district is work you did. When one door is left, the code at the back confirms it.', 'Finish'),
       ('Hard, never unfair', 'Every witness tells the truth. Every case has exactly one solution, checked by an independent solver before printing.', 'Fair')]
CASES = {
 'paris': [('The Sourdough Martyr', 'A baker with a six-month waiting list, found on a Sunday morning. The bread came out. He did not.'),
           ('The Influencer Who Fell Off the Map', '2.3 million followers, one beige apartment, and a Monday with no post.'),
           ('Last Round at the Wine Bar', 'A founder, a natural wine bar, 140 guests and one missing host.')],
 'tokyo': [('The Lantern Bride', 'A lantern maker with a husband, a debt and a jar of face cream. The lanterns went out. So did she.'),
           ('Am I Pretty?', 'A cosmetic surgeon, a woman in a surgical mask, a paper bag of candy on his desk.'),
           ('Platform 31', 'A night track inspector who swore the loop has a thirty-first station, and went to get off there.')],
 'newyork': [('The Alligator King', 'A sewer inspector who swore there was something under Manhattan, and finally had it on film.'),
             ('The Weeping Woman', 'A night nurse who laughed at the legend, until the crying started under her window.'),
             ('The Penny', 'A coin dealer found under a tower, a 1943 copper penny closed in his fist.')],
}


def map_page(key):
    b = MAP[key]
    book = 'map-' + key
    slug = '/go/%s/' % MAP_SLUG[key]
    variants = [('d', b['hook'][0], b['hook'][1], E(b['lead'])),
                ('slow', 'Two hours where', 'your phone doesn\'t exist.', 'One pen, one real map of %s, one murder. About two hours per case, every witness tells the truth, and exactly one door is left at the end.' % b['city']),
                ('gift', 'For the friend who finishes', 'every puzzle book in a weekend.', 'Three murder cases on a real map of %s, about two hours each. Hard, never unfair, exactly one solution. Paperback, printed and shipped by Amazon.' % b['city']),
                ('city', b['city_hook'][0], b['city_hook'][1], 'A deduction puzzle book for adults: three murder cases, %s real addresses, one killer. No knowledge of %s needed, just a pen.' % (b['addresses'], b['city']))]
    others = [k for k in MAP if k != key]
    series = ''.join('<a class="vol" href="/go/%s/"><img src="%s" width="640" height="960" alt="Murder Map: %s cover" loading="lazy"><b>%s</b><span>%s addresses</span><em>%s</em></a>' % (MAP_SLUG[k], MAP[k]['cover'], MAP[k]['city'], MAP[k]['city'], MAP[k]['addresses'], E(MAP[k]['twist'][0] if MAP[k]['twist'] else 'The original')) for k in others)
    body = top('', b['asin'], book, 'en')
    body += hero('Murder Map · %s · deduction puzzle book' % b['city'], variants, b['tags'], b['asin'], book, 'map', b['cover'],
                 'Murder Map: %s cover' % b['city'], 'About 2 hours per case', 'Paperback · printed and shipped by Amazon · no knowledge of %s needed' % b['city'], 'en')
    body += video_block('map', 'en', '' if key == 'paris' else 'Filmed with Murder Map: Paris. Every city works the same way.', b['addresses'])
    body += section(head2('How it works', 'Read. Hatch. Cross out. One door is left.', 'You will know the rules in two minutes. You will need about two hours per case.') + cards(MAP_STEPS, 'grid4', numbered=True), white=True)
    body += section(head2('The real city', 'The real %s, door by door.' % b['city']) + '<div class="fig"><img src="%s" width="1400" height="866" alt="The real map of %s used in the book" loading="lazy"></div>' % (b['real'], b['city']))
    if b['twist']:
        t = b['twist']
        body += section(head2(t[0], t[1], E(t[2])) + '<div class="fig"><img src="%s" width="1400" height="866" alt="%s" loading="lazy"></div>' % (t[3], E(t[0])), white=True)
    body += section(head2('The slow puzzle', 'Not a ten-minute puzzle. Two hours of one thing.') + cards(WHY, 'grid4'), white=not b['twist'])
    body += section(head2('Three cases', 'Three crime scenes. One killer each.') + cards([(h, p, 'Case %d · about 2 hours' % (i + 1)) for i, (h, p) in enumerate(CASES[key])], 'grid3', extra=' c2'), white=bool(b['twist']))
    who = [('Puzzle and Murdle fans', 'For people who finish logic puzzles too fast and want one long, satisfying case instead.', 'For'),
           ('Screen-free evenings', 'A rainy Sunday, a long flight, a quiet evening. One pen, one city, one thing on your mind.', 'For'),
           ('A gift for %s lovers' % b['city'], 'For the friend who has been to %s, dreams of going, or never stops talking about it.' % b['city'], 'For')]
    body += section(head2('Who it is for', 'Made for slow evenings.') + cards(who, 'grid3'), white=not b['twist'])
    fq = [('Do I need to know %s?' % b['city'], 'No. Everything you need is printed on the page: the map, the streets, the numbers and the clues.'),
          ('How hard is it?', 'Hard, never unfair. About two hours per case, every witness tells the truth, and each case has exactly one solution, checked by an independent solver.'),
          ('What do I need?', 'A pen. Each case has its own printed map and grids, so you can mark the book up freely.'),
          ('Do I need to read the series in order?', 'No. Paris, Tokyo and New York each stand alone. Tokyo and New York add a twist to the method.'),
          ('Is it a good gift?', 'Yes: three evenings of play for one book, for anyone who likes mysteries, logic puzzles or the city on the cover.')]
    body += section(head2('Questions', 'Before you buy.') + faq(fq), white=bool(b['twist']))
    body += section(head2('The series', 'One city per book. One killer per case.') + '<div class="series">%s</div>' % series, white=not b['twist'])
    body += '<section class="s final"><div class="wrap"><h2 class="d" style="font-size:clamp(34px,6vw,60px)">%s %s</h2><p class="lead" style="margin:14px auto 26px">3 cases · about 2 hours each · one solution</p><div class="buy">%s<span class="price" data-price="map"></span></div></div></section>' % (E(b['hook'][0]), E(b['hook'][1]), buy_btn(b['asin'], book, 'final', 'en', ink=True))
    body += footer('en') + bar(b['cover'], 'Murder Map: ' + b['city'], '<span data-price="map"></span> · Paperback', b['asin'], book, 'en')
    fg = '#000' if key in ('newyork', 'tokyo') else '#fff'
    return write(slug, doc('en', 'Murder Map: %s · Deduction puzzle book · Kob House' % b['city'],
                           'Murder Map: %s. A deduction puzzle book for adults: 3 murder cases on a real map, %s addresses, one killer to find. About 2 hours per case. Paperback on Amazon.' % (b['city'], b['addresses']),
                           slug, b['cover'], b['bg'], b['acc'] if key != 'newyork' else '#fff', fg, body, ['slow', 'gift', 'city']))


if __name__ == '__main__':
    done = [mate_page(k) for k in MATE] + [mate_series()] + [mate_fr_page(k) for k in MATE_FR] + [mate_fr_series()] + [map_page(k) for k in MAP]
    import lp_atlas  # The Opening Atlas has its own look: see lp_atlas.py
    done += lp_atlas.build(globals())
    print('\n'.join(done))
