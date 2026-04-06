def caesar(text, shift, encrypt=True):
    if not isinstance(shift, int):
        return 'Shift must be an integer value.'

    if shift < 1 or shift > 25:
        return 'Shift must be an integer between 1 and 25.'

    alphabet = 'abcdefghijklmnopqrstuvwxyz'

    if not encrypt:
        shift = - shift
    
    shifted_alphabet = alphabet[shift:] + alphabet[:shift]
    translation_table = str.maketrans(alphabet + alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())
    encrypted_text = text.translate(translation_table)
    return encrypted_text

def encrypt(text, shift):
    return caesar(text, shift)
    
def decrypt(text, shift):
    return caesar(text, shift, encrypt=False)

def main():
    print("--- Caesar Encryptions ---")
    print("Welcome to the Encryptor/Decryptor!")
    
    while True:
        print("\n" + "-"*20)
        acao = input("Do you want to (E)ncrypt, (D)ecrypt or (S)top? ").strip().upper()
        
        if acao == 'S':
            print("Stopping the program!")
            break
        elif acao not in ['E', 'D']:
            print("Invalid option! Please enter 'E', 'D' or 'S'.")
            continue
            
        texto = input("Enter the message: ")
        
        while True:
            try:
                shift = int(input("Enter the shift value (1 to 25): "))
                if 1 <= shift <= 25:
                    break
                else:
                    print("Please enter a number between 1 and 25.")
            except ValueError:
                print("Invalid value! You must enter an integer.")

        if acao == 'E':
            resultado = encrypt(texto, shift)
            print("\nEncrypted Text:")
            print(f"> {resultado}")
        elif acao == 'D':
            resultado = decrypt(texto, shift)
            print("\nDecrypted Text:")
            print(f"> {resultado}")

if __name__ == "__main__":
    main()
