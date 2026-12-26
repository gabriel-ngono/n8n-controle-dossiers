# -*- coding: utf-8 -*-
"""Jeu de tests de non-régression : envoie chaque dossier au workflow et compare au résultat attendu."""
import json, pathlib, time, urllib.request
ICI = pathlib.Path(__file__).parent
URL = "http://localhost:5678/webhook/controle-dossier"
cas = json.loads((ICI / "tests" / "cas.json").read_text(encoding="utf-8"))
reussis = 0
for c in cas:
    texte = (ICI / "tests" / c["fichier"]).read_text(encoding="utf-8")
    t = time.time()
    req = urllib.request.Request(URL, data=json.dumps({"texte": texte, "pieces": c["pieces"]}).encode(),
                                 headers={"Content-Type": "application/json"})
    r = json.loads(urllib.request.urlopen(req, timeout=400).read())
    ok = r["statut"] == c["statut"] and sorted(r["elements_manquants"]) == sorted(c["manquants"])
    reussis += ok
    print(f"{'OK ' if ok else 'ÉCHEC'} {c['fichier']:<28} {r['statut']:<10} {time.time()-t:5.1f} s"
          + ("" if ok else f"  attendu {c['manquants']}, obtenu {r['elements_manquants']}"))
print(f"\n{reussis}/{len(cas)} tests réussis")
