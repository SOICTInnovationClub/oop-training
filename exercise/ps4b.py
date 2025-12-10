
# Problem Set 4B
# Name: <your name here>
# Collaborators:
# Time Spent: x:xx

import string

### HELPER CODE ###
def load_words(file_name):
    '''
    file_name (string): the name of the file containing 
    the list of words to load    
    
    Returns: a list of valid words. Words are strings of lowercase letters.
    
    Depending on the size of the word list, this function may
    take a while to finish.
    '''
    print("Loading word list from file...")
    # inFile: file
    inFile = open(file_name, 'r')
    # wordlist: list of strings
    wordlist = []
    for line in inFile:
        wordlist.extend([word.lower() for word in line.split(' ')])
    print("  ", len(wordlist), "words loaded.")
    return wordlist

def is_word(word_list, word):
    '''
    Determines if word is a valid word, ignoring
    capitalization and punctuation

    word_list (list): list of words in the dictionary.
    word (string): a possible word.
    
    Returns: True if word is in word_list, False otherwise

    Example:
    >>> is_word(word_list, 'bat') returns
    True
    >>> is_word(word_list, 'asdf') returns
    False
    '''
    word = word.lower()
    word = word.strip(" !@#$%^&*()-_+={}[]|\:;'<>?,./\"")
    return word in word_list

def get_story_string():
    """
    Returns: a story in encrypted text.
    """
    f = open("story.txt", "r")
    story = str(f.read())
    f.close()
    return story

### END HELPER CODE ###

WORDLIST_FILENAME = 'words.txt'

class Message(object):
    def __init__(self, text):

        self.message_text = text
        self.valid_words = load_words(WORDLIST_FILENAME)

    def get_message_text(self):

        return self.message_text

    def get_valid_words(self):

        return self.valid_words[:]

    def build_shift_dict(self, shift):

        shift_dict = {}
        
        for i in range(26):
            or_char = chr(ord('a') + i)
            shifted_char = chr(ord('a') + (i + shift) % 26)
            shift_dict[or_char] = shifted_char

            or_char = chr(ord('A') + i)
            shifted_char = chr(ord('A') + (i + shift) % 26)
            shift_dict[or_char] = shifted_char
        
        return shift_dict

    def apply_shift(self, shift):
        shift_dict = self.build_shift_dict(shift)
        encrypted_text = []

        for char in self.message_text:
            if char in shift_dict:
                encrypted_text.append(shift_dict[char])
            else:
                encrypted_text.append(char)

        return ''.join(encrypted_text)


class PlaintextMessage(Message):
    def __init__(self, text, shift):

        self.message_text = text
        self.valid_words = load_words(WORDLIST_FILENAME)
        self.shift = shift
        self.encryption_dict = self.build_shift_dict(shift)
        self.message_text_encrypted = self.apply_shift(shift)

    def get_shift(self):

        return self.shift

    def get_encryption_dict(self):

        return self.encryption_dict.copy()

    def get_message_text_encrypted(self):

        return self.message_text_encrypted

    def change_shift(self, shift):

        self.shift = shift
        self.encryption_dict = self.build_shift_dict(shift)
        self.message_text_encrypted = self.apply_shift(shift)


class CiphertextMessage(Message):
    def __init__(self, text):

        self.message_text = text
        self.valid_words = load_words(WORDLIST_FILENAME)

    def decrypt_message(self):

        best_shift = 0
        max_valid_words = 0
        s = ""

        for shift in range(26):
            decrypted_text = self.apply_shift(shift)
            words = decrypted_text.split()
            cnt = 0
            
            for word in words:
                if is_word(self.valid_words, word):
                    cnt += 1
                
            if cnt > max_valid_words:
                max_valid_words = cnt
                s = decrypted_text
                best_shift = shift
        
        return (best_shift, s)

if __name__ == '__main__':

   #Example test case (PlaintextMessage)
   plaintext = PlaintextMessage('hello', 2)
   print('Expected Output: jgnnq')
   print('Actual Output:', plaintext.get_message_text_encrypted())

   #Example test case (CiphertextMessage)
   ciphertext = CiphertextMessage('jgnnq')
   print('Expected Output:', (24, 'hello'))
   print('Actual Output:', ciphertext.decrypt_message())
