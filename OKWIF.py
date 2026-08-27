import hashlib
import base58
import time
import random
from itertools import product

# WIF Checksum Calculation Function
def calculate_checksum(data):
    try:
        hash1 = hashlib.sha256(data).digest()
        hash2 = hashlib.sha256(hash1).digest()
        return hash2[:4]  # First 4 bytes of the double SHA-256 hash
    except Exception as e:
        print(f"Error in checksum calculation: {e}")
        raise

# Function to Generate Valid WIF from Template
def generate_valid_wif(wif_template, output_file='found.txt'):
    print("Script by CRYPTOGRAPHYTUBE")
    chars = '123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
    missing_positions = [i for i, c in enumerate(wif_template) if c == '*']
    
    if not missing_positions:
        print("Error: No '*' found in the WIF template. Please include missing characters as '*'.")
        return

    fixed_template = list(wif_template)
    total_combinations = len(chars) ** len(missing_positions)
    print(f"Total combinations for the missing characters: {total_combinations}")

    start_time = time.time()
    attempts = 0
    found_count = 0

    # Iterate through all possible combinations
    for combination in product(chars, repeat=len(missing_positions)):
        for idx, char in zip(missing_positions, combination):
            fixed_template[idx] = char
        candidate_wif = ''.join(fixed_template)
        attempts += 1

        try:
            decoded = base58.b58decode(candidate_wif)
            version_byte = decoded[:1]
            private_key = decoded[1:-4]
            checksum = decoded[-4:]

            valid_checksum = calculate_checksum(version_byte + private_key)

            if checksum == valid_checksum:
                found_count += 1
                with open(output_file, 'a') as f:
                    f.write(candidate_wif + '\n')
                print(f"Valid WIF found by CRYPTOGRAPHYTUBE! Total found: {found_count} -> {candidate_wif}")

        except Exception as e:
            # Debugging invalid keys or decoding errors
            print(f"Error processing WIF: {candidate_wif}, Error: {e}")
            pass

        if attempts % 100000 == 0 or attempts == 1:
            elapsed_time = time.time() - start_time
            speed = attempts / elapsed_time
            print(f"CRYPTOGRAPHYTUBE Progress - Attempt {attempts}/{total_combinations}: Speed: {speed:.2f} keys/sec, Found: {found_count}")

        if attempts >= total_combinations:
            break

    elapsed_time = time.time() - start_time
    print(f"\nCRYPTOGRAPHYTUBE Process completed!")
    print(f"Total attempts: {attempts}")
    print(f"Total valid WIFs found: {found_count}")
    print(f"Completed in {elapsed_time:.2f} seconds")
    print(f"Average speed: {attempts / elapsed_time:.2f} keys/sec")

def main():
    try:
        print("CRYPTOGRAPHYTUBE - WIF Key Recovery Tool")
        wif_template = input("Enter the WIF template with '*' for missing characters: ").strip()

        if not wif_template:
            print("Error: WIF template cannot be empty. Please provide a valid input.")
            return

        output_file = 'found.txt'
        generate_valid_wif(wif_template, output_file)
    except Exception as e:
        print(f"Unexpected error in main: {e}")

if __name__ == "__main__":
    main()
