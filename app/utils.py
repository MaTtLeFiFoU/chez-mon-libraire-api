import httpx
from typing import Optional, List, Dict
import re
from bs4 import BeautifulSoup


async def fetch_shoplist_html(ean: str, timeout: float = 10.0) -> str:
    """
    Récupère le HTML de shoplist pour un EAN donné.

    Appelle: https://www.chez-mon-libraire.fr/getshoplist_html.php
    Paramètres: `gencod`=<ean>, `type_recup`=1

    Retourne le contenu HTML en texte. Lève `httpx.HTTPError` si la requête échoue.
    """
    url = "https://www.chez-mon-libraire.fr/getshoplist_html.php"
    params = {"gencod": ean, "type_recup": "1"}
    async with httpx.AsyncClient(timeout=timeout) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        return resp.text


def parse_shoplist_html(html: str) -> List[Dict[str, Optional[str]]]:
    """
    Parse le HTML retourné par `fetch_shoplist_html` et extrait les éléments
    `li.bloc_detail_lib`.

    Pour chaque `li.bloc_detail_lib` renvoie un dict contenant:
      - `name`: nom de la librairie (tentative: premier heading/strong ou première ligne)
      - `postal_code`: code postal trouvé dans le texte (5 chiffres)
      - `text`: texte complet (concaténé)

    Retourne une liste (potentiellement vide) de dicts.
    """
    soup = BeautifulSoup(html, "html.parser")
    results: List[Dict[str, Optional[str]]] = []
    for li in soup.select("li.bloc_detail_lib"):
        raw = li.get_text("\n", strip=True)
        # name: préférer un heading ou strong si présent
        name_tag = li.find(["h1", "h2", "h3", "h4", "strong"])
        if name_tag and name_tag.get_text(strip=True):
            name = name_tag.get_text(strip=True)
        else:
            lines = [ln for ln in (l.strip() for l in raw.split("\n")) if ln]
            name = lines[0] if lines else None

        # code postal: chercher 5 chiffres isolés
        m = re.search(r"\b(\d{5})\b", raw)
        postal_code = m.group(1) if m else None

        results.append({"name": name, "postal_code": postal_code, "text": raw})

    return results
