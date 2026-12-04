import json
import os
from typing import List, Dict, Optional


class CarnetContacts:
    def __init__(self, fichier_json: str = "contacts_data.json"):
        self.fichier_json = fichier_json
        self.contacts: List[Dict[str, str]] = self.charger_contacts()

    def charger_contacts(self) -> List[Dict[str, str]]:
        if not os.path.exists(self.fichier_json):
            return []
        try:
            with open(self.fichier_json, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    def sauvegarder_contacts(self) -> None:
        with open(self.fichier_json, "w", encoding="utf-8") as f:
            json.dump(self.contacts, f, indent=4, ensure_ascii=False)

    def ajouter_contact(self, nom: str, telephone: str, email: str = "", categorie: str = "Général") -> Dict[str, str]:
        contact = {
            "nom": nom.strip(),
            "telephone": telephone.strip(),
            "email": email.strip(),
            "categorie": categorie.strip() or "Général",
        }
        self.contacts.append(contact)
        self.sauvegarder_contacts()
        return contact

    def lister_contacts(self) -> List[Dict[str, str]]:
        return sorted(self.contacts, key=lambda c: c["nom"].lower())

    def rechercher_contacts(self, terme: str) -> List[Dict[str, str]]:
        terme_min = terme.strip().lower()
        return [
            c for c in self.contacts
            if terme_min in c["nom"].lower()
            or terme_min in c["telephone"].lower()
            or terme_min in c["email"].lower()
            or terme_min in c["categorie"].lower()
        ]

    def modifier_contact(
        self,
        nom_cible: str,
        nouveau_nom: Optional[str] = None,
        nouveau_telephone: Optional[str] = None,
        nouvel_email: Optional[str] = None,
        nouvelle_categorie: Optional[str] = None,
    ) -> bool:
        for c in self.contacts:
            if c["nom"].lower() == nom_cible.strip().lower():
                if nouveau_nom:
                    c["nom"] = nouveau_nom.strip()
                if nouveau_telephone:
                    c["telephone"] = nouveau_telephone.strip()
                if nouvel_email is not None:
                    c["email"] = nouvel_email.strip()
                if nouvelle_categorie:
                    c["categorie"] = nouvelle_categorie.strip()
                self.sauvegarder_contacts()
                return True
        return False

    def supprimer_contact(self, nom_cible: str) -> bool:
        avant = len(self.contacts)
        self.contacts = [
            c for c in self.contacts
            if c["nom"].lower() != nom_cible.strip().lower()
        ]
        if len(self.contacts) < avant:
            self.sauvegarder_contacts()
            return True
        return False
