# Préparation de Google Drive MCP

Ce dépôt **prépare** la connexion ; il ne la réalise pas et ne contient aucun identifiant d'accès.

## Ce qui est fourni
- `config/drive.example.json` : identifiants de dossiers du Drive du professeur, repris de `SKILL.md` (ce ne sont pas des secrets).
- `.mcp.json.example` : modèle de déclaration d'un serveur MCP `google-drive`, avec `<URL_DU_SERVEUR_MCP_GOOGLE_DRIVE>` à remplacer et un jeton lu dans la variable d'environnement `GDRIVE_MCP_TOKEN`.
- `python -m maths_ai_team drive-check` : valide la structure et détecte tout secret écrit en clair.

## Ce que vous devez faire (non fait ici)
1. Choisir le serveur MCP Google Drive à utiliser (celui de votre compte Claude, ou un serveur de votre choix) et noter son URL et son mode d'authentification.
2. Copier `.mcp.json.example` en `.mcp.json` (ignoré par git), renseigner l'URL ; fournir le jeton **uniquement** par variable d'environnement de l'environnement cloud, jamais dans un fichier du dépôt.
3. Dans Claude Code, vérifier la présence du serveur avec `/mcp`, puis tester une lecture simple.
4. Lancer `python -m maths_ai_team drive-check`.

## Règles (issues du skill)
- Originaux du professeur en **lecture seule** ; on travaille sur des copies et on crée de nouveaux fichiers.
- Outils attendus par les fiches : `search_files`, `read_file_content`, `download_file_content`.
- Les agents `maths-bibliotheque` et `maths-feuille-de-route` n'ont pas de liste d'outils restreinte afin d'hériter des outils MCP du serveur.
- Sans Drive : `mission create --sans-drive` ; les fichiers sources sont alors à joindre.
