# Carnet de Contacts - Conflit resolu sur main


def afficher_contact(index: int, contact: dict) -> None:
    print(
        f"{index}. {contact['nom']} | Tél: {contact['telephone']} | "
        f"Email: {contact['email'] or 'N/A'} | Catégorie: {contact['categorie']}"
    )


def menu() -> None:
    carnet = CarnetContacts()

    while True:
        print("\n=== CARNET DE CONTACTS (BDA - GIT/GITHUB) ===")
        print("1. Ajouter un contact")
        print("2. Afficher tous les contacts")
        print("3. Rechercher un contact")
        print("4. Modifier un contact")
        print("5. Supprimer un contact")
        print("0. Quitter")

        choix = input("Votre choix : ").strip()

        if choix == "1":
            nom = input("Nom complet : ").strip()
            telephone = input("Téléphone : ").strip()
            email = input("Email (optionnel) : ").strip()
            categorie = input("Catégorie (ex. Perso, Pro, Fac) : ").strip() or "Général"
            if nom and telephone:
                carnet.ajouter_contact(nom, telephone, email, categorie)
                print("Contact ajouté avec succès.")
            else:
                print("Le nom et le téléphone sont obligatoires.")

        elif choix == "2":
            contacts = carnet.lister_contacts()
            if not contacts:
                print("Aucun contact enregistré.")
            else:
                print("\n--- Liste des contacts ---")
                for i, c in enumerate(contacts, start=1):
                    afficher_contact(i, c)

        elif choix == "3":
            terme = input("Rechercher (nom, tél, email, catégorie) : ").strip()
            resultats = carnet.rechercher_contacts(terme)
            if not resultats:
                print("Aucun contact ne correspond à votre recherche.")
            else:
                print(f"\n--- {len(resultats)} résultat(s) ---")
                for i, c in enumerate(resultats, start=1):
                    afficher_contact(i, c)

        elif choix == "4":
            nom_cible = input("Nom exact du contact à modifier : ").strip()
            nouveau_nom = input("Nouveau nom (laisser vide pour garder) : ").strip() or None
            nouveau_tel = input("Nouveau téléphone (laisser vide pour garder) : ").strip() or None
            nouvel_email = input("Nouvel email (laisser vide pour garder) : ").strip()
            nouvelle_cat = input("Nouvelle catégorie (laisser vide pour garder) : ").strip() or None

            email_param = nouvel_email if nouvel_email != "" else None
            if carnet.modifier_contact(nom_cible, nouveau_nom, nouveau_tel, email_param, nouvelle_cat):
                print("Contact mis à jour.")
            else:
                print("Contact introuvable.")

        elif choix == "5":
            nom_cible = input("Nom exact du contact à supprimer : ").strip()
            if carnet.supprimer_contact(nom_cible):
                print("Contact supprimé avec succès.avec succès.")
            else:
                print("Contact introuvable.")

        elif choix == "0":
            print("Fermeture du carnet de contacts. À bientôt !")
            break

        else:
            print("Choix invalide, veuillez réessayer.")


if __name__ == "__main__":
    menu()
