
import time
import os

class Noeud:
    """Représente un nœud d'un arbre 4-aire"""
    def __init__(self, valeur):
        if len(valeur) > 20:
            raise ValueError("La valeur doit faire au plus 20 caractères")
        self.valeur = valeur
        self.enfants = []
        self.parent = None
    
    def ajouter_enfant(self, enfant):
        if len(self.enfants) < 4:
            enfant.parent = self
            self.enfants.append(enfant)
            return True
        return False
    
    def est_feuille(self):
        return len(self.enfants) == 0

class Arbre4Aire:
    """Représente un arbre 4-aire avec toutes les opérations demandées"""
    
    def __init__(self):
        self.racine = None
        self.nombre_noeuds = 0
    
    # =============== CONSTRUCTIONS D'EXEMPLES ===============
    
    def constArbre1(self):
        """Construction d'un arbre exemple 1 : structure de répertoires"""
        print("\nConstruction de l'arbre exemple 1...")
        
        self.racine = Noeud("C:")
        self.nombre_noeuds = 1
        
        # Niveau 1
        prog = Noeud("Programmes")
        users = Noeud("Utilisateurs")
        windows = Noeud("Windows")
        docs = Noeud("Documents")
        
        self.racine.enfants = [prog, users, windows, docs]
        for e in self.racine.enfants:
            e.parent = self.racine
        self.nombre_noeuds += 4
        
        # Niveau 2
        python = Noeud("Python")
        java = Noeud("Java")
        vscode = Noeud("VSCode")
        prog.enfants = [python, java, vscode]
        
        jean = Noeud("Jean")
        marie = Noeud("Marie")
        users.enfants = [jean, marie]
        
        system = Noeud("System32")
        temp = Noeud("Temp")
        windows.enfants = [system, temp]
        
        travail = Noeud("Travail")
        perso = Noeud("Personnel")
        docs.enfants = [travail, perso]
        
        self.nombre_noeuds += 9
        
        # Niveau 3
        telecharg = Noeud("Telechargements")
        mesdocs = Noeud("MesDocuments")
        jean.enfants = [telecharg, mesdocs]
        
        photos = Noeud("Photos")
        videos = Noeud("Videos")
        marie.enfants = [photos, videos]
        
        projets = Noeud("Projets")
        rapports = Noeud("Rapports")
        travail.enfants = [projets, rapports]
        
        self.nombre_noeuds += 6
        
        print(f"Arbre construit avec {self.nombre_noeuds} nœuds")
        self.afficher_profondeur()
        
        print("\n=== ARBRE EXEMPLE 1 ===")
        print("Structure de l'arbre pour référence:")
        print("C:")
        print("  ├─ Programmes")
        print("  │   ├─ Python")
        print("  │   ├─ Java")
        print("  │   └─ VSCode")
        print("  ├─ Utilisateurs")
        print("  │   ├─ Jean")
        print("  │   │   ├─ Telechargements")
        print("  │   │   └─ MesDocuments")
        print("  │   └─ Marie")
        print("  │       ├─ Photos")
        print("  │       └─ Videos")
        print("  ├─ Windows")
        print("  │   ├─ System32")
        print("  │   └─ Temp")
        print("  └─ Documents")
        print("      ├─ Travail")
        print("      │   ├─ Projets")
        print("      │   └─ Rapports")
        print("      └─ Personnel")
        
        return self.racine
    
    def constArbre2(self):
        """Construction d'un arbre exemple 2 : presque complet"""
        print("\nConstruction de l'arbre exemple 2...")
        
        self.racine = Noeud("R0")
        self.nombre_noeuds = 1
        
        noeuds = [self.racine]
        valeur = 1
        
        while len(noeuds) < 20 and valeur < 30:
            for parent in noeuds[:]:
                if len(parent.enfants) < 4 and valeur < 30:
                    nouveau = Noeud(f"N{valeur}")
                    parent.ajouter_enfant(nouveau)
                    noeuds.append(nouveau)
                    valeur += 1
                    self.nombre_noeuds += 1
        
        print(f"Arbre construit avec {self.nombre_noeuds} nœuds")
        self.afficher_profondeur()
        return self.racine
    
    def constArbre3(self, taille):
        """Construction d'un arbre aléatoire pour tests"""
        print(f"\nConstruction d'un arbre aléatoire de taille {taille}...")
        
        if taille <= 0:
            return None
            
        self.racine = Noeud("Racine")
        self.nombre_noeuds = 1
        noeuds = [self.racine]
        
        for i in range(1, taille):
            parents_dispo = []
            for n in noeuds:
                if len(n.enfants) < 4:
                    parents_dispo.append(n)
            
            if not parents_dispo:
                break
                
            parent = parents_dispo[0]
            nouveau = Noeud(f"N{i}")
            parent.ajouter_enfant(nouveau)
            noeuds.append(nouveau)
            self.nombre_noeuds += 1
        
        print(f"Arbre construit avec {self.nombre_noeuds} nœuds")
        return self.racine
    
    # =============== AFFICHAGE ===============
    
    def afficher_profondeur(self, noeud=None, niveau=0):
        """Affiche l'arbre en profondeur - Complexité O(n)"""
        if noeud is None:
            noeud = self.racine
            
        if noeud is None:
            print("Arbre vide")
            return
        
        indentation = "  " * niveau
        print(f"{indentation}└─ {noeud.valeur}")
        
        for enfant in noeud.enfants:
            self.afficher_profondeur(enfant, niveau + 1)
    
    def afficher_largeur(self):
        """Affiche l'arbre en largeur - Complexité O(n)"""
        if self.racine is None:
            print("Arbre vide")
            return
        
        niveau = 0
        file = [self.racine]
        
        while file:
            print(f"\nNiveau {niveau}: ", end="")
            nouvelle_file = []
            
            for noeud in file:
                print(f"{noeud.valeur} ", end="")
                nouvelle_file.extend(noeud.enfants)
            
            file = nouvelle_file
            niveau += 1
        print()
    
    # =============== OPÉRATIONS DE BASE ===============
    
    def hauteur(self, noeud=None):
        """Calcule la hauteur de l'arbre - Complexité O(n)"""
        if noeud is None:
            noeud = self.racine
            
        if noeud is None:
            return 0
            
        if noeud.est_feuille():
            return 1
            
        hauteur_max = 0
        for enfant in noeud.enfants:
            h = self.hauteur(enfant)
            if h > hauteur_max:
                hauteur_max = h
                
        return hauteur_max + 1
    
    def rechercher(self, valeur, noeud=None):
        """Recherche un nœud - Complexité O(n)"""
        if noeud is None:
            noeud = self.racine
            
        if noeud is None:
            return None
            
        if noeud.valeur == valeur:
            return noeud
            
        for enfant in noeud.enfants:
            resultat = self.rechercher(valeur, enfant)
            if resultat is not None:
                return resultat
                
        return None
    
    def chemin(self, a, b):
        """Trouve le chemin entre deux nœuds - Complexité O(h)"""
        noeud_a = self.rechercher(a)
        noeud_b = self.rechercher(b)
        
        if noeud_a is None or noeud_b is None:
            print(f"Erreur: un des nœuds {a} ou {b} n'existe pas")
            return None
            
        ancetres_a = []
        courant = noeud_a
        while courant:
            ancetres_a.append(courant)
            courant = courant.parent
        
        ancetres_b = []
        courant = noeud_b
        while courant:
            ancetres_b.append(courant)
            courant = courant.parent
        
        i = len(ancetres_a) - 1
        j = len(ancetres_b) - 1
        
        while i >= 0 and j >= 0 and ancetres_a[i] == ancetres_b[j]:
            i -= 1
            j -= 1
        
        chemin_noeuds = ancetres_a[:i+1]
        chemin_noeuds.extend(reversed(ancetres_b[:j+1]))
        
        # Afficher le chemin avec le format demandé
        if chemin_noeuds:
            valeurs = [noeud.valeur for noeud in chemin_noeuds]
            resultat = "Noeud " + " - Noeud ".join(valeurs)
            print(f"\nChemin de {a} à {b}:")
            print(resultat)
        else:
            print("Chemin vide")
        
        return chemin_noeuds
    
    def inserer(self, info_a, info_b):
        """Insère un nœud a comme enfant de b - Complexité O(n)"""
        if len(info_a) > 20:
            print("Erreur: valeur trop longue")
            return False
            
        parent = self.rechercher(info_b)
        if parent is None:
            print(f"Erreur: parent {info_b} non trouvé")
            return False
            
        if len(parent.enfants) >= 4:
            print(f"Erreur: {info_b} a déjà 4 enfants")
            return False
            
        nouveau = Noeud(info_a)
        parent.ajouter_enfant(nouveau)
        self.nombre_noeuds += 1
        print(f"\n{info_a} inséré sous {info_b}")
        print("Arbre après insertion:")
        self.afficher_profondeur()
        return True
    
    def modifier(self, ancien, nouveau):
        """Modifie un nœud - Complexité O(n)"""
        if len(nouveau) > 20:
            print("Erreur: valeur trop longue")
            return False
            
        noeud = self.rechercher(ancien)
        if noeud is None:
            print(f"Erreur: {ancien} non trouvé")
            return False
            
        noeud.valeur = nouveau
        print(f"\n{ancien} modifié en {nouveau}")
        print("Arbre après modification:")
        self.afficher_profondeur()
        return True
    
    def supprimer(self, valeur):
        """Supprime un nœud - Complexité O(n)"""
        noeud = self.rechercher(valeur)
        if noeud is None:
            print(f"Erreur: {valeur} non trouvé")
            return False
            
        if noeud == self.racine:
            if noeud.est_feuille():
                self.racine = None
                self.nombre_noeuds = 0
                print(f"\nRacine {valeur} supprimée")
            else:
                print("\nImpossible de supprimer la racine avec enfants")
                return False
                
        elif noeud.est_feuille():
            parent = noeud.parent
            parent.enfants.remove(noeud)
            self.nombre_noeuds -= 1
            print(f"\nFeuille {valeur} supprimée")
            print("Arbre après suppression:")
            self.afficher_profondeur()
            
        else:
            parent = noeud.parent
            for enfant in noeud.enfants:
                enfant.parent = parent
                parent.enfants.append(enfant)
            parent.enfants.remove(noeud)
            self.nombre_noeuds -= 1
            print(f"\nNœud interne {valeur} supprimé")
            print("Arbre après suppression:")
            self.afficher_profondeur()
        
        return True
    
    def afficher_sous_arbre(self, racine_valeur):
        """Affiche un sous-arbre - Complexité O(m)"""
        racine = self.rechercher(racine_valeur)
        if racine is None:
            print(f"Erreur: {racine_valeur} non trouvée")
            return
            
        print(f"\nSous-arbre de {racine_valeur}:")
        self.afficher_profondeur(racine)
    
    # =============== OPÉRATIONS AVANCÉES ===============
    
    def est_complet(self, noeud=None, niveau=0, hauteur_calculée=None):
        """Vérifie si l'arbre est complet - Complexité O(n)"""
        if noeud is None:
            noeud = self.racine
            
        if noeud is None:
            return True, 0
            
        if hauteur_calculée is None:
            hauteur_calculée = self.hauteur(noeud)
        
        if noeud.est_feuille():
            return (niveau == hauteur_calculée - 1), hauteur_calculée
        
        nb_enfants = len(noeud.enfants)
        
        if niveau < hauteur_calculée - 2 and nb_enfants != 4:
            return False, hauteur_calculée
        
        if niveau == hauteur_calculée - 2:
            for enfant in noeud.enfants:
                if not enfant.est_feuille():
                    return False, hauteur_calculée
        
        for enfant in noeud.enfants:
            complet, _ = self.est_complet(enfant, niveau + 1, hauteur_calculée)
            if not complet:
                return False, hauteur_calculée
                
        return True, hauteur_calculée
    
    def sous_arbre_complet_maximal(self, noeud=None):
        """Trouve le plus grand sous-arbre complet - Complexité O(n²)"""
        if noeud is None:
            noeud = self.racine
            
        if noeud is None:
            return None, 0
            
        complet, _ = self.est_complet(noeud)
        taille = self._taille_sous_arbre(noeud) if complet else 0
        
        meilleur_noeud = noeud if complet else None
        meilleure_taille = taille
        
        for enfant in noeud.enfants:
            sous_noeud, sous_taille = self.sous_arbre_complet_maximal(enfant)
            if sous_taille > meilleure_taille:
                meilleur_noeud = sous_noeud
                meilleure_taille = sous_taille
        
        return meilleur_noeud, meilleure_taille
    
    def _taille_sous_arbre(self, noeud):
        """Compte les nœuds d'un sous-arbre - Complexité O(m)"""
        if noeud is None:
            return 0
            
        taille = 1
        for enfant in noeud.enfants:
            taille += self._taille_sous_arbre(enfant)
            
        return taille
    
    def extraire_sous_arbre(self, racine_valeur):
        """Extrait un sous-arbre - Complexité O(m)"""
        racine = self.rechercher(racine_valeur)
        if racine is None:
            print(f"Erreur: {racine_valeur} non trouvée")
            return None
            
        nouvel_arbre = Arbre4Aire()
        nouvel_arbre.racine = self._copier(racine)
        nouvel_arbre.nombre_noeuds = self._taille_sous_arbre(racine)
        
        print(f"\nSous-arbre de {racine_valeur} extrait:")
        nouvel_arbre.afficher_profondeur()
        return nouvel_arbre
    
    def _copier(self, noeud):
        """Copie récursive d'un sous-arbre"""
        if noeud is None:
            return None
            
        copie = Noeud(noeud.valeur)
        for enfant in noeud.enfants:
            enfant_copie = self._copier(enfant)
            if enfant_copie:
                enfant_copie.parent = copie
                copie.enfants.append(enfant_copie)
                
        return copie
    
    # =============== TRANSFORMATION BINAIRE ===============
    
    class NoeudBinaire:
        """Nœud pour la représentation binaire"""
        def __init__(self, valeur):
            self.valeur = valeur
            self.fils_gauche = None
            self.fils_droit = None
    
    def transformer_binaire(self):
        """Transforme en arbre binaire - Complexité O(n)"""
        if self.racine is None:
            return None
            
        return self._transformer(self.racine)
    
    def _transformer(self, noeud):
        if noeud is None:
            return None
            
        binaire = self.NoeudBinaire(noeud.valeur)
        
        if noeud.enfants:
            binaire.fils_gauche = self._transformer(noeud.enfants[0])
            
            courant = binaire.fils_gauche
            for i in range(1, len(noeud.enfants)):
                courant.fils_droit = self._transformer(noeud.enfants[i])
                courant = courant.fils_droit
                
        return binaire
    
    def afficher_binaire(self, noeud, niveau=0):
        """Affiche l'arbre binaire"""
        if noeud is None:
            return
            
        indentation = "  " * niveau
        print(f"{indentation}└─ {noeud.valeur}")
        
        if noeud.fils_gauche:
            self.afficher_binaire(noeud.fils_gauche, niveau + 1)
            
        if noeud.fils_droit:
            self.afficher_binaire(noeud.fils_droit, niveau)

# ==================== ÉVALUATION EXPÉRIMENTALE ====================

def evaluation_experimentale():
    """Réalise l'évaluation expérimentale demandée"""
    print("\n" + "="*60)
    print("ÉVALUATION EXPÉRIMENTALE")
    print("="*60)
    
    print("\nTest 1: Vérification si arbre complet")
    print("-"*40)
    print("Taille | Temps(ms) | Complet? | Hauteur")
    
    tailles = [10, 20, 30, 40, 50, 100]
    
    for taille in tailles:
        arbre = Arbre4Aire()
        arbre.constArbre3(taille)
        
        debut = time.time()
        complet, hauteur = arbre.est_complet()
        temps = (time.time() - debut) * 1000
        
        print(f"{taille:6d} | {temps:8.3f}   | {str(complet):7}  | {hauteur:7d}")
    
    print("\nTest 2: Sous-arbre complet maximal")
    print("-"*40)
    print("Taille | Temps(ms) | Taille sous-arbre")
    
    for taille in tailles:
        arbre = Arbre4Aire()
        arbre.constArbre3(taille)
        
        debut = time.time()
        _, taille_sous = arbre.sous_arbre_complet_maximal()
        temps = (time.time() - debut) * 1000
        
        print(f"{taille:6d} | {temps:8.3f}   | {taille_sous:16d}")
    
    print("\n" + "="*60)
    print("ANALYSE DES RÉSULTATS:")
    print("-"*60)
    print("1. La vérification de complétude a une complexité O(n)")
    print("   Le temps augmente linéairement avec la taille.")
    print("\n2. La recherche du sous-arbre complet maximal est plus coûteuse")
    print("   Complexité théorique O(n²), observable pour n=100")
    print("\n3. Les arbres aléatoires ne sont généralement pas complets")
    print("   Les sous-arbres complets sont de petite taille.")

# ==================== MENU PRINCIPAL ====================

def afficher_menu():
    """Affiche le menu principal"""
    print("\n" + "="*50)
    print("MENU - Arbres 4-aires")
    print("="*50)
    print("1. constArbre1 (Répertoires)")
    print("2. constArbre2 (Presque complet)")
    print("3. constArbre3 (Aléatoire)")
    print("4. Affichage profondeur")
    print("5. Affichage largeur")
    print("6. Hauteur")
    print("7. Rechercher nœud")
    print("8. Chemin entre nœuds")
    print("9. Insérer nœud")
    print("10. Modifier nœud")
    print("11. Supprimer nœud")
    print("12. Afficher sous-arbre")
    print("13. Vérifier si complet")
    print("14. Sous-arbre complet maximal")
    print("15. Extraire sous-arbre")
    print("16. Transformer en binaire")
    print("17. Évaluation expérimentale")
    print("18. Quitter")
    print("="*50)

def main():
    """Programme principal avec menu"""
    arbre = Arbre4Aire()
    
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Programme Arbres 4-aires")
        afficher_menu()
        
        choix = input("\nVotre choix: ")
        
        if choix == "1":
            arbre.constArbre1()
            
            
        elif choix == "2":
            arbre.constArbre2()
            input("\nAppuyez sur Entrée...")
            
        elif choix == "3":
            try:
                taille = int(input("Taille: "))
                arbre.constArbre3(taille)
            except:
                print("Taille invalide")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "4":
            print("\nArbre (profondeur):")
            arbre.afficher_profondeur()
            input("\nAppuyez sur Entrée...")
            
        elif choix == "5":
            print("\nArbre (largeur):")
            arbre.afficher_largeur()
            input("\nAppuyez sur Entrée...")
            
        elif choix == "6":
            h = arbre.hauteur()
            print(f"\nHauteur: {h}")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "7":
            print("\n=== Rechercher nœud ===")
            print("Exemples pour Arbre 1: 'Python', 'Jean', 'System32', 'Temp'")
            val = input("Valeur à rechercher: ")
            n = arbre.rechercher(val)
            if n:
                print(f"\n✓ Trouvé: {n.valeur}")
                print(f"  Adresse: {hex(id(n))}")
                print(f"  Parent: {n.parent.valeur if n.parent else 'Racine'}")
                print(f"  Enfants: {len(n.enfants)}")
                print(f"  Est feuille: {n.est_feuille()}")
            else:
                print(f"\n✗ '{val}' non trouvé")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "8":
            print("\n=== Chemin entre nœuds ===")
            a = input("Nœud A: ")
            b = input("Nœud B: ")
            chemin = arbre.chemin(a, b)
            input("\nAppuyez sur Entrée...")
            
        elif choix == "9":
            print("\n=== Insérer nœud ===")
            
            parent = input("Parent (où insérer): ")
            enfant = input("Nouveau nœud: ")
            if arbre.inserer(enfant, parent):
                print(f"\n✓ Insertion réussie")
            else:
                print(f"\n✗ Échec de l'insertion")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "10":
            print("\n=== Modifier nœud ===")
            ancien = input("Nœud à modifier: ")
            nouveau = input("Nouveau nom: ")
            if arbre.modifier(ancien, nouveau):
                print(f"\n✓ Modification réussie")
            else:
                print(f"\n✗ Échec de la modification")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "11":
            print("\n=== Supprimer nœud ===")
            val = input("Nœud à supprimer: ")
            if arbre.supprimer(val):
                print(f"\n✓ Suppression réussie")
            else:
                print(f"\n✗ Échec de la suppression")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "12":
            racine = input("Racine du sous-arbre: ")
            arbre.afficher_sous_arbre(racine)
            input("\nAppuyez sur Entrée...")
            
        elif choix == "13":
            print("\n=== Vérifier si complet ===")
            complet, h = arbre.est_complet()
            if complet:
                print(f"\n✓ L'arbre est complet")
                print(f"  Hauteur: {h}")
                print("  Un arbre 4-aire complet a tous les niveaux remplis")
                print("  sauf le dernier, et toutes les feuilles au même niveau.")
            else:
                print(f"\n✗ L'arbre n'est pas complet")
                print(f"  Hauteur: {h}")
                print("  Soit certains niveaux n'ont pas 4 enfants,")
                print("  soit les feuilles ne sont pas toutes au même niveau.")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "14":
            print("\n=== Sous-arbre complet maximal ===")
            print("Recherche du plus grand sous-arbre complet...")
            racine, taille = arbre.sous_arbre_complet_maximal()
            if racine:
                print(f"\n✓ Sous-arbre complet maximal trouvé:")
                print(f"  Racine: {racine.valeur}")
                print(f"  Taille: {taille} nœuds")
                print(f"\n  Structure du sous-arbre:")
                arbre.afficher_profondeur(racine)
            else:
                print("\n✗ Aucun sous-arbre complet trouvé")
                print("  L'arbre ne contient pas de sous-arbre complet.")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "15":
            print("\n=== Extraire sous-arbre ===")
            racine = input("Racine du sous-arbre à extraire: ")
            sous = arbre.extraire_sous_arbre(racine)
            if sous:
                print(f"\n✓ Sous-arbre extrait avec succès")
                print(f"  Taille: {sous.nombre_noeuds} nœuds")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "16":
            print("\n=== Transformer en binaire ===")
            print("Transformation de l'arbre 4-aire en arbre binaire...")
            binaire = arbre.transformer_binaire()
            if binaire:
                print("\n✓ Arbre binaire généré:")
                arbre.afficher_binaire(binaire)
                print("\n  Transformation:")
                print("  - Premier enfant → fils gauche")
                print("  - Frères suivants → fils droit chaînés")
            input("\nAppuyez sur Entrée...")
            
        elif choix == "17":
            evaluation_experimentale()
            input("\nAppuyez sur Entrée...")
            
        elif choix == "18":
            print("\nAu revoir!")
            break
            
        else:
            print("Choix invalide")
            input("\nAppuyez sur Entrée...")

if __name__ == "__main__":
    main()