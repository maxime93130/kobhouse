# -*- coding: utf-8 -*-
"""The Opening Atlas landing pages for paid social. Called by build_lp.py.

/go/opening-atlas/       /fr/go/opening-atlas/        gift page   ?v= (default) | she | papa | lied | flowers | dad | open | lemon | ugly | bed | socks | shelf
/go/opening-atlas-play/  /fr/go/opening-atlas-play/   player page ?v= (default, also for v=move) | one | lemon | bishop | finish | ugly | dad | lemons | newyear | app | back | answer
?m= forces the Amazon marketplace on the English pages (French pages always go to amazon.fr).
Every ?v= repeats the headline and the photo of one ad. ?v=which stays closed until three volumes are on sale.
Volumes on sale come from data/atlas.json (status "out" + asin): nothing to change here when a new one is released.
Amazon Attribution: one tag per ad, in ATTR below, keyed by marketplace then by utm_content.
"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
D = json.load(open(os.path.join(ROOT, 'data/atlas.json')))
T = D['tomes']
T1 = T[0]
OUT = [t for t in T if t.get('status') == 'out' and t.get('asin')]
PRICES = {'atlas': {**D['prices'], 'amazon.fr': '22,99 €'}}
# {marketplace: {utm_content: tag}}. FR tags: Attribution campaign "KH Meta FR Opening Atlas 05-18/01" (585143974340468871)
ATTR = {'amazon.fr': {
    'atlas-26-fr': 'maas=maas_adg_12EB5758A1EEB1AAAC1F181A8097E18E_afap_abs&ref_=aa_maas&tag=maas',
    'atlas-28-fr': 'maas=maas_adg_6C66AF82CE6312670830C79171D39B4E_afap_abs&ref_=aa_maas&tag=maas',
    'atlas-29-fr': 'maas=maas_adg_5DA71F7FB767AC022C07AF78AED36BC8_afap_abs&ref_=aa_maas&tag=maas',
    'atlas-33-fr': 'maas=maas_adg_C861B35694BD90B982CF402FC0B04469_afap_abs&ref_=aa_maas&tag=maas',
    # N° 02 et N° 03 (28/12) : pages /fr/go/opening-atlas-italian-game/ et -queens-gambit/
    'atlas-37-fr': 'maas=maas_adg_65E34922D24AC45C1CA02DBFC32EFA5D_afap_abs&ref_=aa_maas&tag=maas',
    'atlas-38-fr': 'maas=maas_adg_14B2B510E1B7017E2DDCA697C2C9C42B_afap_abs&ref_=aa_maas&tag=maas',
    'atlas-39-fr': 'maas=maas_adg_10252D56BC0688D5B21C6FBDFED0C83C_afap_abs&ref_=aa_maas&tag=maas',
    'atlas-40-fr': 'maas=maas_adg_E9CBFC17A0B66C0DDAD2DE71A4D076DC_afap_abs&ref_=aa_maas&tag=maas',
}}
A = '/assets/atlas/'
SIZE = {'ad-lemons': (1300, 680), 'ad-socks': (1300, 844), 'ad-newyear': (1300, 923), 'ad-roses': (1300, 1016), 'ad-app': (1300, 737), 'ad-bed': (1300, 808), 'ad-linen': (1180, 1009),
        't01-shelf': (1080, 1350), 'l-travertin': (1080, 1350), 't01-hero': (1080, 1350), 't01-board': (1080, 1350), 'l-hands': (1080, 1350), 'l-terrace': (1080, 1350), 'l-two': (1080, 1350),
        'n-gift': (1300, 1156), 'n-lied': (1300, 1325), 'n-flowers': (1300, 1359), 'n-dad': (1300, 1402), 'n-open': (1300, 1359), 'n-move': (1300, 1062), 'n-lemon': (1300, 1410), 'n-finish': (1300, 1275), 'n-ugly': (1300, 1130), 'n-bishop': (1300, 1325)}

CSS = '''
@font-face{font-family:'Atlas Display';src:url(/assets/fonts/atlas.woff2) format('woff2');font-display:swap}
@font-face{font-family:'DM Mono';font-weight:400;src:url(/assets/fonts/dm-mono-latin-400-normal.woff2) format('woff2');font-display:swap}
@font-face{font-family:'DM Mono';font-weight:500;src:url(/assets/fonts/dm-mono-latin-500-normal.woff2) format('woff2');font-display:swap}
@font-face{font-family:'DM Sans';font-weight:400;src:url(/assets/fonts/dm-sans-latin-400-normal.woff2) format('woff2');font-display:swap}
@font-face{font-family:'DM Sans';font-weight:600;src:url(/assets/fonts/dm-sans-latin-600-normal.woff2) format('woff2');font-display:swap}
:root{--cream:#F6EEDC;--ink:#1C1A17;--orange:#D9481F;--line:rgba(28,26,23,.18)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:'DM Sans',system-ui,sans-serif;font-size:17px;line-height:1.55;color:var(--ink);background:var(--cream);-webkit-font-smoothing:antialiased}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.wrap{max-width:1140px;margin:0 auto;padding:0 22px}
h1,h2,.h{font-weight:400;margin:0;text-wrap:balance}
h1,h2,.h{font-family:'Atlas Display',sans-serif;line-height:1.02}
em{font-style:normal}
.hv h1 em{color:var(--ac)}
h2{font-size:clamp(33px,4.4vw,54px)}
.lead{font-size:19px;max-width:620px;margin:16px 0 0}
.nav{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:14px 22px;max-width:1184px;margin:0 auto}
.nav a.n{text-decoration:none;font:400 21px/1 'Atlas Display',sans-serif}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:11px;background:var(--ink);color:#fff;text-decoration:none;font-weight:600;font-size:18px;line-height:1.2;min-height:56px;padding:9px 26px 9px 10px;border-radius:99px;transition:transform .15s}
.btn img{width:38px;height:38px;border-radius:50%;background:#fff}
.btn:hover{transform:translateY(-2px)}
.btn.lt{background:var(--cream);color:var(--ink)}
.btn.sm{min-height:44px;font-size:15px;padding:6px 18px 6px 7px}
.btn.sm img{width:30px;height:30px}
a:focus-visible,button:focus-visible,summary:focus-visible{outline:3px solid #2E66C9;outline-offset:3px;border-radius:6px}
.hv{background:var(--bg);color:var(--fg)}
.hv .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);min-height:min(720px,86vh)}
.hv.po .in{grid-template-columns:minmax(0,1fr) min(50vw,max(480px,min(660px,79vh)))}
.hv .tx{padding:48px 44px 48px max(22px,calc((100vw - 1140px)/2));display:flex;flex-direction:column;justify-content:center;align-items:flex-start}
.hv .ph{position:relative;min-height:320px}
.hv .ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--pos,50% 50%)}
h1{font-size:clamp(41px,4.2vw,62px)}
h1.long{font-size:clamp(33px,3.7vw,54px)}
.nav a.n,.btn.sm{white-space:nowrap}
h1 span,h1 em{display:block}
.eb{font:500 14px/1.45 'DM Mono',monospace;letter-spacing:.04em;margin:0 0 16px}
.what{font-size:21px;line-height:1.35;font-weight:600;margin:18px 0 24px;max-width:480px;text-wrap:balance}
.sub{font-size:17px;margin:24px 0 0;max-width:500px}
.pr{font-weight:600;font-size:16.5px;margin:12px 0 0;max-width:500px}
.pl{display:flex;align-items:center;gap:14px}
.buy{display:flex;flex-wrap:wrap;align-items:center;gap:18px}
.price{font:400 27px/1 'Atlas Display',sans-serif}
.price:empty{display:none}
.note{font:400 13.5px/1.5 'DM Mono',monospace;margin:18px 0 0}
.lang{display:inline-block;border:2px solid currentColor;padding:6px 9px;font:500 13px/1.2 'DM Mono',monospace}
section.s{padding:84px 0}
.dark{background:var(--ink);color:var(--cream)}
.or{background:#CC4119;color:#fff}
.obj{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:40px}
.obj img{width:100%;aspect-ratio:4/5;object-fit:cover}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin:44px 0 0;padding:0;list-style:none}
.facts li{border-top:2px solid var(--ink);padding-top:14px;font-size:16px}
.facts b,.steps b,.in2 b{display:block;font:400 21px/1.15 'Atlas Display',sans-serif;margin-bottom:7px}
.col{background:#22423A;color:var(--cream)}
.colh{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:64px;align-items:center}
.shelf{display:flex;justify-content:center;align-items:flex-end;gap:2px;margin:0;padding:0 16px;border-bottom:12px solid var(--cream)}
.shelf img{width:26px;height:auto;aspect-ratio:1/23.3;object-fit:fill}
.colh figcaption{font:400 13px/1.5 'DM Mono',monospace;text-align:center;margin-top:12px}
.colh figure{margin:0}
.tw{list-style:none;margin:56px 0 0;padding:0;display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:30px 18px}
.tw li{font:400 13px/1.45 'DM Mono',monospace}
.tw img{width:100%;margin-bottom:10px}
.tw b{display:block;font:400 18px/1.1 'Atlas Display',sans-serif;margin:3px 0 4px}
.tw .on{display:inline-block;background:#F4C542;color:var(--ink);padding:2px 7px;font-weight:500}
.v1{display:grid;grid-template-columns:200px 1fr;gap:28px;align-items:center}
.v1 .h{font-size:32px}
.pz{display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-top:40px;align-items:start}
.pz figure{margin:0}
.pz img{width:100%}
.ans summary{cursor:pointer;font:400 21px/1.2 'Atlas Display',sans-serif;padding:16px 20px;border:2px solid currentColor;list-style:none;text-align:center}
.ans summary::-webkit-details-marker{display:none}
.ans img{margin-top:14px}
.cap{font:400 13px/1.5 'DM Mono',monospace;margin:14px 0 0;opacity:.85}
.in2{display:grid;grid-template-columns:1fr 1fr;gap:18px 56px;margin:36px 0 0;padding:0;list-style:none}
.in2 li{border-top:1px solid rgba(246,238,220,.3);padding-top:12px}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:34px;margin-top:42px;padding:0;list-style:none;counter-reset:s}
.steps li{counter-increment:s;border-top:2px solid currentColor;padding-top:16px}
.steps li:before{content:counter(s);font-family:'Atlas Display',sans-serif;font-size:44px;line-height:1.1;display:block;margin-bottom:8px;color:var(--orange)}
.or .steps li:before,.dark .steps li:before{color:inherit}
.rl{list-style:none;padding:0;margin:36px 0 0}
.rl li{display:grid;grid-template-columns:64px 1fr;gap:18px;align-items:baseline;border-top:1px solid rgba(255,255,255,.4);padding:16px 0;font-size:22px;line-height:1.35}
.rl li span{font-family:'Atlas Display',sans-serif;font-size:32px}
.faq{max-width:820px;margin-top:32px}
.faq details{border-top:1px solid var(--line)}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;font:400 21px/1.2 'Atlas Display',sans-serif;padding:19px 40px 19px 0;list-style:none;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:'+';position:absolute;right:6px;top:17px;font:500 22px/1.2 'DM Mono',monospace}
.faq details[open] summary:after{content:'\\2212'}
.faq p{margin:0;padding:0 0 20px;max-width:680px}
.fin{text-align:center}
.fin h2{font-size:clamp(38px,6vw,76px)}
.fin .buy{justify-content:center;margin-top:30px}
.fin .note{margin-top:22px}
footer{background:#000;color:#fff;font-size:14px;padding:24px 0 96px}
footer .wrap{display:flex;flex-wrap:wrap;gap:10px;justify-content:space-between}
.cklink{background:none;border:0;color:inherit;font:inherit;text-decoration:underline;cursor:pointer;padding:0}
.bar{position:fixed;left:0;right:0;bottom:0;z-index:20;background:var(--cream);border-top:1px solid var(--line);padding:10px 14px;display:flex;align-items:center;gap:12px;transform:translateY(110%);transition:transform .25s;visibility:hidden}
.bar.on{transform:none;visibility:visible}
.bar .t{flex:1;min-width:0;line-height:1.25;font-size:14px}
.bar .t b{display:block;font:400 17px/1.2 'Atlas Display',sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ck{position:fixed;left:12px;right:12px;bottom:12px;z-index:40;max-width:560px;margin:0 auto;background:#fff;color:#000;border-radius:14px;box-shadow:0 10px 40px rgba(0,0,0,.28);padding:16px 18px;font-size:14.5px;line-height:1.45}
.ck p{margin:0 0 12px}
.ck .r{display:flex;gap:10px}
.ck button{flex:1;min-height:44px;font:600 15px 'DM Sans',system-ui,sans-serif;border:2px solid #000;border-radius:99px;background:#fff;color:#000;cursor:pointer;padding:8px 12px}
.fit{display:grid;grid-template-columns:repeat(3,1fr);gap:28px;margin:0;padding:0;list-style:none}
.fit li{font-size:16.5px;border-left:3px solid var(--orange);padding-left:16px}
.fit b{display:block;font:400 21px/1.15 'Atlas Display',sans-serif;margin-bottom:6px}
section.s.q{padding:44px 0}
.insd{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:56px;align-items:center}
.insd .in2{grid-template-columns:1fr;gap:14px}
.pgs{list-style:none;margin:44px 0 0;padding:0 0 14px;display:flex;gap:16px;overflow-x:auto;scroll-snap-type:x proximity;scroll-padding-left:0}
.pgs li{flex:0 0 min(70vw,262px);scroll-snap-align:start;font:400 13px/1.45 'DM Mono',monospace}
.pgs img{width:100%;margin-bottom:10px;outline:1px solid var(--line)}
.mid{background:#F4C542;color:var(--ink);padding:26px 0}
.mid .wrap{display:grid;grid-template-columns:84px minmax(0,1fr) auto;gap:24px;align-items:center}
.mid .h{font-size:28px}
.mid p{margin:4px 0 0;font-size:16px}
.lex{list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;margin:30px 0 0;padding:0}
.lex li{border:2px solid var(--ink);padding:14px 10px;text-align:center;font-size:16px}
.lex b{display:block;font:400 38px/1 'Atlas Display',sans-serif;margin-bottom:6px}
.made{display:grid;grid-template-columns:auto minmax(0,1fr);gap:28px;align-items:center;border-top:2px solid var(--ink);border-bottom:2px solid var(--ink);padding:28px 0}
.made .h{font-size:28px}
.made p{margin:0;max-width:640px}
@media(min-width:861px){.bar{display:none}.ans:not([open]) summary{display:flex;align-items:center;justify-content:center;aspect-ratio:800/1143;font-size:26px;border-style:dashed}}
@media(max-width:860px){
 .fit{grid-template-columns:1fr;gap:18px}
 .insd{grid-template-columns:1fr;gap:28px}
 .insd>.pi{order:2;margin:0 -22px}
 .pgs{margin:32px -22px 0;padding:0 22px 14px;scroll-padding-left:22px}
 .mid .wrap{grid-template-columns:58px minmax(0,1fr);gap:12px 16px}
 .mid .h{font-size:23px}
 .mid .buy{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1fr) auto}
 .lex{gap:6px}
 .lex li{padding:10px 2px;font-size:13.5px}
 .lex b{font-size:30px}
 .made{grid-template-columns:1fr;gap:12px}
}
@media(max-width:860px){
 .colh{grid-template-columns:1fr;gap:30px}
 .colh figure{justify-self:center}
 .tw{grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 10px;margin-top:36px}
 .tw li{font-size:11.5px;line-height:1.35}
 .tw b{font-size:13.5px}
 .tw img{margin-bottom:7px}
 .tw .on{padding:1px 4px}
 .shelf img{width:20px}
 .nav{padding:12px 16px;gap:10px}
 .nav a.n{font-size:19px}
 .nav .btn{flex:none;font-size:14px;gap:8px;padding:6px 14px 6px 7px}
 .hv .in,.hv.po .in{grid-template-columns:1fr;min-height:0}
 .hv .tx{padding:16px 22px 28px;order:2}
 .hv .ph{min-height:0;aspect-ratio:1/.9}
 .eb{margin-bottom:10px}
 .buy{gap:12px}
 .buy .btn{width:100%}
 .hv .buy{width:100%;display:grid;grid-template-columns:minmax(0,1fr) auto;gap:10px 14px;align-items:center}
 .hv .pl{display:contents}
 .hv .price{font-size:24px}
 .hv .lang{grid-column:1/-1;justify-self:start}
 .hv .btn{padding:8px 14px 8px 9px;font-size:17px;gap:9px}
 .lead{font-size:17.5px}
 .what{font-size:18px;margin:10px 0 14px}
 .sub{font-size:16.5px;margin:16px 0 0}
 .note{margin-top:12px}
 section.s{padding:60px 0}
 .obj{grid-template-columns:1fr 1fr;gap:10px}
 .obj img:first-child{grid-column:1/-1;aspect-ratio:1/1}
 .facts{grid-template-columns:1fr 1fr;gap:22px}
 .v1{grid-template-columns:120px 1fr;gap:18px}
 .v1 .h{font-size:26px}
 .v1 .btn{font-size:16px;gap:8px;padding-right:12px;white-space:nowrap}
 .v1 .btn img{width:34px;height:34px}
 .pz{grid-template-columns:1fr;gap:16px}
 .in2,.steps{grid-template-columns:1fr;gap:20px}
 .rl li{grid-template-columns:40px 1fr;font-size:19px}
}
@media(max-width:860px){
 .ck{left:0;right:0;bottom:0;border-radius:12px 12px 0 0;padding:10px 14px calc(10px + env(safe-area-inset-bottom));font-size:13px;line-height:1.35}
 .ck p{margin:0 0 8px}
 .ck button{padding:4px 10px;border-width:1.5px;font-size:14px}
 .col .v1{display:none}
}
@media(max-width:860px) and (max-height:800px){.hv .ph{aspect-ratio:1/.64}}
@media(max-width:860px) and (max-height:740px){.hv .ph{aspect-ratio:1/.5}.hv .tx{padding-top:13px}.what{margin:8px 0 12px}h1{font-size:38px}h1.long{font-size:30px}.hv .btn{min-height:52px}.eb{margin-bottom:6px}}
@media(max-width:365px) and (max-height:740px){.hv .ph{aspect-ratio:1/.42}}
@media(max-width:365px){.nav{padding:8px 14px}h1.long{font-size:26px}.what{font-size:16.5px}}
@media(max-width:350px){h1{font-size:32px}h1.long{font-size:27px}.hv .ph{aspect-ratio:1/.34!important}.what{font-size:16px}.hv .btn{font-size:15px}.hv .price{font-size:20px}.nav .btn img{display:none}.nav .btn{padding-left:14px}.shelf{padding:0 6px}.shelf img{width:19px}}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''
# currentColor: the second line keeps the colour of the first, because the sentence runs over both
ACC = {'d': '#D9481F', 'bed': 'currentColor', 'socks': '#A81C2C', 'she': '#F3A0B0', 'papa': '#F3A0B0', 'lied': '#F4C542', 'flowers': '#F3A0B0', 'dad': '#F4C542', 'open': '#C23A14', 'one': '#C23A14', 'lemon': '#F4C542', 'bishop': '#96122C', 'finish': '#46225C', 'ugly': '#B5330F', 'shelf': 'currentColor', 'lemons': '#A81C2C', 'newyear': '#1C1A17', 'app': '#F4C542', 'back': '#D9481F', 'answer': '#D9481F'}

ACC_D = {'gift': '#F3A0B0', 'play': '#F4C542'}

# key: (eyebrow, line 1, line 2, sub, photo, background, text colour, object-position, light button)
GIFT = {
 'en': [
  ('d', '', 'He has the board.<br>He has the clock.<br>He has the mug.', 'He doesn’t have this.', 'The story, the moves, the traps. Made to be read, then left out on the table.', 'n-gift', '#22423A', '#F6EEDC', '50% 66%', 1),
  ('she', '', 'She has the board.<br>She has the clock.<br>She has the mug.', 'She doesn’t have this.', 'The story, the moves, the traps. Made to be read, then left out on the table.', 'n-gift', '#22423A', '#F6EEDC', '50% 66%', 1),
  ('papa', '', 'Dad has the board.<br>Dad has the clock.<br>Dad has the mug.', 'Dad doesn’t have this.', 'The story, the moves, the traps. Made to be read, then left out on the table.', 'n-gift', '#22423A', '#F6EEDC', '50% 66%', 1),
  ('lied', '', 'He said he didn’t want anything.', 'He lied.', 'For the player who claims to have it all. One opening, its story and four traps to try on a friend.', 'n-lied', '#8E3A1F', '#FFF4E2', '50% 10%', 1),
  ('flowers', '', 'Better than flowers.', 'Still here next year.', 'A chess gift with a cover worth showing. No watering needed.', 'n-flowers', '#12322C', '#F6EEDC', '50% 11%', 1),
  ('dad', '', 'Your dad taught you chess.', 'Time to beat him.', 'Four traps, one clear plan and the story behind them. For the next Sunday game, or for the person who taught you.', 'n-dad', '#263F33', '#F6EEDC', '50% 90%', 1),
  ('open', '', 'Handsome closed.', 'Dangerous open.', 'A cover designed like an art print. Behind it, one chess opening, its story and four traps.', 'n-open', '#E4DCCD', '#1C1A17', '50% 6%', 0),
  ('lemon', '', 'Why is there a lemon', 'in a chess book?', 'The answer is on page 18, with an old engraving and a true story. The chess starts on page 19.', 'n-lemon', '#A92414', '#FFF6E0', '50% 7%', 1),
  ('ugly', '', 'Chess books were ugly.', 'We fixed that.', 'A cover designed like an art print, vintage engravings inside, one idea per page.', 'n-ugly', '#F0CE7C', '#1C1A17', '50% 13%', 0),
  ('bed', 'Behind every great player', '“Are you coming', 'to bed?”', 'For the one who always plays one last game. Just the right size for the bedside table.', 'ad-bed', '#13211C', '#F6EEDC', '88% 50%', 1),
  ('socks', '', 'Checkmate,', 'socks.', 'A chess gift that won’t end up in a drawer, with a cover worth showing.', 'ad-socks', '#C3D3B7', '#4B0F1E', '50% 10%', 0),
  ('shelf', '', 'Judge this book', 'by its cover.', 'Then open it: one opening, its story and its legendary games, behind a cover designed like an art print.', 'l-travertin', '#E9DFCD', '#1C1A17', '50% 32%', 0)],
 'fr': [
  ('d', '', 'Il a l’échiquier.<br>Il a la pendule.<br>Il a le mug.', 'Il n’a pas ça.', 'L’histoire, les coups, les pièges. À lire, puis à laisser sur la table.', 'n-gift', '#22423A', '#F6EEDC', '50% 66%', 1),
  ('she', '', 'Elle a l’échiquier.<br>Elle a la pendule.<br>Elle a le mug.', 'Elle n’a pas ça.', 'L’histoire, les coups, les pièges. À lire, puis à laisser sur la table.', 'n-gift', '#22423A', '#F6EEDC', '50% 66%', 1),
  ('papa', '', 'Papa a l’échiquier.<br>Papa a la pendule.<br>Papa a le mug.', 'Papa n’a pas ça.', 'L’histoire, les coups, les pièges. À lire, puis à laisser sur la table.', 'n-gift', '#22423A', '#F6EEDC', '50% 66%', 1),
  ('lied', '', 'Il a dit qu’il ne voulait rien.', 'Il a menti.', 'Pour qui prétend avoir déjà tout. Une ouverture, son histoire et quatre pièges à essayer sur un ami.', 'n-lied', '#8E3A1F', '#FFF4E2', '50% 10%', 1),
  ('flowers', '', 'Mieux que des fleurs.', 'Encore là l’an prochain.', 'Un cadeau d’échecs avec une couverture qu’on a envie de montrer. Aucun arrosage nécessaire.', 'n-flowers', '#12322C', '#F6EEDC', '50% 11%', 1),
  ('dad', '', 'Votre père vous a appris les échecs.', 'À vous de le battre.', 'Quatre pièges, un plan clair et l’histoire qui va avec. Pour la prochaine partie du dimanche, ou pour remercier celui qui vous a appris.', 'n-dad', '#263F33', '#F6EEDC', '50% 90%', 1),
  ('open', '', 'Beau fermé.', 'Redoutable ouvert.', 'Une couverture dessinée comme une affiche. Derrière, une ouverture d’échecs, son histoire et quatre pièges.', 'n-open', '#E4DCCD', '#1C1A17', '50% 6%', 0),
  ('lemon', '', 'Que fait ce citron', 'dans un livre d’échecs ?', 'La réponse est page 18, avec une gravure ancienne et une histoire vraie. Les échecs commencent page 19.', 'n-lemon', '#A92414', '#FFF6E0', '50% 7%', 1),
  ('ugly', '', 'Les livres d’échecs étaient moches.', 'On a réglé ça.', 'Une couverture dessinée comme une affiche, des gravures anciennes à l’intérieur, une idée par page.', 'n-ugly', '#F0CE7C', '#1C1A17', '50% 13%', 0),
  ('bed', 'Derrière chaque grand joueur', '« Tu viens', 'te coucher ? »', 'Pour les incorrigibles du « allez, une dernière partie ». Il a sa place sur la table de nuit.', 'ad-bed', '#13211C', '#F6EEDC', '88% 50%', 1),
  ('socks', '', 'Échec et mat,', 'les chaussettes.', 'Un cadeau d’échecs qui ne finira pas dans un tiroir, avec une couverture qu’on a envie de montrer.', 'ad-socks', '#C3D3B7', '#4B0F1E', '50% 10%', 0),
  ('shelf', '', 'Jugez ce livre', 'à sa couverture.', 'Ensuite, ouvrez-le : une ouverture, son histoire et ses parties légendaires, sous une couverture dessinée comme une affiche.', 'l-travertin', '#E9DFCD', '#1C1A17', '50% 32%', 0)],
}
PLAY = {
 'en': [
  ('d', '', 'Find the move.', 'No peeking.', 'A real page from the book: the puzzle on the left, the answer on the right. There are four of them, and one full system to go with them.', 'n-move', '#0B4F9E', '#FFF6E0', '50% 9%', 1),
  ('one', '', 'One opening.', 'One book.', 'Too many openings, all half learned? Here is just one, properly explained, one idea per page.', 'n-open', '#E4DCCD', '#1C1A17', '50% 6%', 0),
  ('lemon', '', 'Why is there a lemon', 'in a chess book?', 'The answer is on page 18. On page 19 you play your first move, and from there it is one move per page.', 'n-lemon', '#A92414', '#FFF6E0', '50% 7%', 1),
  ('bishop', '', 'One pawn move.', 'One caged bishop.', 'A real trap, from page 60. Learn it, and learn why it works.', 'n-bishop', '#EFB3C3', '#5E0F22', '50% 7%', 0),
  ('finish', '', 'The chess book', 'you’ll actually finish.', '96 pages, one idea per page, one opening from the first move to the last. No wall of variations.', 'n-finish', '#CDBFD0', '#2B1638', '50% 56%', 0),
  ('ugly', '', 'Chess books were ugly.', 'We fixed that.', 'One opening, clearly explained, one idea per page. And a cover you won’t hide on the bottom shelf.', 'n-ugly', '#F0CE7C', '#1C1A17', '50% 13%', 0),
  ('dad', '', 'Your dad taught you chess.', 'Time to beat him.', 'Four traps, one clear plan and a set-up you can remember. Ready for the next Sunday game.', 'n-dad', '#263F33', '#F6EEDC', '50% 90%', 1),
  ('lemons', '', 'When life gives you lemons,', 'play the Sicilian.', 'One clear answer to 1.e4, explained one move per page, with a real plan once the opening is over.', 'ad-lemons', '#8CC4DF', '#1C1A17', '50% 50%', 0),
  ('newyear', '', 'New year.', 'New opening.', 'This year, learn one properly: one simple system, one idea per page.', 'ad-newyear', '#F6A9BC', '#8F1218', '62% 12%', 0),
  ('app', '', 'Close the app.', 'Open the book.', 'No feed, no engine, no autoplay. One chess opening on paper, one idea per page, next to your board.', 'ad-app', '#17697C', '#FFFFFF', '35% 50%', 1),
  ('back', '', 'You never forget your first opening.', 'Except move four.', 'Your club days want a rematch. Come back with one opening you understand, not twenty you half remember.', 't01-board', '#E9DFCD', '#1C1A17', '50% 30%', 0),
  ('answer', '', '1.e4. Your turn.', 'Have an answer.', 'It is the first move you will meet most often. This book gives you one reply, one setup and one plan.', 'l-terrace', '#E9DFCD', '#1C1A17', '40% 20%', 0)],
 'fr': [
  ('d', '', 'Trouvez le coup.', 'Sans tricher.', 'Une vraie page du livre : l’énigme à gauche, la réponse à droite. Il y en a quatre, avec un système complet autour.', 'n-move', '#0B4F9E', '#FFF6E0', '50% 9%', 1),
  ('one', '', 'Une ouverture.', 'Un livre.', 'Trop d’ouvertures à moitié sues ? En voici une seule, bien expliquée, une idée par page.', 'n-open', '#E4DCCD', '#1C1A17', '50% 6%', 0),
  ('lemon', '', 'Que fait ce citron', 'dans un livre d’échecs ?', 'La réponse est page 18. Page 19, vous jouez votre premier coup, puis c’est un coup par page.', 'n-lemon', '#A92414', '#FFF6E0', '50% 7%', 1),
  ('bishop', '', 'Un coup de pion.', 'Un fou en cage.', 'Un vrai piège, tiré de la page 60. Apprenez-le, et comprenez pourquoi il marche.', 'n-bishop', '#EFB3C3', '#5E0F22', '50% 7%', 0),
  ('finish', '', 'Le livre d’échecs', 'que vous allez finir.', '96 pages, une idée par page, une seule ouverture du premier au dernier coup. Pas de mur de variantes.', 'n-finish', '#CDBFD0', '#2B1638', '50% 56%', 0),
  ('ugly', '', 'Les livres d’échecs étaient moches.', 'On a réglé ça.', 'Une ouverture bien expliquée, une idée par page. Et une couverture qu’on ne cache pas en bas de l’étagère.', 'n-ugly', '#F0CE7C', '#1C1A17', '50% 13%', 0),
  ('dad', '', 'Votre père vous a appris les échecs.', 'À vous de le battre.', 'Quatre pièges, un plan clair et une mise en place facile à retenir. Prêt pour la prochaine partie du dimanche.', 'n-dad', '#263F33', '#F6EEDC', '50% 90%', 1),
  ('lemons', '', 'Quand la vie vous donne des citrons,', 'jouez la Sicilienne.', 'Une réponse claire à 1.e4, expliquée un coup par page, avec un vrai plan une fois l’ouverture terminée.', 'ad-lemons', '#8CC4DF', '#1C1A17', '50% 50%', 0),
  ('newyear', '', 'Nouvelle année.', 'Nouvelle ouverture.', 'Cette année, apprenez-en une pour de bon : un seul système simple, une idée par page.', 'ad-newyear', '#F6A9BC', '#8F1218', '62% 12%', 0),
  ('app', '', 'Fermez l’appli.', 'Ouvrez le livre.', 'Ni fil d’actu, ni moteur, ni vidéo suivante. Une ouverture d’échecs sur papier, une idée par page, à côté de votre échiquier.', 'ad-app', '#17697C', '#FFFFFF', '35% 50%', 1),
  ('back', '', 'On n’oublie jamais sa première ouverture.', 'Sauf le quatrième coup.', 'Vos années de club réclament une revanche. Revenez avec une ouverture que vous comprenez, pas vingt à moitié oubliées.', 't01-board', '#E9DFCD', '#1C1A17', '50% 30%', 0),
  ('answer', '', '1.e4. À vous.', 'Vous jouez quoi ?', 'C’est le premier coup que vous rencontrerez le plus souvent. Ce livre vous donne une réponse, une mise en place et un plan.', 'l-terrace', '#E9DFCD', '#1C1A17', '40% 20%', 0)],
}

X = {
 'en': dict(what_gift='A beautiful chess book on the Sicilian Defence, to give or to keep.', what_play='A chess book on the Sicilian Defence: the Accelerated Dragon, one move per page.', shop='Shop on Amazon', top='Shop on Amazon', lang='', note='N° 01 of a series of 12. Hardcover, 96 pages, printed and shipped by Amazon.', bar='N° 01 Sicilian Defence', hard='Hardcover', pr_gift='Don’t play chess? If they can move the pieces, they can read it.', pr_play='For players who know the rules. Every line checked with a chess engine.',
   coming='Coming soon', alt1='Front cover of The Opening Atlas N° 01, Sicilian Defence', url='amazon.com',
   spread='Pages 18 and 19 of N° 01: why a lemon, then the first move on a diagram.', legal='Legal notice', foot='© 2026 Kob House'),
 'fr': dict(what_gift='Un beau livre d’échecs sur la défense sicilienne, à offrir ou à garder.', what_play='Un livre d’échecs sur la Sicilienne : le Dragon accéléré, un coup par page.', shop='Voir sur Amazon', top='Voir sur Amazon', lang='Livre en anglais', note='N° 01 d’une collection de 12. Livre relié, 96 pages, en anglais, imprimé et expédié par Amazon.', bar='N° 01 Sicilian Defence', hard='Relié, en anglais', pr_gift='Vous ne jouez pas ? Aucun souci : la personne à qui vous l’offrez doit juste savoir déplacer les pièces.', pr_play='Pour qui connaît les règles. Chaque ligne vérifiée avec un moteur d’échecs.',
   coming='À paraître', alt1='Couverture de The Opening Atlas N° 01, Sicilian Defence', url='amazon.fr',
   spread='Pages 18 et 19 du N° 01 : pourquoi un citron, puis le premier coup sur un diagramme.', legal='Mentions légales', foot='© 2026 Kob House'),
}
NAMES_FR = {'sicilian-defence': 'La Sicilienne', 'italian-game': 'L’Italienne', 'queens-gambit': 'Le gambit dame', 'spanish-game': 'L’Espagnole', 'caro-kann-defence': 'La Caro-Kann', 'french-defence': 'La Française', 'london-system': 'Le système de Londres', 'scandinavian-defence': 'La Scandinave', 'kings-indian-defence': 'L’Est-indienne', 'english-opening': 'L’Anglaise', 'scotch-game': 'L’Écossaise', 'vienna-game': 'La Viennoise'}


def btn(L, place, cls='', t=None):
    x, t = X[L], t or T1
    return ('<a class="btn%s" data-asin="%s" data-book="atlas-%s" data-place="%s" href="https://www.%s/dp/%s"><img src="%samazon.webp" width="160" height="160" alt=""><span>%s</span></a>'
            % (cls, t['asin'], t['num'], place, x['url'], t['asin'], A, x['top'] if place in ('top', 'bar', 'volume', 'mid') else x['shop']))


def lp_url(L, t):
    """Landing page of a volume: N° 01 keeps /go/opening-atlas/, the others get /go/opening-atlas-<slug>/."""
    s = 'opening-atlas' if t['num'] == '01' else 'opening-atlas-' + t['slug']
    return ('/fr/go/%s/' if L == 'fr' else '/go/%s/') % s


def price():
    return '<span class="price" data-price="atlas"></span>'


def pic(n, alt, extra=''):
    w, h = SIZE[n]
    return '<img src="%s%s.webp" srcset="%s%s-sm.webp %dw, %s%s.webp %dw" sizes="(max-width:860px) 100vw, 55vw" width="%d" height="%d" alt="%s" loading="lazy"%s>' % (A, n, A, n, 720 if n[:3] == 'ad-' or n[:2] == 'n-' else 540, A, n, w, w, h, E(alt), extra)


ALTS = {'en': {'ad-bed': 'A player moves a knight on a chessboard in bed while his partner hides under a sleep mask, the book on the bedside table', 'ad-socks': 'The book standing over a defeated pair of grey socks and a fallen chess king',
  'ad-roses': 'The book among red roses, one of them bitten, next to a chess knight', 'ad-lemons': 'The book standing in a pile of lemons under a blue sky', 'ad-linen': 'Six covers of The Opening Atlas on white linen', 'ad-newyear': 'The book next to a champagne bottle being popped', 'ad-app': 'The book on an orange towel by a pool, a phone switched off beside it',
  't01-shelf': 'The book standing on a kitchen shelf next to lemons and a wooden king', 'l-travertin': 'The book on a travertine table with brass chess pieces', 't01-hero': 'The book on travertine with fresh lemons and wooden chess pieces', 't01-board': 'The book on a chessboard in the middle of a game',
  'l-terrace': 'Hands holding the book on a terrace above the sea', 'l-two': 'Two copies of the book on a walnut table', 'l-hands': 'A reader holding the book on her lap with both hands',
  'n-gift': 'The book on a shelf with a pink bow, next to a chessboard, a chess clock and a mug', 'n-lied': 'A man hidden behind the book he is reading, forgetting his birthday cake', 'n-flowers': 'The book on green velvet with a pink ribbon and a blank gift tag', 'n-dad': 'Two generations play chess, the book standing in front of the board', 'n-open': 'One copy of the book closed, another open on the lemon page and the first move', 'n-move': 'A hand hides the answer page of a chess puzzle in the open book', 'n-lemon': 'The book open on Why a Lemon, on red tiles, with three lemons', 'n-finish': 'The slim book leaning on four huge old books bookmarked near the start', 'n-ugly': 'The bright book next to a pile of dull old books', 'n-bishop': 'The book open on a trap, and a wooden bishop caught under a glass'},
 'fr': {'ad-bed': 'Un joueur déplace un cavalier au lit pendant que sa compagne se cache sous un masque, le livre sur la table de nuit', 'ad-socks': 'Le livre debout au-dessus d’une paire de chaussettes grises vaincue et d’un roi couché',
  'ad-roses': 'Le livre au milieu de roses rouges, dont une mordue, à côté d’un cavalier', 'ad-lemons': 'Le livre debout dans un tas de citrons sous un ciel bleu', 'ad-linen': 'Six couvertures de The Opening Atlas sur du lin blanc', 'ad-newyear': 'Le livre à côté d’une bouteille de champagne qu’on débouche', 'ad-app': 'Le livre sur une serviette orange au bord d’une piscine, un téléphone éteint à côté',
  't01-shelf': 'Le livre debout sur une étagère de cuisine, à côté de citrons et d’un roi en bois', 'l-travertin': 'Le livre sur une table en travertin avec des pièces en laiton', 't01-hero': 'Le livre sur du travertin avec des citrons et des pièces en bois', 't01-board': 'Le livre posé sur un échiquier en pleine partie',
  'l-terrace': 'Deux mains tiennent le livre sur une terrasse au-dessus de la mer', 'l-two': 'Deux exemplaires du livre sur une table en noyer', 'l-hands': 'Une lectrice tient le livre à deux mains sur ses genoux',
  'n-gift': 'Le livre sur une étagère avec un nœud rose, à côté d’un échiquier, d’une pendule et d’un mug', 'n-lied': 'Un homme caché derrière le livre qu’il lit, son gâteau d’anniversaire oublié', 'n-flowers': 'Le livre sur du velours vert avec un ruban rose et une étiquette cadeau vierge', 'n-dad': 'Deux générations jouent aux échecs, le livre debout devant l’échiquier', 'n-open': 'Un exemplaire fermé et un autre ouvert sur la page du citron et le premier coup', 'n-move': 'Une main cache la réponse d’une énigme d’échecs dans le livre ouvert', 'n-lemon': 'Le livre ouvert sur Why a Lemon, sur des carreaux rouges, avec trois citrons', 'n-finish': 'Le livre fin appuyé contre quatre énormes vieux livres marqués aux premières pages', 'n-ugly': 'Le livre coloré à côté d’une pile de vieux livres ternes', 'n-bishop': 'Le livre ouvert sur un piège, et un fou en bois coincé sous un verre'}}


def heroes(L, kind):
    x, o, vs = X[L], '', (GIFT if kind == 'gift' else PLAY)[L]
    for k, eb, l1, l2, sub, im, bg, fg, pos, lt in vs:
        o += ('<div class="hv%s" data-show="%s" style="--bg:%s;--fg:%s;--ac:%s;--pos:%s"><div class="in"><div class="tx">%s<h1%s><span>%s</span><em>%s</em></h1><p class="what">%s</p><div class="buy">%s<span class="pl">%s%s</span></div><p class="sub">%s</p><p class="pr">%s</p><p class="note">%s</p></div><div class="ph">%s</div></div></div>'
              % (' po' if SIZE[im][1] > SIZE[im][0] else '', k, bg, fg, ACC_D[kind] if k == 'd' else ACC[k], pos, ('<p class="eb">%s</p>' % eb) if eb else '', ' class="long"' if len(l1) > 30 or len(l2) > 22 else '', l1, l2, x['what_' + kind], btn(L, 'hero', ' lt' if lt else ''), price(), ('<span class="lang">%s</span>' % x['lang']) if x['lang'] else '', sub, x['pr_' + kind], x['note'], pic(im, ALTS[L][im])))
    return '<div class="hero">%s</div>' % o


def puzzle(L):
    """Page 60, and page 61 behind a button: the answer is never shown first."""
    fr = L == 'fr'
    return ('<div class="pz"><figure><img src="%sspread-trap-left.webp" width="800" height="1143" alt="%s" loading="lazy"><figcaption class="cap">%s</figcaption></figure><details class="ans"><summary>%s</summary><img src="%sspread-trap-right.webp" width="800" height="1143" alt="%s" loading="lazy"></details></div>'
            % (A, 'Page 60', 'Page 60 : aux Noirs de jouer.' if fr else 'Page 60: Black to play.', 'Voir la réponse, page 61' if fr else 'See the answer, page 61', A, 'Page 61 : 5...c4!' if fr else 'Page 61: 5...c4!'))


def collection(L, title, lead, text, v=None):
    """All twelve covers and the twelve spines that draw a king. Real covers, not generated.
    v: the volume the page sells (N° 01 by default). The other volumes on sale link to their own landing page."""
    fr, x, v = L == 'fr', X[L], v or T1
    li = ''
    for t in T:
        on = t in OUT
        im = '<img src="%scover%s-sm.webp" width="450" height="642" alt="%s" loading="lazy">' % (A, t['num'], E(('Couverture de ' if fr else 'Cover of ') + t['name']))
        if on and t is not v:
            im = '<a href="%s">%s</a>' % (lp_url(L, t), im)
        li += ('<li>%sN° %s<b>%s</b>%s</li>'
               % (im, t['num'], E(NAMES_FR[t['slug']] if fr else t['name']), '<span class="on">%s</span>' % ('Disponible' if fr else 'Out now') if on else x['coming']))
    sp = ''.join('<img src="%sspine%s.webp" width="80" height="1920" alt="" loading="lazy">' % (A, t['num']) for t in T)
    cap = 'Les douze dos alignés dessinent un roi.' if fr else 'Line up the twelve spines and they draw a king.'
    alt = ('Couverture de The Opening Atlas N° %s, %s' if fr else 'Front cover of The Opening Atlas N° %s, %s') % (v['num'], v['name'])
    return ('<section class="s col"><div class="wrap"><div class="colh"><div><h2>%s</h2><p class="lead">%s</p><div class="v1" style="margin-top:36px"><img src="%scover%s.webp" width="900" height="1284" alt="%s" loading="lazy"><div><p class="h">N° %s<br>%s</p><p>%s</p><div class="buy">%s%s</div></div></div></div><figure><div class="shelf" role="img" aria-label="%s">%s</div><figcaption>%s</figcaption></figure></div><ul class="tw">%s</ul></div></section>'
            % (title, lead, A, v['num'], E(alt), v['num'], E(v['name']), text, btn(L, 'volume', ' lt', v), price(), E(cap), sp, cap, li))


PAGES = {
 'gift': [(7, 'Where the name comes from', 'D’où vient le nom'), (11, 'The best player of his day', 'Le meilleur joueur de son temps'), (18, 'Why a lemon', 'Pourquoi un citron'), (60, 'A trap to solve', 'Un piège à résoudre'), (78, 'Moscow, 1985', 'Moscou, 1985')],
 'play': [(92, 'The ten moves to remember', 'Les dix coups à retenir'), (25, 'One move per page, with its golden rule', 'Un coup par page, avec sa règle d’or'), (60, 'A trap to solve', 'Un piège à résoudre'), (78, 'A legendary game', 'Une partie légendaire'), (18, 'The story behind the cover', 'L’histoire derrière la couverture')],
}


def pages(L, kind):
    """Real pages of the printed book, to swipe through."""
    fr = L == 'fr'
    return '<ul class="pgs" tabindex="0" aria-label="%s">%s</ul>' % ('Pages du livre' if fr else 'Pages from the book', ''.join(
        '<li><img src="%spage%02d.webp" width="720" height="1028" alt="%s" loading="lazy">%s</li>' % (A, n, E('Page %d' % n), '%s %d<br>%s' % ('Page', n, f if fr else e)) for n, e, f in PAGES[kind]))


def mid(L, t=None):
    x, fr, t = X[L], L == 'fr', t or T1
    return ('<section class="mid"><div class="wrap"><img src="%scover%s-sm.webp" width="450" height="642" alt="" loading="lazy"><div><p class="h">%s</p><p>%s</p></div><div class="buy">%s%s</div></div></section>'
            % (A, t['num'], E(t['name']), 'Livre relié, 96 pages, en anglais' if fr else 'Hardcover, 96 pages', btn(L, 'mid', '', t), price()))


def fit(items):
    return '<section class="s q"><div class="wrap">%s</div></section>' % ul('fit', items)


def made(L):
    if L == 'fr':
        a, b = 'La team Kob House', 'The Opening Atlas est créé par la team Kob House. Chaque position et chaque ligne du livre ont été vérifiées avec un moteur d’échecs, et les sources historiques sont citées à la fin, page 90.'
    else:
        a, b = 'The Kob House team', 'The Opening Atlas is made by the Kob House team. Every position and every line in the book was checked with a chess engine, and the sources for the history are listed at the back, on page 90.'
    return '<section class="s q"><div class="wrap"><div class="made"><h2 class="h">%s</h2><p>%s</p></div></div></section>' % (a, b)


def lexique():
    return ('<section class="s q"><div class="wrap"><h2>En anglais, et facile à suivre</h2><p class="lead">Des phrases courtes, de grands diagrammes sur plus de la moitié des pages, et des coups qui se lisent pareil dans toutes les langues. Il suffit de connaître cinq lettres.</p>%s</div></section>'
            % '<ul class="lex">%s</ul>' % ''.join('<li><b>%s</b>%s</li>' % i for i in [('K', 'roi'), ('Q', 'dame'), ('R', 'tour'), ('B', 'fou'), ('N', 'cavalier')]))


def ul(cls, items):
    return '<ul class="%s">%s</ul>' % (cls, ''.join('<li><b>%s</b>%s</li>' % i for i in items))


def faq(title, items):
    # the first answer is open: it settles the most common doubt
    return '<section class="s"><div class="wrap"><h2>%s</h2><div class="faq">%s</div></div></section>' % (title, ''.join('<details%s><summary>%s</summary><p>%s</p></details>' % ((' open' if n == 0 else '',) + i) for n, i in enumerate(items)))


def final(L, a, b, line, t=None):
    return '<section class="s fin or"><div class="wrap"><h2>%s<br>%s</h2><div class="buy">%s%s</div><p class="note">%s</p></div></section>' % (a, '<em>%s</em>' % b, btn(L, 'final', ' lt', t), price(), line)


def gift_body(L):
    if L == 'en':
        return (heroes(L, 'gift') + fit([('For anyone who knows the moves', 'If they can move the pieces, they can read it.'), ('For players who want a plan', 'One opening, one simple system, one idea per page.'), ('For people who like good books', 'Vintage engravings, true stories and a cover to leave out.')])
      + '<section class="s dark"><div class="wrap"><div class="insd"><div class="pi">%s</div><div><h2>Then they open it</h2><p class="lead">One idea per page, big diagrams, and stories you can enjoy without a board.</p>%s</div></div>%s</div></section>' % (pic('n-lemon', ALTS[L]['n-lemon']), ul('in2', [('The story', 'A Sicilian priest, a book printed in 1617, and why there is a lemon on the cover.'), ('The moves', 'One simple system, one move per page.'), ('Four traps', 'To set, and to stop falling into.'), ('Two legendary games', 'London 1834 and Moscow 1985, told move by move.')]), pages(L, 'gift'))
      + made(L)
      + mid(L)
      + '<section class="s"><div class="wrap"><h2>A chess book that looks good closed</h2><p class="lead">On the coffee table, on the shelf, next to the board. The cover is a chessboard, the title is written in its squares, and the lemon is a clue.</p><div class="obj">%s%s%s</div>%s</div></section>' % (pic('n-flowers', ALTS[L]['n-flowers']), pic('l-hands', ALTS[L]['l-hands']), pic('t01-hero', ALTS[L]['t01-hero']),
             ul('facts', [('Hardcover', '7 x 10 inches, a little smaller than a magazine. Matt cover, numbered spine.'), ('96 pages', 'Slim for a chess book, so it actually gets read.'), ('Black and white inside', 'Vintage engravings and clear diagrams on cream paper. The colour is on the cover.'), ('Printed on demand', 'Amazon prints your copy when you order, then ships it. The delivery date is on its page.')]))
      + faq('Before you give it', [('I don’t play chess. Can I still choose it?', 'Yes. If they play, they will meet this opening sooner or later. And if they already play it, they get the story, the famous games and a beautiful object.'),
             ('Is it too easy or too hard?', 'It is written for players who know how the pieces move and want to understand one opening. A strong club player will know most of the moves, less so the stories.'),
             ('Are the pages in colour?', 'No. The inside is black and white on cream paper, with vintage engravings and diagrams. Only the cover is in colour.'),
             ('Is it part of a series?', 'Yes. Twelve openings are planned, one per book, each with its own colour. N° 01, 02 and 03 are out now, the next volumes are coming.'),
             ('Where does it ship from?', 'Amazon prints and ships it. The delivery date and the return conditions are on the Amazon page.')])
          + collection(L, 'Twelve books in all. This is the first.', 'An opening is how a game of chess begins, and each book tells the story of one. N° 01, 02 and 03 are out now, the others are coming. Not sure which one they play? The Sicilian is a safe choice: every player meets it sooner or later.', 'For the player who would rather hit back than wait.')
      + final(L, 'Skip the mug.', 'Give them their opening.', X[L]['note']))
    return (heroes(L, 'gift') + fit([('Pour qui connaît les règles', 'Il suffit de savoir déplacer les pièces.'), ('Pour qui veut un vrai plan', 'Une ouverture, un système simple, une idée par page.'), ('Pour qui aime les beaux livres', 'Des gravures anciennes, des histoires vraies et une couverture à laisser sortie.')])
      + '<section class="s dark"><div class="wrap"><div class="insd"><div class="pi">%s</div><div><h2>Et une fois ouvert ?</h2><p class="lead">Une idée par page, de grands diagrammes, et des histoires qui se lisent sans échiquier. Le texte est en anglais.</p>%s</div></div>%s</div></section>' % (pic('n-lemon', ALTS[L]['n-lemon']), ul('in2', [('L’histoire', 'Un prêtre sicilien, un livre imprimé en 1617, et la raison du citron sur la couverture.'), ('Les coups', 'Un seul système simple, un coup par page.'), ('Quatre pièges', 'À tendre, et à ne plus subir.'), ('Deux parties légendaires', 'Londres 1834 et Moscou 1985, racontées coup par coup.')]), pages(L, 'gift'))
      + made(L)
      + mid(L)
      + lexique()
      + '<section class="s"><div class="wrap"><h2>Un livre d’échecs qui reste beau fermé</h2><p class="lead">Sur la table basse, sur l’étagère, à côté de l’échiquier. La couverture est un échiquier, le titre s’écrit dans ses cases, et le citron est un indice.</p><div class="obj">%s%s%s</div>%s</div></section>' % (pic('n-flowers', ALTS[L]['n-flowers']), pic('l-hands', ALTS[L]['l-hands']), pic('t01-hero', ALTS[L]['t01-hero']),
         ul('facts', [('Relié', '17,8 x 25,4 cm, un peu plus petit qu’un magazine. Couverture mate, dos numéroté.'), ('96 pages, en anglais', 'Un anglais simple, beaucoup de diagrammes.'), ('Intérieur noir et blanc', 'Gravures anciennes et diagrammes clairs sur papier crème. La couleur est sur la couverture.'), ('Imprimé à la demande', 'Amazon imprime l’exemplaire à la commande, puis l’expédie. La date de livraison est indiquée sur sa page.')]))
      + faq('Avant de l’offrir', [('Je ne joue pas aux échecs. Je peux quand même le choisir ?', 'Oui. Quand on joue, on croise cette ouverture tôt ou tard. Et quand on la joue déjà, il reste l’histoire, les parties célèbres et un bel objet.'),
         ('Le livre est-il en français ?', 'Non, il est en anglais. Le texte est court et simple, avec de grands diagrammes pour suivre les coups. Les pièces sont notées à l’anglaise : K pour le roi, Q pour la dame, R pour la tour, B pour le fou, N pour le cavalier.'),
         ('Trop facile ou trop difficile ?', 'Il est écrit pour ceux qui savent déplacer les pièces et veulent comprendre une ouverture. Un bon joueur de club connaîtra la plupart des coups, moins les histoires.'),
         ('Les pages sont-elles en couleur ?', 'Non. L’intérieur est en noir et blanc sur papier crème, avec des gravures anciennes et des diagrammes. Seule la couverture est en couleur.'),
         ('Est-ce une collection ?', 'Oui. Douze ouvertures sont prévues, une par livre, chacune avec sa couleur. Les N° 01, 02 et 03 sont disponibles, les volumes suivants sont à paraître.'),
         ('Qui l’expédie, et quand ?', 'Amazon l’imprime à la commande et l’expédie. La date de livraison et les conditions de retour sont indiquées sur la page Amazon.')])
      + collection(L, 'Douze livres en tout. Voici le premier.', 'Une ouverture, ce sont les premiers coups d’une partie, et chaque livre en raconte une. Les N° 01, 02 et 03 sont disponibles, les autres sont à paraître. Vous ne savez pas laquelle offrir ? La Sicilienne est un bon choix : tous les joueurs la croisent tôt ou tard.', 'Pour les joueurs qui rendent les coups.')
      + final(L, 'Le mug, c’est déjà fait.', 'Offrez-lui son ouverture.', X[L]['note']))


def rules():
    return '<ol class="rl">%s</ol>' % ''.join('<li><span>%d</span>%s</li>' % (i + 1, E(r)) for i, r in enumerate(T1['rules']))


RULES_FR = ['Roquez avant de jouer ...d6.', 'Le fou en g7 est votre dragon. Ne l’échangez pas pour rien.', 'La colonne c est à vous : tour en c8.', 'Si ...d5 est sans danger, jouez-le.', 'Fou blanc en c4 avant d4 ? Répondez ...e6, puis ...d5.']


def play_body(L):
    fr = L == 'fr'
    r = rules() if not fr else '<ol class="rl">%s</ol>' % ''.join('<li><span>%d</span>%s</li>' % (i + 1, t) for i, t in enumerate(RULES_FR))
    if not fr:
        return (heroes(L, 'play')
      + '<section class="s dark"><div class="wrap"><h2>Black to play. Find the move.</h2><p class="lead">The first moves take twelve pages, one move per page. Then come four variations and four traps, like this one. Look for the move before you open the answer.</p>%s%s</div></section>' % (puzzle(L), ul('in2', [('When White tries something else', 'Four chapters: the bishop on c4, the c3 family, the closed lines and the bishop on b5.'), ('Four traps', 'To set, and to stop falling into.'), ('Two legendary games', 'London 1834 and Moscow 1985: two Sicilians won by Black, each in a different line from the one you learn.'), ('Play It Tonight', 'The whole system on a few pages, to keep next to the board.')]))
      + '<section class="s q"><div class="wrap"><h2>Turn the pages</h2>%s</div></section>' % pages(L, 'play')
      + mid(L)
      + '<section class="s"><div class="wrap"><h2>One system, not a wall of variations</h2><p class="lead">N° 01 teaches the Sicilian through one setup, the Accelerated Dragon. You build it the same way whenever White allows it.</p>%s</div></section>' % ul('steps', [('Answer 1.e4 with c5', 'You fight for the centre from the side, and the game is unbalanced from move one.'), ('Build the dragon', 'Knights to c6 and f6, pawn to g6, bishop to g7. That bishop looks down the whole board.'), ('Castle, then strike', 'King safe, rook to c8, and ...d5 when it is safe. That is your plan, even when you run out of book moves.')])
      + '<section class="s or"><div class="wrap"><h2>Five golden rules</h2><p class="lead">They turn up one by one through the book. Here are all five.</p>%s</div></section>' % r
      + made(L)
      + faq('Before you buy', [('Why a book, when videos are free?', 'Because a book waits for you. You set up the position, you look for the move, you turn the page. And when you need a reminder, page 92 holds the ten moves of the system.'),
             ('What level is it for?', 'You need to know how the pieces move and castle. It is written for improving players, not for masters looking for new theory.'),
             ('Do I need to play the Sicilian already?', 'No. The book starts at move one.'),
             ('Isn’t the Sicilian full of theory?', 'It can be. That is why the book sticks to one setup and explains the ideas, so you know what to do when the moves run out.'),
             ('Does it cover both sides?', 'It is written from the side that answers 1.e4, so for your games with the black pieces.'),
             ('Are the pages in colour?', 'No. Black and white on cream paper, with large diagrams and vintage engravings. Only the cover is in colour.')])
          + collection(L, 'Twelve books in all. This is the first.', 'Learn them one at a time. N° 01, 02 and 03 are out now, the next volumes are coming, and each one teaches a single opening.', 'One answer to 1.e4, one plan, and the story behind it.')
      + final(L, 'Learn one.', 'Make it yours.', X[L]['note']))
    return (heroes(L, 'play')
      + '<section class="s dark"><div class="wrap"><h2>Aux Noirs de jouer. Trouvez le coup.</h2><p class="lead">Les premiers coups occupent douze pages, un coup par page. Viennent ensuite quatre variantes et quatre pièges, comme celui-ci. Cherchez le coup avant d’ouvrir la réponse. Le texte est en anglais.</p>%s%s</div></section>' % (puzzle(L), ul('in2', [('Les autres coups des Blancs', 'Quatre chapitres : le fou en c4, la famille c3, les lignes fermées et le fou en b5.'), ('Quatre pièges', 'À tendre, et à ne plus subir.'), ('Deux parties légendaires', 'Londres 1834 et Moscou 1985 : deux Siciliennes gagnées par les Noirs, dans d’autres variantes que la vôtre.'), ('Play It Tonight', 'Tout le système en quelques pages, à garder près de l’échiquier.')]))
      + '<section class="s q"><div class="wrap"><h2>Tournez les pages</h2>%s</div></section>' % pages(L, 'play')
      + mid(L)
      + '<section class="s"><div class="wrap"><h2>Un système, pas un mur de variantes</h2><p class="lead">Le N° 01 enseigne la Sicilienne avec une seule mise en place, le Dragon accéléré. Vous la construisez de la même façon dès que les Blancs le permettent.</p>%s</div></section>' % ul('steps', [('Répondez c5 à 1.e4', 'Vous disputez le centre par le côté, et la partie est asymétrique dès le premier coup.'), ('Construisez le dragon', 'Cavaliers en c6 et f6, pion en g6, fou en g7. Ce fou surveille toute la grande diagonale.'), ('Roquez, puis frappez', 'Roi à l’abri, tour en c8, et ...d5 quand c’est sans danger. Voilà votre plan, même après les coups du livre.')])
      + '<section class="s or"><div class="wrap"><h2>Cinq règles d’or</h2><p class="lead">Elles arrivent une par une au fil du livre. Les voici toutes, en français.</p>%s</div></section>' % r
      + lexique()
      + made(L)
      + faq('Avant d’acheter', [('Pourquoi un livre, quand les vidéos sont gratuites ?', 'Parce qu’un livre vous attend. Vous installez la position, vous cherchez le coup, vous tournez la page. Et pour un rappel, la page 92 réunit les dix coups du système.'),
         ('Le livre est-il en français ?', 'Non, il est en anglais. Le texte est court et simple, avec de grands diagrammes pour suivre les coups. Les pièces sont notées à l’anglaise : K pour le roi, Q pour la dame, R pour la tour, B pour le fou, N pour le cavalier.'),
         ('Quel niveau faut-il ?', 'Il suffit de savoir déplacer les pièces et roquer. Le livre est écrit pour les joueurs qui progressent, pas pour les maîtres en quête de nouveautés.'),
         ('Faut-il déjà jouer la Sicilienne ?', 'Non. Le livre commence au premier coup.'),
         ('La Sicilienne, ce n’est pas trop de théorie ?', 'Ça peut l’être. C’est pour cela que le livre s’en tient à une seule mise en place et explique les idées : vous savez quoi faire quand les coups appris s’arrêtent.'),
         ('Les pages sont-elles en couleur ?', 'Non. Noir et blanc sur papier crème, avec de grands diagrammes et des gravures anciennes. Seule la couverture est en couleur.')])
      + collection(L, 'Douze livres en tout. Voici le premier.', 'Apprenez-les une par une. Les N° 01, 02 et 03 sont disponibles, les suivants sont à paraître, et chaque livre enseigne une seule ouverture.', 'Une réponse à 1.e4, un plan, et l’histoire qui va avec.')
      + final(L, 'Apprenez-en une.', 'Faites-la vôtre.', X[L]['note']))


# ---------------------------------------------------------------------------
# One landing page per volume after N° 01: /go/opening-atlas-<slug>/ and /fr/go/opening-atlas-<slug>/
# ?v= (default) | gift | play. A volume gets its page as soon as it has an entry in VOL and is "out" in atlas.json.
# hero tuple: (key, line 1, line 2, sub, photo)
VOL = {
 'italian-game': {
  'en': dict(heroes=[('d', 'Old school.', 'Still deadly.', 'One calm system for White, four traps and the story of an opening Greco was already playing in Rome around 1620.', 't02-hero'),
                     ('gift', 'For the player who has everything.', 'Except a 400-year-old trap.', 'The story of the Italian Game, from Greco’s notebooks to today, with four traps to try on a friend. A cover worth leaving on the table.', 't02-shelf'),
                     ('play', 'Play the Italian', 'tonight.', 'd3, c3, castle, Re1. One calm plan for White, one idea per page, then the traps.', 't02-board')],
             what='A beautiful chess book on the Italian Game: one calm system for White, one move per page.',
             inside=[('The story', 'Gioachino Greco, the boy from Calabria, his handwritten manuals and why there is a cypress on the cover.'), ('The moves', 'One calm system for White, one move per page, with an answer to the replies you will meet most.'), ('Four traps', 'To set, and to stop falling into.'), ('Two legendary games', 'Hastings 1895 and Riga 1995, told move by move.')],
             story_h='Page 11: The Boy from Calabria', fits_h='Is it for you?',
             faq=[('What level is it for?', 'You need to know how the pieces move and castle. It is written for improving players, not for masters looking for new theory.'), ('Which side does it cover?', 'White. The Italian starts 1.e4 e5 2.Nf3 Nc6 3.Bc4, and the book also covers the Two Knights and the other replies.'), ('Do I need N° 01 first?', 'No. Each volume stands alone and teaches a single opening.'), ('Are the pages in colour?', 'No. Black and white on cream paper, with large diagrams and vintage engravings. Only the cover is in colour.')]),
  'fr': dict(heroes=[('d', 'Vieille école.', 'Toujours redoutable.', 'Un système calme pour les Blancs, quatre pièges et l’histoire d’une ouverture que Greco jouait déjà à Rome vers 1620.', 't02-hero'),
                     ('gift', 'Pour qui a déjà tout.', 'Sauf un piège de 400 ans.', 'L’histoire de la partie italienne, des carnets de Greco à aujourd’hui, avec quatre pièges à essayer sur un ami. Une couverture qu’on laisse sur la table.', 't02-shelf'),
                     ('play', 'Jouez l’Italienne', 'dès ce soir.', 'd3, c3, roque, tour en e1. Un plan calme pour les Blancs, une idée par page, puis les pièges.', 't02-board')],
             what='Un beau livre d’échecs sur la partie italienne : un système calme pour les Blancs, un coup par page.',
             inside=[('L’histoire', 'Gioachino Greco, le Calabrais, ses manuels écrits à la main, et pourquoi un cyprès sur la couverture.'), ('Les coups', 'Un système calme pour les Blancs, un coup par page, avec une réponse aux coups que vous rencontrerez le plus.'), ('Quatre pièges', 'À tendre, et à ne plus subir.'), ('Deux parties légendaires', 'Hastings 1895 et Riga 1995, racontées coup par coup.')],
             story_h='Page 11 : le Calabrais', fits_h='C’est pour vous ?',
             fits=['Vous jouez les Blancs et aimez un début calme et classique', 'Vous aimez avoir quelques pièges en réserve', 'Vous voulez un livre d’échecs qui a de l’allure sur la table'],
             rules=['Construisez avant d’attaquer : d3, c3, roque, tour en e1.', 'Fou chassé ? Reculez en b3, et ne l’échangez jamais vous-même. La case c2 est son refuge.', 'Jouez h3 tôt : ni fou ni cavalier noir ne viendra en g4.', 'Poussez d4 quand vos pièces sont prêtes, pas avant.', 'Ne sautez jamais en g5 si la dame noire surveille la case.'],
             story=['Gioachino Greco est né vers 1600 à Celico, un village des collines de Calabre, la pointe de la botte italienne. On l’appelait il Calabrese, le Calabrais. On ne sait presque rien de sa vie en dehors de ses carnets.', 'En 1620, il est à Rome et rédige à la main des manuels d’échecs pour de riches mécènes : l’un est daté de février 1620, un autre est destiné au cardinal Alessandro Orsini.', 'Son plan favori avec les Blancs était simple : fou en c4, pion en c3, puis d4 pour faire sauter le centre. Ses parties sont courtes, cruelles et pleines de pièges.'],
             faq=[('Le livre est-il en français ?', 'Non, il est en anglais. Le texte est court et simple, avec de grands diagrammes pour suivre les coups. Les pièces sont notées à l’anglaise : K pour le roi, Q pour la dame, R pour la tour, B pour le fou, N pour le cavalier.'), ('Quel niveau faut-il ?', 'Il suffit de savoir déplacer les pièces et roquer. Le livre est écrit pour les joueurs qui progressent, pas pour les maîtres en quête de nouveautés.'), ('Quel camp le livre couvre-t-il ?', 'Les Blancs. L’Italienne commence par 1.e4 e5 2.Cf3 Cc6 3.Fc4, et le livre couvre aussi les Deux Cavaliers et les autres réponses.'), ('Faut-il avoir le N° 01 ?', 'Non. Chaque livre se lit seul et enseigne une seule ouverture.'), ('Les pages sont-elles en couleur ?', 'Non. Noir et blanc sur papier crème, avec de grands diagrammes et des gravures anciennes. Seule la couverture est en couleur.')])},
 'queens-gambit': {
  'en': dict(heroes=[('d', 'White offers.', 'Black thinks twice.', 'One clear system for White, an answer to the Accepted, the Declined and the Slav, and five centuries of history.', 't03-hero'),
                     ('gift', 'A chess gift with', 'five centuries behind it.', 'The story of the Queen’s Gambit, from a Latin manuscript to the world championship, with four traps to try on a friend.', 't03-shelf'),
                     ('play', 'Play the Queen’s Gambit', 'tonight.', 'Take on d5, develop calmly, then roll your queenside pawns forward. One idea per page.', 't03-board')],
             what='A beautiful chess book on the Queen’s Gambit: one clear system for White, one move per page.',
             inside=[('The story', 'From a manuscript written around 1500 to Buenos Aires 1927, and why there is a crown on the cover.'), ('The moves', 'One clear system for White, with an answer to the Accepted, the Declined and the Slav.'), ('Four traps', 'To set, and to stop falling into.'), ('Two legendary games', 'Hastings 1895 and Reykjavik 1972, told move by move.')],
             story_h='From a Latin manuscript to the world championship', fits_h='Is it for you?',
             faq=[('What level is it for?', 'You need to know how the pieces move and castle. It is written for improving players, not for masters looking for new theory.'), ('Which side does it cover?', 'White. It starts 1.d4 d5 2.c4 and covers the Accepted, the Declined, the Slav and the other replies.'), ('Do I need N° 01 first?', 'No. Each volume stands alone and teaches a single opening.'), ('Are the pages in colour?', 'No. Black and white on cream paper, with large diagrams and vintage engravings. Only the cover is in colour.')]),
  'fr': dict(heroes=[('d', 'Les Blancs offrent.', 'Les Noirs hésitent.', 'Un système clair pour les Blancs, une réponse au gambit accepté, au gambit refusé et à la Slave, et cinq siècles d’histoire.', 't03-hero'),
                     ('gift', 'Un cadeau d’échecs', 'avec cinq siècles d’histoire.', 'L’histoire du gambit dame, d’un manuscrit latin au championnat du monde, avec quatre pièges à essayer sur un ami.', 't03-shelf'),
                     ('play', 'Jouez le gambit dame', 'dès ce soir.', 'Prenez en d5, développez calmement, puis poussez vos pions de l’aile dame. Une idée par page.', 't03-board')],
             what='Un beau livre d’échecs sur le gambit dame : un système clair pour les Blancs, un coup par page.',
             inside=[('L’histoire', 'D’un manuscrit écrit vers 1500 à Buenos Aires en 1927, et pourquoi une couronne sur la couverture.'), ('Les coups', 'Un système clair pour les Blancs, avec une réponse au gambit accepté, au gambit refusé et à la Slave.'), ('Quatre pièges', 'À tendre, et à ne plus subir.'), ('Deux parties légendaires', 'Hastings 1895 et Reykjavik 1972, racontées coup par coup.')],
             story_h='D’un manuscrit latin au championnat du monde', fits_h='C’est pour vous ?',
             fits=['Vous jouez les Blancs et aimez un centre solide et classique', 'Vous voulez un seul plan qui marche contre la plupart des réponses', 'Vous voulez un livre d’échecs qui a de l’allure sur la table'],
             rules=['Prenez en d5 au troisième coup. Pion déjà pris ? e3, puis le fou reprend en c4.', 'Cavalier en f6 ? Clouez-le avec le fou en g5. Pas de cavalier en f6 ? Fou en f4.', 'Ne prenez jamais le pion d5 sans compter ses défenseurs.', 'Deux pions en attaquent trois : b4, puis a4 avant b5.', 'Quand le fou blanc des Noirs quitte c8, regardez b7.'],
             faq=[('Le livre est-il en français ?', 'Non, il est en anglais. Le texte est court et simple, avec de grands diagrammes pour suivre les coups. Les pièces sont notées à l’anglaise : K pour le roi, Q pour la dame, R pour la tour, B pour le fou, N pour le cavalier.'), ('Quel niveau faut-il ?', 'Il suffit de savoir déplacer les pièces et roquer. Le livre est écrit pour les joueurs qui progressent, pas pour les maîtres en quête de nouveautés.'), ('Quel camp le livre couvre-t-il ?', 'Les Blancs. Il commence par 1.d4 d5 2.c4 et couvre le gambit accepté, le gambit refusé, la Slave et les autres réponses.'), ('Faut-il avoir le N° 01 ?', 'Non. Chaque livre se lit seul et enseigne une seule ouverture.'), ('Les pages sont-elles en couleur ?', 'Non. Noir et blanc sur papier crème, avec de grands diagrammes et des gravures anciennes. Seule la couverture est en couleur.')])},
}
VOLS = [t for t in OUT if t['num'] != '01' and t['slug'] in VOL]
PHOTO_FR = {'t02-hero': 'Le N° 02 Italian Game sur une pierre toscane, avec une branche d’olivier, un expresso et des pièces en bois', 't02-shelf': 'Le N° 02 Italian Game debout sur un buffet toscan, à côté d’une cruche en terre cuite et d’un roi en bois', 't02-hand': 'Le N° 02 Italian Game tenu sur une terrasse toscane, des cyprès derrière', 't02-board': 'Le N° 02 Italian Game posé sur un échiquier en pleine partie, à côté d’un expresso',
            't03-hero': 'Le N° 03 Queen’s Gambit sur un bureau en chêne, avec un sous-main en cuir, une lampe en laiton et des pièces en bois', 't03-shelf': 'Le N° 03 Queen’s Gambit debout dans une bibliothèque de vieux livres reliés, à côté d’un roi en bois', 't03-hand': 'Le N° 03 Queen’s Gambit tenu dans la cour en pierre d’une vieille ville universitaire', 't03-board': 'Le N° 03 Queen’s Gambit posé sur un échiquier en pleine partie, sur un bureau en chêne',
            'l-shelf': 'Les N° 01 Sicilian Defence et N° 02 Italian Game debout sur une étagère en noyer', 'l-table': 'Une pile de livres The Opening Atlas, le N° 03 dessus, sur une table basse en travertin'}


def vol_note(L, t):
    return ('N° %s d’une collection de 12. Livre relié, 96 pages, en anglais, imprimé et expédié par Amazon.' if L == 'fr' else 'N° %s of a series of 12. Hardcover, 96 pages, printed and shipped by Amazon.') % t['num']


def vol_alt(L, t, n):
    return PHOTO_FR.get(n, '') if L == 'fr' else dict(t['photos'] + t['gallery']).get(n, '')


def vol_pic(L, t, n, extra=''):
    return '<img src="%s%s.webp" srcset="%s%s-sm.webp 540w, %s%s.webp 1080w" sizes="(max-width:860px) 100vw, 55vw" width="1080" height="1350" alt="%s" loading="lazy"%s>' % (A, n, A, n, A, n, E(vol_alt(L, t, n)), extra)


def vol_heroes(L, t):
    c, fr, o = VOL[t['slug']][L], L == 'fr', ''
    ac = t['fg'] if t['fg'].upper() != '#F6EEDC' else t['ac']
    for k, l1, l2, sub, im in c['heroes']:
        o += ('<div class="hv po" data-show="%s" style="--bg:%s;--fg:#F6EEDC;--ac:%s;--pos:50%% 50%%"><div class="in"><div class="tx"><p class="eb">The Opening Atlas · N° %s · %s</p><h1%s><span>%s</span><em>%s</em></h1><p class="what">%s</p><div class="buy">%s<span class="pl">%s%s</span></div><p class="sub">%s</p><p class="note">%s</p></div><div class="ph">%s</div></div></div>'
              % (k, t['bg'], ac, t['num'], E(t['name']), ' class="long"' if len(l1) > 30 or len(l2) > 22 else '', E(l1), E(l2), c['what'], btn(L, 'hero', ' lt', t), price(), ('<span class="lang">%s</span>' % X[L]['lang']) if X[L]['lang'] else '', E(sub), vol_note(L, t), vol_pic(L, t, im, ' fetchpriority="high"' if k == 'd' else '')))
    return '<div class="hero">%s</div>' % o


def vol_body(L, t):
    c, en, fr = VOL[t['slug']][L], VOL[t['slug']]['en'], L == 'fr'
    fits = c.get('fits', t['fits'])
    rules = c.get('rules', t['rules'])
    if t.get('excerpt'):
        ex = t['excerpt']
        story = '<section class="s"><div class="wrap"><div class="insd"><div class="pi">%s</div><div><h2>%s</h2>%s</div></div></div></section>' % (
            vol_pic(L, t, t['photos'][2][0]), E(c['story_h']), ''.join('<p class="lead">%s</p>' % E(p) for p in c.get('story', ex['paras'])))
    else:
        h, chap = t['story']
        story = '<section class="s"><div class="wrap"><div class="insd"><div class="pi">%s</div><div><h2>%s</h2><p class="lead">%s</p>%s</div></div></div></section>' % (
            vol_pic(L, t, t['photos'][2][0]), E(c['story_h']), E('Les chapitres de l’histoire, en anglais dans le livre :' if fr else 'The chapters of the story:'), '<ul class="in2" style="margin-top:20px">%s</ul>' % ''.join('<li>%s</li>' % E(x) for x in chap))
    contents = '<ul class="in2">%s</ul>' % ''.join('<li><b>%s</b>page %d</li>' % (E(n), pg) for n, pg in t['contents'])
    return (vol_heroes(L, t)
      + fit([(E(f), '') for f in fits]).replace('<section class="s q"><div class="wrap">', '<section class="s q"><div class="wrap"><h2 class="h" style="font-size:28px;margin-bottom:22px">%s</h2>' % E(c['fits_h']), 1)
      + '<section class="s dark"><div class="wrap"><div class="insd"><div class="pi">%s</div><div><h2>%s</h2><p class="lead">%s</p>%s</div></div></div></section>' % (vol_pic(L, t, t['photos'][1][0]), 'Ce qu’il y a dedans' if fr else 'What’s inside', E(t['lead']) if not fr else E(c['heroes'][0][3]), ul('in2', c['inside']))
      + story
      + mid(L, t)
      + '<section class="s or"><div class="wrap"><h2>%s</h2><p class="lead">%s</p><ol class="rl">%s</ol></div></section>' % ('Cinq règles d’or' if fr else 'Five golden rules', 'Elles arrivent une par une au fil du livre. Les voici toutes, en français.' if fr else 'They turn up one by one through the book. Here are all five.', ''.join('<li><span>%d</span>%s</li>' % (i + 1, E(r)) for i, r in enumerate(rules)))
      + '<section class="s"><div class="wrap"><h2>%s</h2><p class="lead">%s</p><div class="obj">%s%s%s</div>%s</div></section>' % ('Sommaire' if fr else 'Contents', 'Douze chapitres, 96 pages. Les titres sont en anglais, comme le livre.' if fr else 'Twelve chapters, 96 pages.', vol_pic(L, t, t['photos'][0][0]), vol_pic(L, t, t['photos'][3][0]), vol_pic(L, t, t['gallery'][4][0]), contents)
      + (lexique() if fr else '')
      + made(L)
      + faq('Avant d’acheter' if fr else 'Before you buy', c['faq'])
      + collection(L, ('Douze livres en tout. Voici le N° %s.' if fr else 'Twelve books in all. This is N° %s.') % t['num'], 'Apprenez-les une par une. Les N° 01, 02 et 03 sont disponibles, les suivants sont à paraître, et chaque livre enseigne une seule ouverture.' if fr else 'Learn them one at a time. N° 01, 02 and 03 are out now, the next volumes are coming, and each one teaches a single opening.', E(c['heroes'][0][1] + ' ' + c['heroes'][0][2]), t)
      + final(L, *(('Apprenez-en une.', 'Faites-la vôtre.') if fr else ('Learn one.', 'Make it yours.')), vol_note(L, t), t))


def consent(L):
    t, more, no, yes = {'fr': ('Acceptez-vous le pixel Meta (cookies) pour mesurer nos pubs ? Sans accord, rien n’est déposé.', 'En savoir plus', 'Refuser', 'Accepter'),
                        'en': ('May we use the Meta pixel (cookies) to measure our ads? Without consent, nothing is stored.', 'Learn more', 'Decline', 'Accept')}[L]
    return '<div class="ck" id="ck" role="region" aria-label="Cookies" hidden><p>%s <a href="/legal.html">%s</a></p><div class="r"><button type="button" data-ck="no">%s</button><button type="button" data-ck="yes">%s</button></div></div>' % (t, more, no, yes)


def page(L, kind, base, t=None):
    x = X[L]
    if t:
        en, frp = lp_url('en', t), lp_url('fr', t)
        vs = [(k, '', l1, l2, sub, im) for k, l1, l2, sub, im in VOL[t['slug']][L]['heroes']]
        title = ('The Opening Atlas N° %s %s : le livre d’échecs' if L == 'fr' else 'The Opening Atlas N° %s %s: the chess book') % (t['num'], t['name'])
        desc = ('N° %s %s, livre en anglais. 96 pages reliées sur une ouverture d’échecs : l’histoire, les coups, les pièges et les parties légendaires.' if L == 'fr' else 'N° %s %s. A 96-page hardcover about one chess opening: the story, the moves, the traps and the legendary games.') % (t['num'], t['name'])
    else:
        en, frp = {'gift': ('/go/opening-atlas/', '/fr/go/opening-atlas/'), 'play': ('/go/opening-atlas-play/', '/fr/go/opening-atlas-play/')}[kind]
        vs = (GIFT if kind == 'gift' else PLAY)[L]
        title = {('en', 'gift'): 'The Opening Atlas: the chess gift that stays on the table', ('fr', 'gift'): 'The Opening Atlas : le cadeau d’échecs qu’on laisse sur la table', ('en', 'play'): 'The Opening Atlas: one opening, one book', ('fr', 'play'): 'The Opening Atlas : une ouverture, un livre'}[(L, kind)]
        desc = {'en': 'N° 01 Sicilian Defence. A 96-page hardcover about one chess opening: the story, the moves, the traps and the legendary games.', 'fr': 'N° 01 Sicilian Defence, livre en anglais. 96 pages reliées sur une ouverture d’échecs : l’histoire, les coups, les pièges et les parties légendaires.'}[L]
    url = en if L == 'en' else frp
    js = base['JS'].replace('@PRICES@', json.dumps(PRICES, ensure_ascii=False)).replace('@PIXEL@', base['PIXEL_ID'])
    # KDP does not sell hardcovers in Canada or Australia: send them to amazon.com
    js = js.replace('ca:"amazon.ca",au:"amazon.com.au"', 'ca:"amazon.com",au:"amazon.com"').replace('return "amazon.ca"', 'return "amazon.com"').replace('return "amazon.com.au"', 'return "amazon.com"')
    a, z = js.index('var ATTR='), js.index('document.querySelectorAll("[data-asin]")')
    js = js[:a] + ('var ATTR=%s;\nvar ad=(Q.get("utm_content")||"").toLowerCase();\ntry{if(ad)sessionStorage.setItem("kh_ad",ad);else ad=sessionStorage.getItem("kh_ad")||"";}catch(e){}\nfunction attrQ(){var t=(ATTR[host]||{})[ad];return t?"?"+t:"";}\n' % json.dumps(ATTR)) + js[z:]
    # the ad headline shown on screen decides which hero button drives the sticky bar
    js = js.replace('hb=document.querySelector(".hero .btn")', 'hb=[].slice.call(document.querySelectorAll(".hero .btn")).filter(function(b){return b.offsetParent;})[0]')
    assert 'offsetParent' in js and 'amazon.ca"' not in js
    keys = [v[0] for v in vs[1:]]
    show = '[data-show]:not([data-show="d"]){display:none}' + ''.join('html[data-v="%s"] [data-show="d"]{display:none}html[data-v="%s"] [data-show="%s"]{display:block}' % (k, k, k) for k in keys)
    imgs = {v[0]: A + v[5] + '.webp' for v in vs}
    # only the hero photo that will be shown is preloaded
    head = '(function(){var I=%s,v=new URLSearchParams(location.search).get("v");if(!I[v])v="d";document.documentElement.setAttribute("data-v",v);var l=document.createElement("link");l.rel="preload";l.as="image";l.href=I[v];l.setAttribute("imagesrcset",I[v].replace(".webp","-sm.webp")+" "+(/\\/(ad|n)-/.test(I[v])?720:540)+"w, "+I[v]+" "+(I[v].indexOf("ad-linen")>0?1180:/\\/(ad|n)-/.test(I[v])?1300:1080)+"w");l.setAttribute("imagesizes","(max-width:860px) 100vw, 55vw");document.head.appendChild(l);})();' % json.dumps(imgs)
    main = vol_body(L, t) if t else (gift_body if kind == 'gift' else play_body)(L)
    body = ('<header class="nav"><a class="n" href="%s">The Opening Atlas</a>%s</header><main>%s</main>' % ('/opening-atlas/%s/' % t['slug'] if t else '/opening-atlas/', btn(L, 'top', ' sm', t), main)
            + '<footer><div class="wrap"><div>%s</div><div><a href="/legal.html">%s</a> · <button type="button" class="cklink">Cookies</button> · <a href="mailto:contact@kobhouse.com">contact@kobhouse.com</a></div></div></footer>' % (x['foot'], x['legal'])
            + '<div class="bar"><div class="t"><b>%s</b><span data-price="atlas"></span> · %s</div>%s</div>' % ('N° %s %s' % (t['num'], t['name']) if t else x['bar'], x['hard'], btn(L, 'bar', ' sm', t)) + consent(L))
    out = '''<!doctype html>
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
<meta name="theme-color" content="#F6EEDC">
<link rel="canonical" href="https://kobhouse.com%s">
<link rel="alternate" hreflang="en" href="https://kobhouse.com%s">
<link rel="alternate" hreflang="fr" href="https://kobhouse.com%s">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preload" as="font" type="font/woff2" href="/assets/fonts/%s" crossorigin>
<script>%s</script>
<style>%s</style>
</head>
<body class="%s"%s>
%s
<script>%s</script>
</body>
</html>
''' % (L, E(title), E(desc), E(title), E(desc), A + ('og-%s.png' % t['slug'] if t and os.path.exists(os.path.join(ROOT, 'assets/atlas/og-%s.png' % t['slug'])) else 'og-opening-atlas.png' if t else 'og-sicilian-defence.png'), url, url, en, frp, 'atlas.woff2', head, CSS + show, kind if not t else 'tome', ' data-host="amazon.fr"' if L == 'fr' else '', body, js)
    return base['write'](url, out)


def build(base):
    return [page(L, k, base) for k in ('gift', 'play') for L in ('en', 'fr')] + [page(L, 'tome', base, t) for t in VOLS for L in ('en', 'fr')]
