# Deep Geothermal Lab — Hesse

Compagnon du TD M1 non noté sur le Rotliegend du Hessisches Ried. Prospect fictif : aucune donnée propriétaire Vulcan. Les étudiants réalisent les calculs et les tracés eux-mêmes, sur papier ou avec leur outil habituel. Le PDF de sujet original est fourni dans l'application. Aucun corrigé ni courbe calculée dans l'interface, pas de score.

## Déployer sur Streamlit Community Cloud

1. Créer un dépôt GitHub, par exemple `deep-geothermal-lab`.
2. Décompresser l'archive et déposer **le contenu** du dossier à la racine du dépôt (y compris `.streamlit` et `.github` si possible).
3. Ouvrir https://share.streamlit.io/ et créer une application à partir du dépôt, branche `main`, fichier `app.py`. Python 3.11 recommandé.
4. Partager l'URL de l'application sur Moodle. Aucune clé API ni base de données requise.

En local : `pip install -r requirements.txt`, puis `streamlit run app.py`.

## Pédagogie

- Six modules correspondant au TD du jour : thermique, Heat in Place, incertitudes, doublet, demande/lithium et recherche bibliographique.
- Données de départ, schémas conceptuels, grilles vierges (PDF de trois pages téléchargeable).
- Saisie manuelle des résultats et bouton de vérification par module. Les retours correspondent uniquement aux dernières valeurs soumises. Valider avant de changer d'onglet.
- Vert : écart relatif ≤ 3 % ; orange : > 3 % et ≤ 15 % ; rouge : > 15 %. Les nombres entiers de doublets sont vérifiés exactement. Format numérique invalide : message distinct.
- Aucune valeur cible, écart exact, formule résolue ou réponse automatique affichée dans l'interface. Les calculs de référence figurent cependant dans le code Python : un dépôt public n'est pas un dispositif de contrôle d'examen.
- Le rendu PDF demeure obligatoire et est construit par les étudiants, puis déposé sur Moodle. L'application n'envoie aucune donnée. La session conserve les saisies validées pendant la navigation, mais pas après fermeture ou redémarrage.

## Structure

`app.py` interface ; `model.py` référentiel SI et validation ; `visuals.py` schémas et grilles ; `sujet_TD.pdf` sujet original ; `test_model.py` tests ; `.streamlit/config.toml` thème.

## Vérification

`pip install pytest` puis `python -m pytest -q`. Les paramètres et unités reprennent le TD papier : température centrale 162 °C, référence 70 °C, facteur de récupération 10 %, débit de 80 L/s, durée 30 ans, etc. Les modèles sont pédagogiques (milieu homogène, écoulement radial stationnaire, aucune simulation dynamique de percée thermique). Les références de départ du sujet original sont conservées ; les liens externes ne sont pas indispensables au fonctionnement de l'application.
