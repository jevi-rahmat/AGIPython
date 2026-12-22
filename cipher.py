phrase = input("Enter sentence to encrypt: ")
shift = int(input("Enter shift value: "))

encoded_phrase = ""
for c in phrase:
    # print(ord(c))
    if 65 <= ord(c) <= 90:
        # Uppercase letters
        position = ord(c) - ord('A')
        shifted_position = position + shift
        cyclic_position = shifted_position % 26
        encoded_phrase += chr(cyclic_position + ord('A'))
    elif 97 <= ord(c) <= 122:
        # Lowercase letters
        position = ord(c) - ord('a')
        shifted_position = position + shift
        cyclic_position = shifted_position % 26
        encoded_phrase += chr(cyclic_position + ord('a'))
    else:
        encoded_phrase += c

print(encoded_phrase)