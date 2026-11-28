import time

# By Barack BATONGO ~
# GITHUB : https://github.com/suzybiabatwesi09-boop ~
# CopyRight 2026 ~

RED   = "\033[1;31m"
BLUE  = "\033[1;34m"
GREEN = "\033[0;32m"
CYAN  = "\033[1;36m"
BOLD  = "\033[;1m"
RESET = "\033[0;0m"

def detect_pin_length(dig: str) -> int:
    """Return the number of digits in a PIN, preserving leading zeros."""
    return len(dig)

try:
    dig = f"{int(input('Entrez le mot de passe : '))}"
except ValueError:
    print("Le mot de passe doit contenir uniquement des chiffres.")
    exit()

try:
    length = detect_pin_length(dig)
except ValueError as error:
    print(error)
else:
    print(f"Longueur détectée : {length} chiffres")
    time.sleep(2)

def brute_force_pin(secret_pin):
    attempts = 0
    start_time = time.time()

    for pin in range(10 ** length):  # 10^length possibles
        formatted_pin = f"{pin:0{length}d}"  # Formatage avec des zéros jusqu'à la longueur du PIN
        print(RED + f"Trying PIN: {formatted_pin}")

        if formatted_pin == secret_pin:
            end_time = time.time()
            elapsed = end_time - start_time
            print(BOLD + "\n✅ PIN Trouvé !")
            print(BOLD + GREEN + f"\nCode PIN : {formatted_pin}")
            print(BOLD + CYAN + f"Essais : {attempts}")
            print(BOLD + f"Durée : {elapsed:.4f} secondes" + RESET)
            break


brute_force_pin(secret_pin=dig)