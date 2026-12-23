# -*- coding: utf-8 -*-
"""Kob House landing pages for paid social (Meta). Run: python3 build_lp.py

One page per book, English under /go/, French under /fr/go/ (only the books that exist in French).
Pages are noindex: they exist for ad traffic, the catalogue pages stay the SEO pages.

URL parameters, to match the ad the visitor clicked:
  ?v=gift | chess | mystery          Murder Mate hero variants (default: the book's own hook)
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
.hero .sub{font-size:19px;max-width:560px;margin:18px 0 16px}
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
 .hero .wrap{grid-template-columns:1fr;gap:26px}
 .hero{padding:22px 0 38px}
 .cover{grid-row:1;max-width:165px;margin-top:4px}
 .sticker span{font-size:9px;padding:5px 7px;left:-30px;bottom:14px;max-width:120px}
 .hero .d{font-size:41px}
 .hero .sub{font-size:17px}
 .what{font-size:15.5px}
 .grid3,.grid4{grid-template-columns:1fr}
 .series{grid-template-columns:1fr 1fr}
 .buy .btn{width:100%}
 section.s{padding:44px 0}
}
.ck{position:fixed;left:12px;right:12px;bottom:12px;z-index:40;max-width:620px;margin:0 auto;background:#fff;color:#000;border:3px solid #000;box-shadow:6px 6px 0 #000;padding:16px 18px;font-size:14.5px;line-height:1.45}
.ck p{margin:0 0 12px}
.ck a{color:#000}
.ck .r{display:flex;gap:10px;flex-wrap:wrap}
.ck button{flex:1;min-width:130px;min-height:44px;font:700 15px 'Nunito',system-ui,sans-serif;border:3px solid #000;background:#fff;color:#000;cursor:pointer;padding:8px 12px}
.ck button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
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

HEAD_JS = '''(function(){var v=new URLSearchParams(location.search).get("v");if(v&&/^[a-z]+$/.test(v))document.documentElement.setAttribute("data-v",v);})();'''


def variant_css(keys):
    out = '[data-show]:not([data-show="d"]){display:none}'
    for k in keys:
        out += 'html[data-v="%s"] [data-show="d"]{display:none}html[data-v="%s"] [data-show="%s"]{display:block}' % (k, k, k)
    return out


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
<link rel="preload" as="image" href="%s">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/Anton-Regular.woff2" crossorigin>
<script>%s</script>
<style>%s</style>
</head>
<body%s>
%s
<script>%s</script>
</body>
</html>
''' % (lang, E(title), E(desc), E(title), E(desc), image, url, bg, url, alt, preload or image, HEAD_JS, css,
       (' data-host="%s"' % host) if host else '', body + consent(lang), JS.replace('@PRICES@', json.dumps(PRICES, ensure_ascii=False)).replace('@PIXEL@', PIXEL_ID))


def top(fg_cta, asin, book, lang):
    lab = 'Acheter' if lang == 'fr' else 'Buy'
    dom = 'amazon.fr' if lang == 'fr' else 'amazon.com'
    return '<div class="top"><div class="wrap"><a class="logo" href="/" aria-label="Kob House"><span class="k">K%sB</span><span class="h">HOUSE</span></a><a class="btn sm" data-asin="%s" data-book="%s" data-place="top" href="https://www.%s/dp/%s">%s %s</a></div></div>' % (FROG, asin, book, dom, asin, CART, lab)


def buy_btn(asin, book, place, lang, ink=False):
    lab = 'Commander sur' if lang == 'fr' else 'Buy on'
    dom = 'amazon.fr' if lang == 'fr' else 'amazon.com'
    return '<a class="btn%s" data-asin="%s" data-book="%s" data-place="%s" href="https://www.%s/dp/%s">%s %s <span class="mk">Amazon</span></a>' % (' ink' if ink else '', asin, book, place, dom, asin, CART, lab)


def hero(eyebrow, variants, tags, asin, book, pkey, cover, cover_alt, sticker, note, lang, bare=False, what=''):
    """variants: list of (key, line1, line2, sub); first one is the default ('d')."""
    hs = ''
    for i, (k, l1, l2, sub) in enumerate(variants):
        key = 'd' if i == 0 else k
        tag = 'h1' if i == 0 else 'p'
        hs += '<div data-show="%s"><%s class="d"><span>%s</span><span class="b">%s</span></%s>%s<p class="sub">%s</p></div>' % (key, tag, E(l1), E(l2), tag, ('<p class="what">%s</p>' % what) if what else '', sub)
    tg = ''.join('<li>%s</li>' % E(t) for t in tags)
    return '''<section class="hero"><div class="wrap">
<div><span class="mono eyebrow">%s</span>%s%s<ul class="tags">%s</ul>
<div class="buy">%s<span class="price" data-price="%s"></span></div>
<p class="note">%s</p></div>
<div class="cover sticker%s"><span>%s</span><img src="%s" width="%s" height="%s" alt="%s" fetchpriority="high"></div>
</div></section>''' % (E(eyebrow), hs, '', tg, buy_btn(asin, book, 'hero', lang), pkey, note, ' bare' if bare else '', E(sticker), cover, 422 if bare else 640, 572 if bare else 960, E(cover_alt))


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
    if lang == 'fr':
        return ('<div class="ck" id="ck" role="region" aria-label="Cookies" hidden><p>Avec votre accord, nous utilisons le pixel Meta (cookies) pour mesurer quelles publicités vous ont amené ici et lesquelles mènent vers Amazon. Sans accord, rien n\'est déposé. <a href="/legal.html">En savoir plus</a></p>'
                '<div class="r"><button type="button" data-ck="no">Refuser</button><button type="button" data-ck="yes">Accepter</button></div></div>')
    return ('<div class="ck" id="ck" role="region" aria-label="Cookies" hidden><p>With your consent we use the Meta pixel (cookies) to measure which ads brought you here and which ones lead to Amazon. Without it, nothing is stored. <a href="/legal.html">Learn more</a></p>'
            '<div class="r"><button type="button" data-ck="no">Decline</button><button type="button" data-ck="yes">Accept</button></div></div>')


def footer(lang):
    if lang == 'fr':
        return '<footer><div class="wrap"><div>© 2026 Kob House · Livres-jeux à résoudre au stylo, une seule solution.</div><div><a href="/legal.html">Mentions légales</a> · <button type="button" class="cklink">Cookies</button> · <a href="mailto:contact@kobhouse.com">contact@kobhouse.com</a></div></div></footer>'
    return '<footer><div class="wrap"><div>© 2026 Kob House · Pen-and-paper mysteries with exactly one solution.</div><div><a href="/legal.html">Legal notice</a> · <button type="button" class="cklink">Cookies</button> · <a href="mailto:contact@kobhouse.com">contact@kobhouse.com</a></div></div></footer>'


def write(path, content):
    full = os.path.join(H, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(content)
    return path

# ------------------------------------------------------------------ Murder Mate EN
WHAT_EN = '<b>A murder mystery played on a chessboard.</b> The chess pieces are the suspects, the black king is the victim. Find the killing move, then use the witness statements to unmask the one who did it.'
WHAT_FR = '<b>Un polar qui se joue sur un échiquier.</b> Les pièces sont les suspects, le roi noir est la victime. Trouvez le coup fatal, puis servez-vous des témoignages pour démasquer le coupable.'

MATE_STEPS = [('Set up the board', 'On a real chessboard, or scan the QR code on the case: the position opens on your phone, ready to play, with no engine.'),
              ('Find every mate', 'Only one white piece gives mate, whatever Black tries. Several suspects can still pull it off. List them all.'),
              ('Read the witnesses', 'The staff saw who went where. Each statement is one of three precise sentences. From Chief Inspector on, one witness is lying.'),
              ('Name the killer', 'Who gave mate, in which room, and how. Exactly one answer per case, checked by an independent solver before printing.')]


def mate_who(pk):
    return [('The chess player', 'Tactics with a story. Mate in one to mate in three, quiet first moves, decoys and one lying witness. The last cases are built for 1800+.', 'For'),
            ('The gift buyer', 'A chess gift that is not another tactics manual. A paperback with 40 cases and full solutions, printed and shipped by Amazon.', 'For'),
            ('The mystery fan', 'If you know how the pieces move, you can solve case 01 tonight. The witnesses do the rest, and the board does the lying.', 'For')]


def mate_faq(b):
    f = [('How good at chess do I need to be?', 'You only need to know how the pieces move. Cases 01 to 08 are mate in one. The last cases are built for players around 1800 and above, so the book lasts.'),
         ('Do I need a chessboard?', 'No. Every case has a printed diagram and a QR code that opens the position on your phone, ready to play, with no engine to spoil it. A real board is more fun.'),
         ('Do I need to read the series in order?', 'No. Each book stands alone and adds its own chess rule to the crime. India is the classic one if you want to start at the start.'),
         ('What if I get stuck?', 'Full solutions at the back, with the reasoning: who could mate, which witness rules them out, and who the liar was.'),
         ('Is it a good gift?', 'It is made for it: a chess gift that is not another tactics manual, with a story, a palace and forty murders. It ships from Amazon like any other book.')]
    if b.get('kindle'):
        f.append(('Is there an ebook?', 'Yes, a Kindle edition exists too. The paperback is better: you can write your verdict on the page.'))
    return f


def mate_page(key):
    b = MATE[key]
    book = 'mate-' + key
    slug = '/go/murder-mate-%s/' % key
    variants = [('d', 'The Cluedo', 'of chess.', '%s: 40 cases, from mate in one to 1800+. If you know how the pieces move, you can solve the first one tonight.' % E(b['setting'])),
                ('chess', 'It\'s not a blunder.', 'It\'s murder.', 'Forty cases built on real chess positions. Several suspects can give mate, the witnesses tell you which one did. From mate in one to 1800+.'),
                ('gift', 'The gift for the chess player', 'who has everything.', 'Forty cases, from mate in one to 1800+. No board needed: every case opens on the phone with a QR code. Paperback, printed and shipped by Amazon.'),
                ('mystery', 'Whodunit', 'meets checkmate.', 'If you know how the pieces move, you can solve the first case tonight. Then the witnesses start lying, and it gets hard.')]
    others = [k for k in MATE if k != key]
    series = ''.join('<a class="vol" href="/go/murder-mate-%s/"><img src="%s" width="640" height="960" alt="Murder Mate: %s cover" loading="lazy"><b>%s</b><span>%s</span><em>%s</em></a>' % (k, MATE[k]['cover'], MATE[k]['name'], MATE[k]['name'], MATE[k]['setting'], E(MATE[k]['rule'])) for k in others)
    tw = b['twist']
    body = top('', b['asin'], book, 'en')
    body += hero('Murder Mate · %s · %s' % (b['name'], b['setting']), variants,
                 ['40 cases', 'Mate in 1 to 3', '4 levels', 'Full solutions', 'Scan to play'],
                 b['asin'], book, 'mate', b['cover'], 'Murder Mate: %s cover' % b['name'], '40 murders inside',
                 'Paperback · printed and shipped by Amazon · <a href="/murder-mate/free-case/">try a free case first</a>', 'en', what=WHAT_EN)
    body += video_block('mate', 'en')
    body += section(head2('How a case works', 'The board is the crime scene. The black king is the victim.', 'Every case is a real chess position, and every square belongs to a room. The white pieces are the suspects, and all of them had a reason.') + cards(MATE_STEPS, 'grid4', numbered=True), white=True)
    body += section(head2('Inside the book', 'Two pages, one murder.', 'The crime and the board on the left, the suspects, the witnesses and your verdict on the right.') + '<div class="fig"><img src="%s" width="1400" height="866" alt="A Murder Mate case, explained in seven points" loading="lazy"></div>' % b['anatomy'])
    body += section(head2('The story', b['setting'], E(b['blurb'])))
    body += section(head2(tw[0], tw[1]) + cards(tw[2], 'grid3', numbered=True), white=True)
    body += section(head2('Four levels, one book', 'Start easy. End at 1800.', 'You only need to know how the pieces move.') + levels(b['levels'], 'en'))
    body += section(head2('Who it is for', 'Made for three kinds of people.') + cards(mate_who('mate'), 'grid3'), white=True)
    body += section(head2('Questions', 'Before you buy.') + faq(mate_faq(b)))
    body += section(head2('The series', 'One chess country per book. One chess rule per crime.', 'Each book stands alone.') + '<div class="series">%s</div>' % series, white=True)
    body += '<section class="s final"><div class="wrap"><h2 class="d" style="font-size:clamp(34px,6vw,60px)">%s %s</h2><p class="lead" style="margin:14px auto 26px">40 cases · full solutions · paperback</p><div class="buy">%s<span class="price" data-price="mate"></span></div></div></section>' % (E(b['hook'][0]), E(b['hook'][1]), buy_btn(b['asin'], book, 'final', 'en', ink=True))
    body += footer('en') + bar(b['cover'], 'Murder Mate: ' + b['name'], '<span data-price="mate"></span> · Paperback', b['asin'], book, 'en')
    alts = []
    for fk, fb in MATE_FR.items():
        if fb['en'] == key:
            alts = [('en', slug), ('fr', '/fr/go/murder-mate-%s/' % fk)]
    return write(slug, doc('en', 'Murder Mate: %s · Chess murder mysteries · Kob House' % b['name'],
                           'Murder Mate: %s. 40 chess murder mysteries: find every mate, then let the witnesses name the killer. From mate in one to 1800+. Paperback on Amazon.' % b['name'],
                           slug, b['cover'], b['bg'], b['acc'], '#fff', body, ['chess', 'gift', 'mystery'], alternates=alts))


def mate_series():
    book = 'mate-series'
    slug = '/go/murder-mate/'
    first = MATE['india']
    variants = [('d', 'The Cluedo', 'of chess.', 'Four books, four countries, 160 cases, from mate in one to 1800+. Each book stands alone.'),
                ('gift', 'The gift for the chess player', 'who has everything.', 'Chess murder mysteries, from mate in one to 1800+. No board needed: every case opens on the phone with a QR code. Paperbacks, printed and shipped by Amazon.'),
                ('chess', 'It\'s not a blunder.', 'It\'s murder.', 'Four books, 160 cases built on real chess positions, four levels in each. Start anywhere.'),
                ('mystery', 'The Cluedo of chess.', 'Whodunit meets checkmate.', 'Four books, 160 cases. If you know how the pieces move, you can solve the first one tonight. Then it gets hard.')]
    vols = ''
    for k, b in MATE.items():
        vols += '<div class="card" style="padding:14px"><a href="/go/murder-mate-%s/"><img src="%s" width="640" height="960" alt="Murder Mate: %s cover" loading="lazy" style="border:3px solid #000;margin-bottom:12px"></a><h3>%s</h3><p><b>%s</b><br>%s</p><p style="margin-top:12px"><a class="btn sm" data-asin="%s" data-book="mate-%s" data-place="series" href="https://www.amazon.com/dp/%s">%s Buy</a></p></div>' % (k, b['cover'], b['name'], b['name'], b['setting'], E(b['rule']), b['asin'], k, b['asin'], CART)
    body = top('', first['asin'], 'mate-india', 'en')
    body += hero('Murder Mate · chess murder mysteries', variants, ['4 books', '40 cases each', 'Mate in 1 to 3', 'Each book stands alone'],
                 first['asin'], 'mate-india', 'mate', first['cover'], 'Murder Mate: India cover', 'Start with India: the classic rules.',
                 'Paperback · printed and shipped by Amazon · <a href="/murder-mate/free-case/">try a free case first</a>', 'en', what=WHAT_EN)
    body += video_block('mate', 'en')
    body += section(head2('How a case works', 'The board is the crime scene. The black king is the victim.') + cards(MATE_STEPS, 'grid4', numbered=True), white=True)
    body += section(head2('The four books', 'Pick a country. Each adds one chess rule.', 'India is the classic. Uzbekistan hides an impostor pawn, Persia an accomplice, the USA a pawn that runs past. The USA is the hardest.') + '<div class="grid4">%s</div>' % vols)
    body += section(head2('Inside the book', 'Two pages, one murder.') + '<div class="fig"><img src="%s" width="1400" height="866" alt="A Murder Mate case, explained in seven points" loading="lazy"></div>' % first['anatomy'], white=True)
    body += section(head2('Who it is for', 'Made for three kinds of people.') + cards(mate_who('mate'), 'grid3'))
    body += section(head2('Questions', 'Before you buy.') + faq([('Which book should I start with?', 'Any of them: each book stands alone. India uses the classic rules. The USA is the hardest of the four.')] + mate_faq({})[:4]), white=True)
    body += '<section class="s final"><div class="wrap"><h2 class="d" style="font-size:clamp(34px,6vw,60px)">The king is dead. Which piece did it?</h2><p class="lead" style="margin:14px auto 26px">Start with India, then pick your next country.</p><div class="buy">%s<span class="price" data-price="mate"></span></div></div></section>' % buy_btn(first['asin'], 'mate-india', 'final', 'en', ink=True)
    body += footer('en') + bar(first['cover'], 'Murder Mate: India', '<span data-price="mate"></span> · Start here', first['asin'], 'mate-india', 'en')
    return write(slug, doc('en', 'Murder Mate · Chess murder mysteries · Kob House',
                           'Murder Mate: chess murder mysteries in India, Uzbekistan, Persia and the USA. 40 cases per book, from mate in one to 1800+. Paperbacks on Amazon.',
                           slug, first['cover'], first['bg'], first['acc'], '#fff', body, ['gift', 'chess', 'mystery'], alternates=[('en', slug), ('fr', '/fr/go/murder-mate/')]))

# ------------------------------------------------------------------ Murder Mate FR
MATE_STEPS_FR = [('Installez la position', 'Sur un vrai échiquier, ou scannez le QR code de l\'affaire : la position s\'ouvre sur votre téléphone, prête à jouer, sans moteur.'),
                 ('Trouvez tous les mats', 'Une seule pièce blanche donne le mat, quoi que fassent les Noirs. Plusieurs suspects en sont souvent capables. Listez-les tous.'),
                 ('Écoutez les témoins', 'Le personnel a vu qui est passé où. Chaque témoignage est une phrase précise. À partir d\'Inspecteur principal, un témoin ment.'),
                 ('Nommez le coupable', 'Qui a donné le mat, dans quelle pièce, et comment. Une seule réponse par affaire, vérifiée par un solveur indépendant avant impression.')]
WHO_FR = [('Le joueur d\'échecs', 'De la tactique avec une histoire. Du mat en un au mat en trois, des premiers coups calmes, des leurres et un témoin qui ment. Les dernières affaires visent 1800 Elo et plus.', 'Pour'),
          ('Celui qui offre', 'Un cadeau pour un joueur d\'échecs qui n\'est pas un énième recueil d\'exercices. Un livre broché, 40 affaires et toutes les solutions, imprimé et livré par Amazon.', 'Pour'),
          ('L\'amateur d\'enquêtes', 'Si vous connaissez la marche des pièces, vous résolvez la première affaire ce soir. Les témoins font le reste.', 'Pour')]
FAQ_FR = [('Faut-il bien jouer aux échecs ?', 'Il suffit de connaître la marche des pièces. Les affaires 01 à 08 sont des mats en un. Les dernières visent les joueurs autour de 1800 Elo et plus : le livre dure.'),
          ('Faut-il un échiquier ?', 'Non. Chaque affaire a son diagramme imprimé et un QR code qui ouvre la position sur votre téléphone, prête à jouer, sans moteur pour gâcher le plaisir. Un vrai échiquier, c\'est encore mieux.'),
          ('Le livre est-il en français ?', 'Oui, entièrement, avec la notation française (R, D, T, F, C). Les pages plateau des QR codes sont en français aussi.'),
          ('Faut-il lire les livres dans l\'ordre ?', 'Non. Chaque livre se lit seul et ajoute sa propre règle d\'échecs au crime. L\'Inde reprend les règles classiques.'),
          ('Et si je bloque ?', 'Toutes les solutions sont à la fin, avec le raisonnement : qui pouvait mater, quel témoin l\'innocente, et qui mentait.'),
          ('C\'est une bonne idée de cadeau ?', 'C\'est fait pour : un cadeau d\'échecs avec une histoire, un palais et quarante meurtres. Il est livré par Amazon comme n\'importe quel livre.')]


def mate_fr_page(key):
    b = MATE_FR[key]
    book = 'mate-fr-' + key
    slug = '/fr/go/murder-mate-%s/' % key
    variants = [('d', 'Le Cluedo', 'des échecs.', '%s : 40 affaires, du mat en un à 1800 Elo. Si vous connaissez la marche des pièces, vous résolvez la première ce soir.' % E(b['setting'])),
                ('cadeau', 'Le cadeau pour le joueur d\'échecs', 'qui a déjà tous les livres.', '40 affaires criminelles qui se résolvent aux échecs, du mat en un à 1800 Elo. Pas besoin d\'échiquier : chaque affaire s\'ouvre sur le téléphone grâce à un QR code. Livre broché, imprimé et livré par Amazon.'),
                ('enquete', 'Le roi est mort.', 'Trouvez qui l\'a tué.', 'Si vous connaissez la marche des pièces, vous résolvez la première affaire ce soir. Ensuite les témoins se mettent à mentir, et ça se corse.'),
                ('chess', 'Ce n\'est pas une gaffe.', 'C\'est un meurtre.', 'Quarante affaires bâties sur de vraies positions d\'échecs. Plusieurs suspects peuvent mater, les témoignages désignent le seul coupable.')]
    others = [k for k in MATE_FR if k != key]
    series = ''.join('<a class="vol" href="/fr/go/murder-mate-%s/"><img src="%s" width="422" height="572" alt="Couverture de Murder Mate : %s" loading="lazy" style="border:0;box-shadow:none"><b>%s</b><span>%s</span><em>%s</em></a>' % (k, MATE_FR[k]['cover'], MATE_FR[k]['name'], MATE_FR[k]['name'], MATE_FR[k]['setting'], E(MATE_FR[k]['rule'])) for k in others)
    tw = b['twist']
    body = top('', b['asin'], book, 'fr')
    body += hero('Murder Mate · %s · %s' % (b['name'], b['setting']), variants,
                 ['40 affaires', 'Mat en 1 à 3', '4 niveaux', 'Solutions complètes', 'En français'],
                 b['asin'], book, 'matefr', b['cover'], 'Couverture de Murder Mate : %s' % b['name'], '40 meurtres à résoudre',
                 'Livre broché · imprimé et livré par Amazon', 'fr', bare=True, what=WHAT_FR)
    body += video_block('mate', 'fr', 'Vidéo tournée avec l\'édition anglaise : l\'édition française a la même mise en page, entièrement en français.')
    body += section(head2('Comment ça marche', 'L\'échiquier est la scène de crime. Le roi noir est la victime.', 'Chaque affaire est une vraie position d\'échecs, et chaque case appartient à une pièce du palais. Les pièces blanches sont les suspects, et tous avaient une raison.') + cards(MATE_STEPS_FR, 'grid4', numbered=True), white=True)
    body += section(head2('Dans le livre', 'Deux pages, une affaire.', 'Le crime et l\'échiquier à gauche, les suspects, les témoins et votre verdict à droite.') + '<div class="fig"><img src="%s" width="970" height="600" alt="Une affaire de Murder Mate expliquée en sept points" loading="lazy"></div>' % b['anatomy'])
    body += section(head2('L\'histoire', b['setting'], E(b['blurb'])))
    body += section(head2(tw[0], tw[1]) + cards(tw[2], 'grid3', numbered=True), white=True)
    body += section(head2('Quatre niveaux, un seul livre', 'Commencez par votre premier mat. Finissez à 1800.', 'Il suffit de connaître la marche des pièces.') + levels(b['levels'], 'fr'))
    body += section(head2('Pour qui', 'Fait pour trois sortes de gens.') + cards(WHO_FR, 'grid3'), white=True)
    body += section(head2('Questions', 'Avant de commander.') + faq(FAQ_FR))
    body += section(head2('L\'autre livre en français', 'Un pays d\'échecs par livre. Une règle d\'échecs par crime.', 'Chaque livre se lit seul.') + '<div class="series">%s</div>' % series, white=True)
    body += '<section class="s final"><div class="wrap"><h2 class="d" style="font-size:clamp(34px,6vw,60px)">%s %s</h2><p class="lead" style="margin:14px auto 26px">40 affaires · solutions complètes · livre broché</p><div class="buy">%s<span class="price" data-price="matefr"></span></div></div></section>' % (E(b['hook'][0]), E(b['hook'][1]), buy_btn(b['asin'], book, 'final', 'fr', ink=True))
    body += footer('fr') + bar(b['cover'], 'Murder Mate : ' + b['name'], 'Livre broché · <span data-price="matefr"></span>', b['asin'], book, 'fr')
    en = '/go/murder-mate-%s/' % b['en']
    return write(slug, doc('fr', 'Murder Mate : %s · Enquêtes criminelles aux échecs · Kob House' % b['name'],
                           'Murder Mate : %s. 40 enquêtes criminelles aux échecs : trouvez le mat, démasquez le coupable. Du mat en un à 1800 Elo. Livre broché en français sur Amazon.fr.' % b['name'],
                           slug, b['cover'], b['bg'], b['acc'], '#fff', body, ['cadeau', 'enquete', 'chess'], host='amazon.fr', alternates=[('fr', slug), ('en', en)]))


def mate_fr_series():
    slug = '/fr/go/murder-mate/'
    first = MATE_FR['inde']
    variants = [('d', 'Le Cluedo', 'des échecs.', 'Deux livres en français, 80 affaires, du mat en un à 1800 Elo. Chaque livre se lit seul.'),
                ('cadeau', 'Le cadeau pour le joueur d\'échecs', 'qui a déjà tous les livres.', 'Deux livres, 80 affaires criminelles qui se résolvent aux échecs, du mat en un à 1800 Elo. Pas besoin d\'échiquier : chaque affaire s\'ouvre sur le téléphone. Imprimés et livrés par Amazon.'),
                ('enquete', 'Le Cluedo', 'des échecs.', 'Deux livres en français, 80 affaires. Si vous connaissez la marche des pièces, vous résolvez la première ce soir. Ensuite, ça se corse.')]
    vols = ''
    for k, b in MATE_FR.items():
        vols += '<div class="card" style="padding:14px;background:%s;color:#fff"><a href="/fr/go/murder-mate-%s/"><img src="%s" width="422" height="572" alt="Couverture de Murder Mate : %s" loading="lazy" style="margin:0 auto 10px;max-width:260px"></a><h3>%s</h3><p><b>%s</b><br>%s</p><p style="margin-top:12px"><a class="btn sm" data-asin="%s" data-book="mate-fr-%s" data-place="series" href="https://www.amazon.fr/dp/%s">%s Commander</a></p></div>' % (b['bg'], k, b['cover'], b['name'], b['name'], b['setting'], E(b['rule']), b['asin'], k, b['asin'], CART)
    body = top('', first['asin'], 'mate-fr-inde', 'fr')
    body += hero('Murder Mate · enquêtes criminelles aux échecs', variants, ['2 livres en français', '40 affaires chacun', 'Mat en 1 à 3', 'Solutions complètes'],
                 first['asin'], 'mate-fr-inde', 'matefr', first['cover'], 'Couverture de Murder Mate : Inde', 'Commencez par l\'Inde : les règles classiques.',
                 'Livres brochés · imprimés et livrés par Amazon', 'fr', bare=True, what=WHAT_FR)
    body += video_block('mate', 'fr', 'Vidéo tournée avec l\'édition anglaise : l\'édition française a la même mise en page, entièrement en français.')
    body += section(head2('Comment ça marche', 'L\'échiquier est la scène de crime. Le roi noir est la victime.') + cards(MATE_STEPS_FR, 'grid4', numbered=True), white=True)
    body += section(head2('Les deux livres', 'Choisissez votre pays.', 'L\'Inde reprend les règles classiques. En Ouzbékistan, un pion imposteur se cache parmi les gardes.') + '<div class="grid3" style="grid-template-columns:repeat(2,1fr)">%s</div>' % vols)
    body += section(head2('Dans le livre', 'Deux pages, une affaire.') + '<div class="fig"><img src="%s" width="970" height="600" alt="Une affaire de Murder Mate expliquée en sept points" loading="lazy"></div>' % first['anatomy'], white=True)
    body += section(head2('Pour qui', 'Fait pour trois sortes de gens.') + cards(WHO_FR, 'grid3'))
    body += section(head2('Questions', 'Avant de commander.') + faq([('Par quel livre commencer ?', 'Par celui que vous voulez : chaque livre se lit seul. L\'Inde reprend les règles classiques, l\'Ouzbékistan ajoute la promotion.')] + FAQ_FR[:5]), white=True)
    body += '<section class="s final"><div class="wrap"><h2 class="d" style="font-size:clamp(34px,6vw,60px)">Le roi est mort. Quelle pièce a tué ?</h2><p class="lead" style="margin:14px auto 26px">Commencez par l\'Inde, puis passez à l\'Ouzbékistan.</p><div class="buy">%s<span class="price" data-price="matefr"></span></div></div></section>' % buy_btn(first['asin'], 'mate-fr-inde', 'final', 'fr', ink=True)
    body += footer('fr') + bar(first['cover'], 'Murder Mate : Inde', 'Livre broché · <span data-price="matefr"></span>', first['asin'], 'mate-fr-inde', 'fr')
    return write(slug, doc('fr', 'Murder Mate · Enquêtes criminelles aux échecs · Kob House',
                           'Murder Mate : enquêtes criminelles aux échecs, en français. Inde et Ouzbékistan, 40 affaires chacun, du mat en un à 1800 Elo. Livres brochés sur Amazon.fr.',
                           slug, first['cover'], first['bg'], first['acc'], '#fff', body, ['cadeau', 'enquete'], host='amazon.fr', alternates=[('fr', slug), ('en', '/go/murder-mate/')]))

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
