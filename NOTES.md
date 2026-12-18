# Notes de développement

## Stratégie automatique
Algorithme glouton avec plus court chemin multi-sources (Dijkstra).
Le réseau part de l'entrée, puis on relie le client le plus proche à tout le réseau existant.

## Stratégie manuelle
Réseau dessiné à la main pour le terrain de démonstration (entrée en (9, 17)).
Coût obtenu : 56,0 M€, contre 58,5 M€ pour l'automatique.

## Tests
python -m unittest -v 