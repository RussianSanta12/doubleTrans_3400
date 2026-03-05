Readme/Report

to run this code the following commands

Python3 transpostion.py
python3 test.py

Report:

Double Transposition Cipher

In this lab I build a Double Transposition Cipher this starts off by removing spaces and all punctuation from the plaintexts and text is converted to uppercase. the key is modified in the same way but only keep the first instance of a letter removing all duplicates this is handled in prepare_key(). Then the plain text is prepped by removing all spacing and punctuation then capitalizing the each letter. then the collumn is prepped adding a spacer to the end of x if the text length is not a multiple of the key. then the first transposition is done by sorting the table of the key / plaintext and reordering it by the keys alphabetical order and read top to bottom. This step is then repeated with a new table that follows the alphabetical order of the second key and adds 5 word spacing. For decryption it reverses these steps using key 2 then key 1. The best cases to use this technique is in a place without much tech or when electronics are comprimised due to the simplicity of this as it can all be done with a pen and paper if both parties know both keys. This is also best with shorter messages as the longer it gets the more complex and harder to decypher it gets. a big problem of this is that if the keys for one of these texts gets cracked all other texts will be easily decypherable so it would be best to consistantly change the key. 