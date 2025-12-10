# Problem Set 4C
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


### END HELPER CODE ###

WORDLIST_FILENAME = 'words.txt'

# you may find these constants helpful
VOWELS_LOWER = 'aeiou'
VOWELS_UPPER = 'AEIOU'
CONSONANTS_LOWER = 'bcdfghjklmnpqrstvwxyz'
CONSONANTS_UPPER = 'BCDFGHJKLMNPQRSTVWXYZ'

class SubMessage(object):
    def __init__(self, text):

        self.message_text = text
        self.valid_words = load_words(WORDLIST_FILENAME)
    
    def get_message_text(self):

        return self.message_text

    def get_valid_words(self):

        return self.valid_words[:]
                
    def build_transpose_dict(self, vowels_permutation):

        transpose_dict = {}

        for i in range(5):
            transpose_dict[VOWELS_LOWER[i]] = vowels_permutation[i]
            transpose_dict[VOWELS_UPPER[i]] = vowels_permutation[i].upper()
        for i in range(21):
            transpose_dict[CONSONANTS_LOWER[i]] = CONSONANTS_LOWER[i]
            transpose_dict[CONSONANTS_UPPER[i]] = CONSONANTS_UPPER[i]

        return transpose_dict
    
    def apply_transpose(self, transpose_dict):
        
        encrypted_text = []

        for char in self.message_text:
            if char in transpose_dict:
                encrypted_text.append(transpose_dict[char])
            else:
                encrypted_text.append(char)
        
        return ''.join(encrypted_text)
        
vowel = "aeiou"

l = []
ok = [0] * 5

def g():
    vowel = "aeiou"

    l = []
    ok = [0] * 5

    def Try(cnt, p):
        if(cnt == 5):
            l.append(''.join(p))
            return
        for i in range(5):
            if ok[i] == 0:
                ok[i] = 1
                p.append(vowel[i])
                Try(cnt+1, p)
                ok[i] = 0
                p.pop()

    p = []
    Try(0, p)

    return l

L = g()

class EncryptedSubMessage(SubMessage):
    def __init__(self, text):

        SubMessage.__init__(self, text)

    def decrypt_message(self):

        best_decrypted_message = self.message_text
        max_valid_words = 0

        for s in L:
            decrypted_message = self.apply_transpose(self.build_transpose_dict(s))
            words = decrypted_message.split()
            cnt = 0

            for word in words:
                if is_word(self.valid_words, word):
                    cnt += 1
                
            if cnt > max_valid_words:
                max_valid_words = cnt
                best_decrypted_message = decrypted_message
        
        return best_decrypted_message
    

if __name__ == '__main__':

    # Example test case
    message = SubMessage("Hello World!")
    permutation = "eaiuo"
    enc_dict = message.build_transpose_dict(permutation)
    print("Original message:", message.get_message_text(), "Permutation:", permutation)
    print("Expected encryption:", "Hallu Wurld!")
    print("Actual encryption:", message.apply_transpose(enc_dict))
    enc_message = EncryptedSubMessage(message.apply_transpose(enc_dict))
    print("Decrypted message:", enc_message.decrypt_message())
     
    #TODO: WRITE YOUR TEST CASES HERE