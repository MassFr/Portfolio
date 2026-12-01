# Portfolio de Massimo Feltrin

Site statique (HTML, CSS, JavaScript, sans framework). Les pages sont générées par un script Python.

## Structure

```
index.html            accueil
projets/              liste des projets (filtres)
work/<projet>/        13 études de cas
assets/css, assets/js styles et scripts
assets/img            images (voir étape 1)
tools/build.py        génère toutes les pages
tools/data_*.py       textes des études de cas
tools/fetch_images.py télécharge les images depuis Framer
sitemap.xml, robots.txt, 404.html, .nojekyll
```

## Publication automatique (GitHub Pages)

Le dépôt contient un workflow (`.github/workflows/pages.yml`) qui, à chaque push sur `main` : télécharge les images, génère les pages et publie le site.

Réglages à faire une fois sur GitHub :
1. *Settings → Pages → Source : GitHub Actions*.
2. *Settings → Secrets and variables → Actions → Variables* : ajouter `CONTACT_EMAIL` (adresse affichée sur le site) et, si besoin, `SITE_URL` (domaine perso ; sinon l’adresse github.io est déduite).
3. Pour le bouton « CV (EN) » : déposer le PDF dans `assets/cv/CV-Massimo-Feltrin-EN.pdf` (le bouton n’apparaît que si le fichier existe).

## Mise en ligne à la main

1. **Images** (une seule fois) : `python3 tools/fetch_images.py`
2. **Générer** : `CONTACT_EMAIL=votre@adresse.fr SITE_URL=https://votre-domaine.fr python3 tools/build.py`
   - `SITE_URL` sert aux liens canoniques, au sitemap et aux aperçus de réseaux sociaux.
   - Avec GitHub Pages sans domaine perso : `https://<utilisateur>.github.io/<depot>` (si le dépôt s’appelle `<utilisateur>.github.io`, pas de sous-dossier).
3. **GitHub** : créer le dépôt, pousser le dossier, puis *Settings → Pages → Deploy from a branch → main / (root)*.
4. **Domaine perso** (facultatif) : ajouter un fichier `CNAME` contenant le domaine, puis configurer le DNS chez le registrar.
5. **Search Console** : ajouter la nouvelle URL, envoyer `sitemap.xml`, demander l’indexation de l’accueil.

> Les liens internes sont relatifs : le site fonctionne à la racine d’un domaine ou dans un sous-dossier. Seuls canonical, sitemap et robots utilisent `SITE_URL`.

## Modifier le contenu

- Textes des projets : `tools/data_a.py`, `data_b.py`, `data_c.py`, puis relancer `build.py`.
- Accueil, parcours, certifications : `tools/build.py`.
- Couleurs et typographies : variables en tête de `assets/css/style.css`.
