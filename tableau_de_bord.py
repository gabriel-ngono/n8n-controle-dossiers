# -*- coding: utf-8 -*-
"""Génère tableau_de_bord.html à partir du journal de suivi (suivi/*.json écrit par le workflow n8n)."""
import json, pathlib, collections, html
ICI = pathlib.Path(__file__).parent
lignes = []
for f in sorted((ICI / "suivi").glob("controle_*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    lignes.append(d[0] if isinstance(d, list) else d)
n = len(lignes)
complets = sum(1 for l in lignes if l["statut"] == "COMPLET")
manques = collections.Counter(m for l in lignes for m in l["elements_manquants"])
MINUTES_MANUELLES = 5  # hypothèse : temps d'une vérification + relance à la main
def carte(titre, valeur, note=""):
    return f'<div class="carte"><div class="v">{valeur}</div><div class="t">{titre}</div><div class="n">{note}</div></div>'
barres = "".join(f'<tr><td style="width:28%">{html.escape(k)}</td><td style="width:64%"><div class="barre" style="width:{v/n*100:.0f}%"></div></td><td>{v}</td></tr>'
                 for k, v in manques.most_common())
hist = "".join(f'<tr><td>{l["controle_le"][:16].replace("T"," ")}</td><td>{html.escape(str(l["informations_extraites"].get("nom") or "—"))}</td>'
               f'<td class="{l["statut"].lower()}">{l["statut"]}</td><td>{html.escape(", ".join(l["elements_manquants"]) or "—")}</td></tr>'
               for l in reversed(lignes))
page = f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Tableau de bord – contrôle des dossiers</title><style>
body{{font-family:'Segoe UI',Arial,sans-serif;background:#f6f1e9;color:#1E2230;margin:0;padding:24px 32px}}
h1{{margin:0 0 4px;font-size:22px}}.sous{{color:#6b6458;margin-bottom:18px}}
.cartes{{display:flex;gap:14px;margin-bottom:22px}}.carte{{flex:1;background:#1E2230;color:#fff;border-bottom:4px solid #B8925F;padding:14px 16px;border-radius:6px}}
.carte .v{{font-size:28px;font-weight:700}}.carte .t{{color:#E8D5B9}}.carte .n{{font-size:12px;color:#b9b1a3}}
.bloc{{background:#fff;border-radius:6px;padding:14px 18px;margin-bottom:18px}}h2{{font-size:16px;margin:0 0 10px}}
table{{width:100%;border-collapse:collapse;font-size:14px}}td,th{{padding:6px 8px;border-bottom:1px solid #eee;text-align:left}}
.barre{{height:12px;background:#B8925F;border-radius:3px}}.complet{{color:#2e7d4f;font-weight:700}}.incomplet{{color:#a4561a;font-weight:700}}
</style></head><body>
<h1>Tableau de bord – contrôle de complétude des dossiers</h1>
<div class="sous">Généré à partir du journal du workflow n8n · {n} contrôles</div>
<div class="cartes">{carte("dossiers contrôlés", n)}{carte("dossiers complets", f"{complets/n*100:.0f} %" if n else "—", f"{complets} sur {n}")}
{carte("relances préparées", n - complets, "à valider par un humain")}{carte("temps gagné estimé", f"{n*MINUTES_MANUELLES} min", f"hypothèse : {MINUTES_MANUELLES} min par dossier à la main")}</div>
<div class="bloc"><h2>Éléments manquants les plus fréquents</h2><table>{barres}</table></div>
<div class="bloc"><h2>Derniers contrôles</h2><table><tr><th>Date (UTC)</th><th>Client</th><th>Statut</th><th>Éléments manquants</th></tr>{hist}</table></div>
</body></html>"""
(ICI / "tableau_de_bord.html").write_text(page, encoding="utf-8")
print(f"tableau_de_bord.html : {n} contrôles, {complets} complets")
