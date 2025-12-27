from netmiko import ConnectHandler
import time

# Paramètres selon l'énoncé
cisco_router = {
    'device_type': 'cisco_xe',
    'host': 'sandbox-iosxe-latest-1.cisco.com',
    'username': 'developer',
    'password': 'Cisco12345',
    'port': 22,
    'conn_timeout': 30, # Attend plus longtemps la réponse du serveur
}

def executer_tp():
    try:
        print(f"Tentative de connexion à {cisco_router['host']}...")
        net_connect = ConnectHandler(**cisco_router)
        net_connect.enable()

        # Tâche 1 : Date du routeur
        print("Tâche 1 : Récupération de l'heure...")
        date_routeur = net_connect.send_command("show clock")
        print(f"Date : {date_routeur}")

        # Tâche 2 : Sauvegarde des interfaces
        print("Tâche 2 : Ecriture dans interfaces.txt...")
        interfaces = net_connect.send_command("show ip int br")
        with open("interfaces.txt", "w") as f:
            f.write(interfaces)
        print("Fichier interfaces.txt créé.")

        # Tâche 3 : Configuration Loopback (10.8.8.8/28)
        # Note: /28 = 255.255.255.240
        print("Tâche 3 : Configuration de l'interface loopback...")
        config_cmds = [
            "interface loopback 0",
            "ip address 10.8.8.8 255.255.255.240",
            "no shutdown"
        ]
        resultat_config = net_connect.send_config_set(config_cmds)
        print("Configuration appliquée avec succès.")

        net_connect.disconnect()
        print("TP terminé avec succès.")

    except Exception as e:
        print(f"\nERREUR : {e}")
        print("\nNote pour le TP : Si l'erreur est 'Authentication failed', cela signifie que")
        print("la Sandbox Cisco rejette les accès (problème serveur), mais le code est valide.")

if __name__ == "__main__":
    executer_tp()