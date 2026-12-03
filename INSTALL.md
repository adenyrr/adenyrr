# Installation — VOID / Living Infrastructure

## Publication

1. Cloner le dépôt public `adenyrr/adenyrr` (ou le créer s'il n'existe pas).
2. Sauvegarder le README et les anciens workflows avant remplacement. Extraire cette archive à la racine du clone, sans supprimer `.git`. Conserver les anciens fichiers utiles et désactiver les anciens workflows qui réécrivent le README.
3. Vérifier `git status`, puis committer et pousser sur la branche par défaut. GitHub affiche le README du dépôt public portant le nom exact du compte.

```sh
git clone https://github.com/adenyrr/adenyrr.git
cd adenyrr
# Extraire le ZIP ici, puis vérifier les modifications.
git add README.md INSTALL.md config assets scripts templates requirements.txt .github/workflows .gitignore .gitattributes
git diff --cached --stat
# Optionnel : supprimer uniquement les anciens SVG de la V1, devenus inutiles.
# git rm --ignore-unmatch assets/banner-dark.svg assets/banner-light.svg assets/stack-dark.svg assets/stack-light.svg
git commit -m 'feat(profile): VOID living infrastructure'
git push
```

L'interface web accepte aussi les fichiers extraits, mais le clone Git est recommandé pour conserver les chemins, notamment `.github/workflows/`. Ne pas envoyer le ZIP lui-même.

## GitHub Actions

- `Validate profile` vérifie les sorties générées et exécute les tests.
- `Refresh public profile` tourne à 05:23 UTC tous les jours (horaire indicatif) et peut être lancé manuellement depuis Actions. Aucun PAT, secret ou accès à ton infrastructure privée n'est nécessaire.
- Vérifier que les Actions sont autorisées et que `GITHUB_TOKEN` peut écrire dans le dépôt. Les règles de protection de branche peuvent empêcher le push automatique. Ne pas les affaiblir : dans ce cas, régénérer localement ou adapter le workflow pour une PR.
- Le workflow ne commite que si des données publiques changent. La dernière date de push public d'Alyx apparaîtra après la première synchronisation réussie. Le paysage ne représente pas des mesures d'activité. En cas d'échec réseau, les données peuvent rester en cache. Les dates affichées sont celles des pushes publics et non une disponibilité de service.
- Le flux RSS/Atom est facultatif : renseigner une URL HTTPS publique confirmée dans `config/sync.yml` pour afficher les publications. Désactivé par défaut faute de flux vérifié. GitLab n'est pas synchronisé automatiquement.

## Modifier le contenu

| Fichier | Rôle |
| --- | --- |
| `config/profile.yml` | Identité, navigation, principes |
| `config/projects.yml` | Projets publics et projets en développement |
| `config/stack.yml` | Technologies utilisées ou évaluées |
| `config/operations.yml` | Chantiers actuels |
| `config/credentials.yml` | Certifications et badges vérifiables |
| `config/theme.yml` | Palettes VOID clair et sombre |
| `config/sync.yml` | Source de publications facultative |
| `config/public-data.json` | Cache public généré |
| `templates/README.md.j2` | Structure du README |

Le README et les quatre SVG sont générés : éditer les sources plutôt que les fichiers générés. `scripts/void_art.py` dessine une scène continue ; ses variantes `-still` désactivent toutes les animations. Les liens et le texte Markdown qui suivent la scène restent accessibles, même lorsque les textes du SVG sont petits sur mobile.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/generate.py
python scripts/generate.py --check
python -m unittest discover -s scripts -p 'test_*.py'
# Optionnel : récupération de données publiques
python scripts/sync.py
python scripts/generate.py
```

## Réglages manuels du profil

- Display name : `.adenyrr`
- Bio : `Sovereign Systems Operator | Infrastructure, Cloud & Security | Open Source · Privacy · Automation`
- Website : `https://adenyrr.me/`
- Épingler Alyx et les autres projets publics pertinents. Calamares pourra être épinglé après publication. Le README ne modifie pas les épingles ni la bio automatiquement.

## Décisions et limites

- Palette originale proposée, non extraite des CSS du site. Animation décorative CSS intégrée au SVG, sans JavaScript. Le README propose des sources immobiles pour `prefers-reduced-motion` ainsi que des liens directs vers les variantes statiques. GitHub peut filtrer certains attributs de `picture` ; le comportement réel du README doit être vérifié après publication. Aucun contrôle du scroll ni interaction interne au SVG.
- Liens publics et credentials issus du site personnel ; Alyx vérifié sur GitHub. Les projets Calamares et mkvoid sont présentés sans inventer de dépôt. Wisherr est omis en l'absence de lien public confirmé. Aucun statut opérationnel fictif ni données internes.
- Sources : https://adenyrr.me/ ; https://github.com/adenyrr/alyx ; liens Credly dans la configuration. Les autres liens et le contenu du dépôt existant restent à vérifier avant remplacement.
- La génération et les tests locaux ne remplacent pas un test réel des Actions ou du rendu sur GitHub.
