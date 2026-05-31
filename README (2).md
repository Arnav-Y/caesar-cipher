# Caesar Cipher
### A Cybersecurity Learning Project by Arnav Yadav

---

## What is Caesar Cipher?

Caesar Cipher is one of the oldest encryption techniques in history.
It was used by Julius Caesar to send secret messages.

Every letter in the message is shifted forward by a fixed number called the **KEY**.

Example with key = 3:
```
A -> D
B -> E
H -> K
HELLO -> KHOOR
```

To decode, just shift backward by the same key.

---

## How to Run

```bash
python caesar_cipher.py
```

No extra libraries needed. Only built-in Python.

---

## Features

**1. Encode**
Type any message and a key — get the encrypted version.

**2. Decode**
Type an encrypted message and the key — get the original message back.

**3. Brute Force**
Type an encrypted message without knowing the key.
The program tries all 25 possible keys and prints every result.
You just read through and find the one that makes sense.
This is exactly how hackers crack Caesar Cipher!

---

## Sample Output

```
==================================================
   Caesar Cipher -- by Arnav Yadav
==================================================

1. Encode a message
2. Decode a message
3. Brute Force (crack without knowing the key)

Enter choice (1, 2 or 3): 1

Enter message: HELLO
Enter key (example: 3): 3

Encoded message: KHOOR
```

Brute Force example:
```
Enter encoded message to crack: KHOOR

Trying all 25 possible keys...
----------------------------------------
Key 1 -> JGNNQ
Key 2 -> IFMMP
Key 3 -> HELLO   <- this is the real message!
Key 4 -> GDKKN
...
```

---

## How it works

Every letter has a number in ASCII:
```
A = 65, B = 66, C = 67 ... Z = 90
```

To encode, we find the position of the letter (A=0, B=1 ... Z=25),
shift it forward by the key, then convert back to a letter.

```python
position    = ord(letter) - ord('A')   # find position
new_pos     = (position + key) % 26    # shift forward
new_letter  = chr(new_pos + ord('A'))  # convert back
```

The % 26 makes sure we wrap around after Z back to A.

---

## What I Learned

- How substitution ciphers work
- What ASCII values are and how ord() and chr() work
- Why Caesar Cipher is weak against brute force attacks
- How modern encryption is much stronger than simple ciphers

---

## Tools Used

- Python 3
- No external libraries

---

## Disclaimer

This project is for **educational purposes only**.
It demonstrates basic encryption and cryptanalysis concepts.

---

## Author

**Arnav Yadav**
GitHub: [github.com/Arnav-Y](https://github.com/Arnav-Y?tab=repositories)
Email: arnav.yadav627@gmail.com
