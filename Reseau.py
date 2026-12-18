from Terrain import Terrain, Case
from StrategieReseau import StrategieReseau, StrategieReseauAuto

class Reseau:
    def __init__(self):
        self.strat = StrategieReseauAuto()
        self.noeuds = {}
        self.arcs = []

        self.noeud_entree = -1

    def definir_entree(self, n: int) -> None:
        if n in self.noeuds.keys():
            self.noeud_entree = n
        else:
            self.noeud_entree = -1

    def ajouter_noeud(self, n: int, coords: tuple[int, int]):
        if n >= 0:
            self.noeuds[n] = coords

    def ajouter_arc(self, n1: int, n2: int) -> None:
        if n1 > n2:
            tmp = n2
            n2 = n1
            n1 = tmp
        if n1 not in self.noeuds.keys() or n2 not in self.noeuds.keys():
            return
        if (n1, n2) not in self.arcs:
            self.arcs.append((n1, n2))

    def set_strategie(self, strat: StrategieReseau):
        self.strat = strat

    def valider_reseau(self) -> bool:
        # il faut une entree qui existe
        if self.noeud_entree not in self.noeuds:
            return False
        # chaque arc doit relier deux cases voisines
        for (n1, n2) in self.arcs:
            if n1 not in self.noeuds or n2 not in self.noeuds:
                return False
            l1, c1 = self.noeuds[n1]
            l2, c2 = self.noeuds[n2]
            if abs(l1 - l2) + abs(c1 - c2) != 1:
                return False
        # tous les noeuds doivent etre relies a l'entree
        visites = [self.noeud_entree]
        a_voir = [self.noeud_entree]
        while len(a_voir) > 0:
            n = a_voir.pop()
            for (n1, n2) in self.arcs:
                if n1 == n and n2 not in visites:
                    visites.append(n2)
                    a_voir.append(n2)
                if n2 == n and n1 not in visites:
                    visites.append(n1)
                    a_voir.append(n1)
        return len(visites) == len(self.noeuds)

    def valider_distribution(self, t: Terrain) -> bool:
        if not self.valider_reseau():
            return False
        # l'entree du reseau doit etre sur l'entree du terrain
        entree = t.get_entree()
        if entree is None or self.noeuds[self.noeud_entree] != entree:
            return False
        # chaque client doit avoir un noeud
        positions = list(self.noeuds.values())
        for c in t.get_clients():
            if c not in positions:
                return False
        return True

    def configurer(self, t: Terrain):
        self.noeud_entree, self.noeuds, self.arcs  = self.strat.configurer(t)

    def afficher(self) -> None:
        print("Entree :", self.noeud_entree)
        print("Noeuds :")
        for n in self.noeuds:
            print("  ", n, self.noeuds[n])
        print("Arcs :")
        for a in self.arcs:
            print("  ", a)

    def afficher_avec_terrain(self, t: Terrain) -> None:
        for ligne, l in enumerate(t.cases):
            for colonne, c in enumerate(l):
                if (ligne, colonne) not in self.noeuds.values():
                    if c == Case.OBSTACLE:
                        print("X", end="")
                    if c == Case.CLIENT:
                        print("C", end="")
                    if c == Case.VIDE:
                        print("~", end="")
                    if c == Case.ENTREE:
                        print("E", end="")
                    else:
                        print(" ", end="")
                else:
                    if c == Case.OBSTACLE:
                        print("T", end="")
                    if c == Case.CLIENT:
                        print("C", end="")
                    if c == Case.VIDE:
                        print("+", end="")
                    if c == Case.ENTREE:
                        print("E", end="")
                    else:
                        print(" ", end="")
            print()

    def calculer_cout(self, t: Terrain) -> float:
        cout = 0
        for _ in self.arcs:
            cout += 1.5
        for n in self.noeuds.values():
            if t[n[0]][n[1]] == Case.OBSTACLE:
                cout += 2
            else:
                cout += 1
        return cout
