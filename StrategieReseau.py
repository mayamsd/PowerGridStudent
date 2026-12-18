
from Terrain import Terrain, Case

class StrategieReseau:
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        return -1, {}, []

class StrategieReseauManuelle(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        # reseau dessine a la main pour le terrain de la demonstration
        entree = t.get_entree()
        if entree != (9, 17):
            return -1, {}, []

        noeuds = {0: entree}
        numero = {entree: 0}
        arcs = []

        # chemin 1 : de l'entree vers le haut jusqu'au client (4, 17)
        chemin1 = []
        for i in range(9, 3, -1):
            chemin1.append((i, 17))

        # chemin 2 : ligne 7 vers la gauche jusqu'au client (7, 6)
        chemin2 = []
        for j in range(17, 5, -1):
            chemin2.append((7, j))

        # chemin 3 : de (7, 9) vers le haut, puis jusqu'au client (2, 10)
        chemin3 = []
        for i in range(7, 1, -1):
            chemin3.append((i, 9))
        chemin3.append((2, 10))

        for chemin in [chemin1, chemin2, chemin3]:
            for k in range(1, len(chemin)):
                pos = chemin[k]
                if pos not in numero:
                    n = len(noeuds)
                    noeuds[n] = pos
                    numero[pos] = n
                a = numero[chemin[k - 1]]
                b = numero[pos]
                arc = (min(a, b), max(a, b))
                if arc not in arcs:
                    arcs.append(arc)

        return 0, noeuds, arcs

class StrategieReseauAuto(StrategieReseau):
    def configurer(self, t: Terrain) -> tuple[int, dict[int, tuple[int, int]], list[tuple[int, int]]]:
        entree = t.get_entree()
        if entree is None:
            return -1, {}, []

        # le reseau commence par l'entree (noeud numero 0)
        noeuds = {0: entree}
        numero = {entree: 0}
        arcs = []

        # clients qu'il reste a relier
        a_relier = t.get_clients()

        while len(a_relier) > 0:
            # on enleve les clients deja dans le reseau
            reste = []
            for c in a_relier:
                if c not in numero:
                    reste.append(c)
            a_relier = reste
            if len(a_relier) == 0:
                break

            chemin = self.plus_court_chemin(t, numero, a_relier)
            if chemin is None:
                return -1, {}, []

            # on ajoute les cases du chemin au reseau
            for i in range(1, len(chemin)):
                pos = chemin[i]
                if pos not in numero:
                    n = len(noeuds)
                    noeuds[n] = pos
                    numero[pos] = n
                a = numero[chemin[i - 1]]
                b = numero[pos]
                arc = (min(a, b), max(a, b))
                if arc not in arcs:
                    arcs.append(arc)

        return 0, noeuds, arcs

    def plus_court_chemin(self, t, numero, cibles):
        # distance depuis le reseau existant (toutes ses cases sont a distance 0)
        dist = {}
        avant = {}
        a_traiter = []
        for pos in numero:
            dist[pos] = 0
            a_traiter.append(pos)
        fait = []

        while len(a_traiter) > 0:
            # on prend la case la plus proche
            courant = a_traiter[0]
            for p in a_traiter:
                if dist[p] < dist[courant]:
                    courant = p
            a_traiter.remove(courant)

            # si c'est un client, on reconstruit le chemin
            if courant in cibles:
                chemin = [courant]
                while courant in avant:
                    courant = avant[courant]
                    chemin.insert(0, courant)
                return chemin

            fait.append(courant)
            i, j = courant
            for (di, dj) in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                v = (i + di, j + dj)
                if v[0] < 0 or v[0] >= len(t.cases):
                    continue
                if v[1] < 0 or v[1] >= len(t.cases[v[0]]):
                    continue
                if v in fait:
                    continue
                # une ligne coute 1.5 et un noeud coute 1 (ou 2 sur un obstacle)
                cout = 1.5
                if t[v[0]][v[1]] == Case.OBSTACLE:
                    cout += 2
                else:
                    cout += 1
                nouvelle = dist[courant] + cout
                if v not in dist or nouvelle < dist[v]:
                    dist[v] = nouvelle
                    avant[v] = courant
                    if v not in a_traiter:
                        a_traiter.append(v)
        return None