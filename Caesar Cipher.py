
def encode(message,key):

    result = ""

    for l in message:

        if l.isalpha():
            pos = ord(l.upper())-ord('A')

            new_pos = (pos + key) % 26

            new_let = chr(new_pos + ord('A'))

            result = result + new_let
        else:
            result = result + l

    return result

def decode(message,key):

    result = ""
    for l in message:
        if l.isalpha():

            pos = ord(l.upper()) - ord('A')

            new_pos = (pos - key) % 26

            new_let = chr(new_pos + ord("A"))

            result = result + new_let
        else:
            result = result + l

    return result

def bruteforce(message):
    print("One of these is the Message\n")
    for key in range(1,26):
        attempt = decode(message)
        print("Key ->",key,"Message ->",attempt)
    print("="*20)

#Main

print("=" * 50)
print("   Caesar Cipher -- by Arnav Yadav")
print("=" * 50)

print("\n1. Encode a message")
print("2. Decode a message")
print("3. Brute Force")
 
choice = input("\nEnter choice (1, 2, 3): ")
 
if choice == "1":
    message = input("\nEnter message: ")
    key = int(input("Enter key: "))
    print("\nEncoded message: " + encode(message, key))
 
elif choice == "2":
    message = input("\nEnter encoded message: ")
    key = int(input("Enter key: "))
    print("\nDecoded message: " + decode(message, key))
 
elif choice == "3":
    message = input("\nEnter encoded message to crack: ")
    bruteforce(message)
 
print("")

print("Caesar Cipher is very weak")
print("Brute force only needs 25 guesses to crack it")

print("=" * 50)
