import hashlib
import itertools
import string
import time
import sys
import os
from colorama import Fore, Style, init

init(autoreset=True)

RED = Fore.RED
GREEN = Fore.GREEN
YELLOW = Fore.YELLOW
CYAN = Fore.CYAN
WHITE = Fore.WHITE
RESET = Style.RESET_ALL

def print_banner():
	print(CYAN + """
	 ██████╗██████╗  █████╗  ██████╗██╗  ██╗███████╗██████╗ 
	██╔════╝██╔══██╗██╔══██╗██╔════╝██║ ██╔╝██╔════╝██╔══██╗
	██║     ██████╔╝███████║██║     █████╔╝ █████╗  ██████╔╝
	██║     ██╔══██╗██╔══██║██║     ██╔═██╗ ██╔══╝  ██╔══██╗
	╚██████╗██║  ██║██║  ██║╚██████╗██║  ██╗███████╗██║  ██║
	 ╚═════╝╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝
	""")
	print (YELLOW + " Password Cracker V1.0")
	print (YELLOW + " Modes: Dictionary | Brute Force")
	print (YELLOW + " Hashes: MD5 | SHA1 | SHA256 | SHA512")
	print (RESET)

def identify_hash(hash_string):
	hash_length = len(hash_string)

	if hash_length == 32:
		return "md5"
	elif hash_length == 40:
		return "sha1"
	elif hash_length == 64:
		return "sha256"
	elif hash_length == 128:
		return "sha512"
	else:
		return None

def hash_password(password, hash_type):
    password = password.encode("utf-8")

    if hash_type == "md5":
        return hashlib.md5(password).hexdigest()
    elif hash_type == "sha1":
        return hashlib.sha1(password).hexdigest()
    elif hash_type == "sha256":
        return haslib.sha256(password).hexdigest()
    elif hash_type == "sha512":
        return hashlib.sha215(password).hexdigest()
    else:
        return None


def dictionary_attack(target_hash, hash_type, wordlist_path):
    if not os.path.exists(wordlist_path):
        print(RED + "[-] Wordlist file not found!")
        return None

    print(CYAN + "[*] Starting dictionary attack...")
    print(CYAN + f"[*] Hash type: {hash_type.upper()}")
    print(CYAN + f"[*] Wordlist: {wordlist_path}")
    print(YELLOW + "-" * 50)

    attempts = 0
    start_time = time.time()

    with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            password = line.strip()
            attempts += 1
            hashed = hash_password(password, hash_type)

            if hashed == target_hash:
                elapsed = time.time() - start_time
                print(GREEN + f"\n[+] PASSWORD CRACKED!")
                print(GREEN + f"[+] Password:  {password}")
                print(GREEN + f"[+] Attempts:  {attempts}")
                print(GREEN + f"[+] Time:      {elapsed:.2f} seconds")
                return password

            if attempts % 1000 == 0:
                elapsed = time.time() - start_time
                speed = attempts / elapsed
                sys.stdout.write(YELLOW + f"\r[*] Tried: {attempts} | Speed: {speed:.0f}/s | Last: {password}")
                sys.stdout.flush()

    print(RED + f"\n[-] Password not found in wordlist")
    print(RED + f"[-] Total attempts: {attempts}")
    return None


def brute_force_attack(target_hash, hash_type, min_length, max_length, chars):
    print(CYAN + "[*] Starting brute force attack...")
    print(CYAN + f"[*] Hash type: {hash_type.upper()}")
    print(CYAN + f"[*] Min length: {min_length}")
    print(CYAN + f"[*] Max length: {max_length}")
    print(CYAN + f"[*] Characters: {chars}")
    print(YELLOW + "-" * 50)

    attempts = 0
    start_time = time.time()

    for length in range(min_length, max_length + 1):
        print(CYAN + f"\n[*] Trying length {length}...")

        for combo in itertools.product(chars, repeat=length):
            password = "".join(combo)
            attempts += 1
            hashed = hash_password(password, hash_type)

            if hashed == target_hash:
                elapsed = time.time() - start_time
                print(GREEN + f"\n[+] PASSWORD CRACKED!")
                print(GREEN + f"[+] Password:  {password}")
                print(GREEN + f"[+] Attempts:  {attempts}")
                print(GREEN + f"[+] Time:      {elapsed:.2f} seconds")
                return password

            if attempts % 1000 == 0:
                elapsed = time.time() - start_time
                speed = attempts / elapsed
                sys.stdout.write(YELLOW + f"\r[*] Tried: {attempts} | Speed: {speed:.0f}/s | Last: {password}")
                sys.stdout.flush()

    print(RED + f"\n[-] Password not found")
    print(RED + f"[-] Total attempts: {attempts}")
    return None
def save_result(password, hash_type, target_hash):
    filename = "cracked_passwords.txt"
    with open(filename, "a") as f:
        f.write(f"Hash Type: {hash_type.upper()}\n")
        f.write(f"Hash:      {target_hash}\n")
        f.write(f"Password:  {password}\n")
        f.write("-" * 50 + "\n")
    print(CYAN + f"\n[*] Result saved to {filename}")


def main():
    print_banner()

    print(CYAN + "[1] Dictionary Attack")
    print(CYAN + "[2] Brute Force Attack")
    print(CYAN + "[3] Identify Hash")
    print(CYAN + "[4] Exit")
    print(YELLOW + "-" * 50)

    choice = input(WHITE + "\n[?] Select mode: ")

    if choice == "4":
        print(YELLOW + "\n[*] Goodbye!")
        sys.exit()

    target_hash = input(WHITE + "[?] Enter target hash: ").strip()

    hash_type = identify_hash(target_hash)
    if hash_type is None:
        print(RED + "[-] Could not identify hash type!")
        sys.exit()

    print(GREEN + f"[+] Hash identified as: {hash_type.upper()}")

    if choice == "1":
        wordlist = input(WHITE + "[?] Enter wordlist path: ").strip()
        result = dictionary_attack(target_hash, hash_type, wordlist)
        if result:
            save_result(result, hash_type, target_hash)

    elif choice == "2":
        min_len = int(input(WHITE + "[?] Min password length: ").strip())
        max_len = int(input(WHITE + "[?] Max password length: ").strip())
        print(CYAN + "\n[1] Lowercase letters only")
        print(CYAN + "[2] Lowercase + numbers")
        print(CYAN + "[3] Lowercase + uppercase + numbers")
        print(CYAN + "[4] All characters")
        char_choice = input(WHITE + "[?] Select character set: ").strip()

        if char_choice == "1":
            chars = string.ascii_lowercase
        elif char_choice == "2":
            chars = string.ascii_lowercase + string.digits
        elif char_choice == "3":
            chars = string.ascii_letters + string.digits
        elif char_choice == "4":
            chars = string.ascii_letters + string.digits + string.punctuation
        else:
            print(RED + "[-] Invalid choice!")
            sys.exit()

        result = brute_force_attack(target_hash, hash_type, min_len, max_len, chars)
        if result:
            save_result(result, hash_type, target_hash)

    elif choice == "3":
        print(GREEN + f"[+] Hash type: {hash_type.upper()}")
        print(GREEN + f"[+] Hash length: {len(target_hash)} characters")

    else:
        print(RED + "[-] Invalid choice!")
        sys.exit()


if __name__ == "__main__":
    main()
