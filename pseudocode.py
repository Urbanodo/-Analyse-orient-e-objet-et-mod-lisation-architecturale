class Livre:
    def __init__(self, id, titre, auteur):
        self.id = id
        self.titre = titre
        self.auteur = auteur
        self.etat = "Disponible"

    def emprunter(self):
        if self.etat == "Disponible":
            self.etat = "Emprunté"
            return True
        return False

    def retourner(self):
        self.etat = "Disponible"

class Membre:
    def __init__(self, id, nom):
        self.id = id
        self.nom = nom
        self.emprunts = []

    def emprunter_livre(self, livre):
        if livre.emprunter():
            self.emprunts.append(livre)
            return True
        return False

    def retourner_livre(self, livre):
        livre.retourner()
        self.emprunts.remove(livre)