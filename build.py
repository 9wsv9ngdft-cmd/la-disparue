"""Assemble index.html : insère les deux textes (dossier textes/) dans src/index.src.html.

Usage : python3 build.py
Les textes ne sont jamais modifiés : ils sont copiés tels quels.
"""
from pathlib import Path

ici = Path(__file__).parent
gabarit = (ici / "src" / "index.src.html").read_text(encoding="utf-8")
textes = {
    "<!--ORIGINALE-->": ici / "textes" / "version-originale.md",
    "<!--CORRIGEE-->": ici / "textes" / "version-corrigee.md",
    "<!--NOIR-->": ici / "textes" / "version-film-noir.md",
}
for marque, chemin in textes.items():
    contenu = chemin.read_text(encoding="utf-8")
    if "</script" in contenu.lower():
        raise SystemExit(f"{chemin.name} contient '</script' : impossible de l'intégrer.")
    gabarit = gabarit.replace(marque, contenu.strip())

(ici / "index.html").write_text(gabarit, encoding="utf-8")
print("index.html généré")
