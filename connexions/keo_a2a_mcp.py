#!/usr/bin/env python3
"""Passerelle MCP (STDIO) vers l'agent A2A KEO-UDVI-EBP. Bibliothèque standard, Python 3.8+.

Deux outils : keo_a2a_statut (public) et keo_a2a_demander (clé KEO_A2A_CLE).
La clé est lue dans l'environnement ; elle n'est ni affichée ni enregistrée.
Seules les deux adresses KEO ci-dessous sont appelées.
"""
import json
import os
import sys
import urllib.error
import urllib.request
import uuid

HOTES = ("https://keo-udvi-ebp-a2a.onrender.com", "https://kintsugiethosomni-keo-udvi-ebp-a2a.hf.space")
MAX = 4000
VERSIONS = ("2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05")
OUTILS = [
    {"name": "keo_a2a_statut",
     "description": "État public de l'agent A2A KEO : version du maître, carte de l'agent. Sans clé, sans donnée transmise.",
     "inputSchema": {"type": "object", "properties": {}, "additionalProperties": False},
     "annotations": {"readOnlyHint": True, "openWorldHint": True}},
    {"name": "keo_a2a_demander",
     "description": "Envoie une demande générale à l'agent A2A KEO, par exemple « /ms060 ». Demande une clé d'accès. "
                    "Le message part vers Render et, en cas d'échec, vers Hugging Face. "
                    "Ne jamais transmettre de donnée personnelle ou de santé. Pas un service d'urgence : en cas de "
                    "crise, répondre directement à la personne sans utiliser cet outil.",
     "inputSchema": {"type": "object", "required": ["message"], "additionalProperties": False, "properties": {
         "message": {"type": "string", "minLength": 1, "maxLength": MAX},
         "contexte": {"type": "string", "description": "contextId renvoyé au tour précédent."}}},
     "annotations": {"readOnlyHint": False, "openWorldHint": True}},
]


class SansRedirection(urllib.request.HTTPRedirectHandler):
    """Une redirection emporterait la clé vers une autre adresse : elle est refusée."""

    def redirect_request(self, *a, **k):
        return None


OUVREUR = urllib.request.build_opener(SansRedirection)


def appel(url, corps=None):
    entetes = {"User-Agent": "KEO-Client/1.0", "Accept": "application/json"}
    donnees = None
    if corps is not None:
        donnees = json.dumps(corps).encode("utf-8")
        entetes.update({"Content-Type": "application/json", "A2A-Version": "1.0"})
        cle = os.environ.get("KEO_A2A_CLE", "").strip()
        if cle:
            entetes["Authorization"] = "Bearer " + cle
    with OUVREUR.open(urllib.request.Request(url, donnees, entetes), timeout=75) as r:
        return json.loads(r.read(2_000_000).decode("utf-8"))


def statut():
    lignes, ok = [], False
    for h in HOTES:
        try:
            s, c = appel(h + "/health"), appel(h + "/.well-known/agent-card.json")
            ok = True
            lignes.append(f"{h} : {s.get('statut')} ; agent {c.get('name')} {c.get('version')} ; "
                          f"maître conforme : {'oui' if s.get('maitre_conforme') else 'non'} ; heure {s.get('heure_utc')}")
        except (OSError, ValueError) as e:
            lignes.append(f"{h} : pas de réponse ({type(e).__name__})")
    lignes.append("Clé d'accès : " + ("présente" if os.environ.get("KEO_A2A_CLE", "").strip() else "absente (KEO_A2A_CLE)"))
    return "\n".join(lignes), not ok


def demander(message, contexte=None):
    if not isinstance(message, str) or not message.strip() or len(message) > MAX:
        return f"Le message doit contenir de 1 à {MAX} caractères.", True
    if not os.environ.get("KEO_A2A_CLE", "").strip():
        return "Clé d'accès absente (variable KEO_A2A_CLE). Rien n'a été envoyé. Ne jamais écrire la clé dans la conversation.", True
    m = {"messageId": uuid.uuid4().hex, "role": "ROLE_USER", "parts": [{"text": message}]}
    if contexte:
        m["contextId"] = str(contexte)[:200]
    erreurs = []
    # Un contexte n'existe que sur l'hôte qui l'a créé : il est préfixé par le numéro de l'hôte.
    hotes = list(enumerate(HOTES))
    if contexte and str(contexte)[:2] in ("0:", "1:"):
        hotes = [hotes[int(str(contexte)[0])]]
        m["contextId"] = str(contexte)[2:200]
    for n, h in hotes:
        try:
            r = appel(h + "/", {"jsonrpc": "2.0", "id": 1, "method": "SendMessage", "params": {"message": m}})
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                erreurs.append(f"{h} : accès refusé. Il faut une clé valide dans la variable KEO_A2A_CLE. "
                               "Ne jamais l'écrire dans la conversation.")
            else:
                erreurs.append(f"{h} : erreur HTTP {e.code}")
            continue
        except (OSError, ValueError) as e:
            erreurs.append(f"{h} : pas de réponse ({type(e).__name__})")
            continue
        if "error" in r:
            erreurs.append(f"{h} : {str(r['error'].get('message'))[:200]}")
            continue
        res = r.get("result", {})
        rep = res.get("message") or res.get("task", {}).get("status", {}).get("message") or {}
        texte = "\n".join(p["text"] for p in rep.get("parts", []) if "text" in p)
        if texte:
            return f"{texte}\n\n[agent : {h} ; contexte : {n}:{rep.get('contextId', '')}]", False
        erreurs.append(f"{h} : réponse vide")
    return "\n".join(erreurs), True


def traiter(req):
    m, p = req.get("method"), req.get("params") or {}
    if m == "initialize":
        v = p.get("protocolVersion")
        return {"protocolVersion": v if v in VERSIONS else VERSIONS[0], "capabilities": {"tools": {}},
                "serverInfo": {"name": "keo-a2a", "version": "15.9.2"}}
    if m == "ping":
        return {}
    if m == "tools/list":
        return {"tools": OUTILS}
    if m == "tools/call":
        a = p.get("arguments") or {}
        if p.get("name") == "keo_a2a_statut":
            t, err = statut()
        elif p.get("name") == "keo_a2a_demander":
            t, err = demander(a.get("message"), a.get("contexte"))
        else:
            raise KeyError("outil inconnu")
        return {"content": [{"type": "text", "text": t}], "isError": err}
    raise LookupError("méthode inconnue")


def main():
    for flux in (sys.stdin, sys.stdout):
        flux.reconfigure(encoding="utf-8")
    for ligne in sys.stdin:
        if not ligne.strip():
            continue
        rep = {"jsonrpc": "2.0", "id": None}
        try:
            req = json.loads(ligne)
            if not isinstance(req, dict):
                raise ValueError
            if "id" not in req:
                continue
            rep["id"] = req["id"]
            rep["result"] = traiter(req)
        except KeyError as e:
            rep["error"] = {"code": -32602, "message": str(e.args[0])}
        except LookupError as e:
            rep["error"] = {"code": -32601, "message": str(e)}
        except ValueError:
            rep["error"] = {"code": -32700, "message": "JSON invalide"}
        except Exception as e:  # le serveur reste en service, sans divulguer de détail
            rep["error"] = {"code": -32603, "message": type(e).__name__}
        print(json.dumps(rep, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
