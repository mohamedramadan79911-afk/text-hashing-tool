import time

print("""
   ---------------
   STARTING HASHBIB
   ---------------

""")

loading_status = ""
for i in range(6):
    if loading_status != ".......":
        loading_status += "."
        print(loading_status)
        time.sleep(1)
print("tool started\n-------------------------\n")

while True:
    print("""
    options >
    (1) encrypt
    (2) decrypt
    """)
    user_choice = input("provide a value > ")
    if user_choice == "1":
        def encrypt(object, key):
            result = ""
            for x in object:
                result += chr(ord(x) ^ int(key))
            return result

        text = input("Enter the LINK you want to encrypt > ")
        usr_key = input("Enter the KEY that will be used for the decryption (must be a number) > ")
        print("\nEncrypting...")
        time.sleep(1)
        print(f"""
        --The encryption is done--
        * link : {text}
        * key : {usr_key}
        * Encrypted link : {encrypt(text, usr_key)}
        
        """)
    elif user_choice == "2":
        def decrypt(object, key):
            result = ""
            for x in object:
                result += chr(ord(x) ^ int(key))
            return result

        encrypted_text = input("Enter the TEXT you want to decrypt > ")
        usr_key = input("Enter the KEY (must be a number) > ")
        print("\nDecrypting...")
        time.sleep(1)
        print(f"""
      --The decryption is done--
    * text : {encrypted_text}
    * key : {usr_key}
    * Decrypted text : {decrypt(encrypted_text, usr_key)}
    """)
    exit = input("Press (X) to exit, (ENTER) to restart")
    if exit == "X":
        break




