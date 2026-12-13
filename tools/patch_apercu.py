# © 2026 SAS BELM DEVELOPPEMENT. Tous droits réservés.
# Bouton « Aperçu joueur » (règle 39, fiche convention-apercu-joueur) : écran joueur en lecture seule,
# rien n'est envoyé au relais, rien n'est enregistré dans le navigateur, bandeau « non compté ».
# Appliqué en dernier par build_app.py ; chaque ancre doit être présente une seule fois.

def patch_apercu_joueur(s):
    s = sub(s, "const LS = 'ac_player_' + SID;",
            "const LS = 'ac_player_' + SID, APERCU = H.apercu === '1';", what='ap-flag')
    s = sub(s, "try { me = JSON.parse(localStorage.getItem(LS) || '{}'); sent = JSON.parse(localStorage.getItem(LS + '_s') || '{}'); } catch (e) {}",
            "if (!APERCU) try { me = JSON.parse(localStorage.getItem(LS) || '{}'); sent = JSON.parse(localStorage.getItem(LS + '_s') || '{}'); } catch (e) {}\n"
            "if (APERCU) { me = {pid: 'apercu', n: 'Aperçu joueur', av: ''}; document.title = 'JOUEUR · Aperçu joueur (non compté)'; "
            "document.body.insertAdjacentHTML('afterbegin', '<div id=\"apbanner\" style=\"position:fixed;top:0;left:0;right:0;z-index:200;background:#FF8A3D;color:#111;font-weight:800;text-align:center;padding:10px;border-bottom:3px solid #111\">■ Aperçu joueur · non compté</div>'); "
            "document.body.style.paddingTop = '44px'; }", what='ap-state')
    s = sub(s, "const save = () => { try {", "const save = () => { if (APERCU) return; try {", what='ap-save')
    s = sub(s, "const send = o => relay.post(relay.tP, Object.assign({pid:me.pid}, o));",
            "const send = o => APERCU ? undefined : relay.post(relay.tP, Object.assign({pid:me.pid}, o));", what='ap-send')
    s = sub(s, "const myRec = () => pub && pub.me && pub.me[me.pid];",
            "const myRec = () => APERCU ? (pub ? [0, 0] : null) : pub && pub.me && pub.me[me.pid];", what='ap-myrec')
    s = sub(s, "let RQ = []; try { RQ = JSON.parse(localStorage.getItem(RQK) || '[]'); } catch (e) {}",
            "let RQ = []; if (!APERCU) try { RQ = JSON.parse(localStorage.getItem(RQK) || '[]'); } catch (e) {}", what='ap-rq')
    s = sub(s, "<div style=\"text-align:right\">${r ? `<div class=\"mono\" style=\"font-size:1.3em\"><b>${r[1]}</b> pts</div>",
            "<div style=\"text-align:right\">${APERCU ? '<span class=\"muted\">■ non compté</span>' : r ? `<div class=\"mono\" style=\"font-size:1.3em\"><b>${r[1]}</b> pts</div>", what='ap-topbar')
    s = sub(s, "${B('signal', '⚑ Signaler')}", "${APERCU ? '<button class=\"btn alt\" disabled aria-disabled=\"true\" style=\"opacity:.5\">⚑ Signaler (inactif en aperçu)</button>' : B('signal', '⚑ Signaler')}", what='ap-signal')
    s = sub(s, "if (pub.gen && me.gen !== pub.gen) {", "if (!APERCU && pub.gen && me.gen !== pub.gen) {", what='ap-gen')
    s = sub(s, "window.pick = i => { const k = key(); if (sent[k] !== undefined) return;",
            "window.pick = i => { if (APERCU) return; const k = key(); if (sent[k] !== undefined) return;", what='ap-pick')
    s = sub(s, "window.pickM = (ii, i) => { const k = key();",
            "window.pickM = (ii, i) => { if (APERCU) return; const k = key();", what='ap-pickm')
    s = sub(s, "window.valid = () => {\n", "window.valid = () => {\n  if (APERCU) return;\n", what='ap-valid')
    s = sub(s, "window.validM = () => {\n", "window.validM = () => {\n  if (APERCU) return;\n", what='ap-validm')
    return s

def patch_apercu_tdc(s):
    s = sub(s, "window.projUrl = () => { const u = new URL('classement.html', location.href); u.hash = baseHash(); return u.href; };",
            "window.projUrl = () => { const u = new URL('classement.html', location.href); u.hash = baseHash(); return u.href; };\n"
            r"""window.apercuJoueur = () => {
  let o = document.getElementById('apov');
  if (!o) { o = document.createElement('div'); o.id = 'apov'; o.style.cssText = 'position:fixed;inset:0;background:rgba(0,0,0,.75);z-index:500;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px';
    o.innerHTML = '<div style="display:flex;gap:8px;align-items:center"><b>Aperçu joueur · non compté</b><button class="btn alt sm" onclick="document.getElementById(\'apov\').remove()">Fermer</button></div><iframe id="apfr" style="width:375px;height:80vh;border:2px solid #FF8A3D;border-radius:12px;background:#050A14"></iframe>';
    document.body.appendChild(o); }
  const u = new URL('joueur.html', location.href); u.hash = baseHash() + '&apercu=1'; document.getElementById('apfr').src = u.href;
};""", what='ap-tdc-fn')
    s = sub(s, "<button class=\"btn alt sm\" onclick=\"window.open(projUrl(),'_blank')\">Ouvrir le classement projeté ↗</button>",
            "<button class=\"btn alt sm\" onclick=\"window.apercuJoueur()\">Aperçu joueur</button><button class=\"btn alt sm\" onclick=\"window.open(projUrl(),'_blank')\">Ouvrir le classement projeté ↗</button>", what='ap-tdc-btn')
    return s
