# Problem Set 4C
# Name: <your name here>
# Collaborators:
# Time Spent: x:xx

import string

def get_permutations(sequence):
    '''
    Enumerate all permutations of a given string

    sequence (string): an arbitrary string to permute. Assume that it is a
    non-empty string.  

    You must use recursion for this part.

    Returns: a list of all permutations of sequence

    Example:
    >>> get_permutations('abc')
    ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']

    Note: depending on your implementation, you may return the permutations in
    a different order than what is listed here.
    '''
    if len(sequence) <= 1:
        return [sequence]
    else:
        perms = []
        first_char = sequence[0]
        next_chars = sequence[1:]
        # Recursive call
        perms_of_rest = get_permutations(next_chars)
        for p in perms_of_rest:
            for i in range(len(p) + 1):
                # Insert the first character into all possible positions
                perms.append(p[:i] + first_char + p[i:])
        return sorted(list(set(perms))) # Return unique sorted permutations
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
        '''
        Initializes a SubMessage object
                
        text (string): the message's text

        A SubMessage object has two attributes:
            self.message_text (string, determined by input text)
            self.valid_words (list, determined using helper function load_words)
        '''
        self.message_text = text
        self.valid_words = load_words(WORDLIST_FILENAME)
    
    def get_message_text(self):
        '''
        Used to safely access self.message_text outside of the class
        
        Returns: self.message_text
        '''
        return self.message_text

    def get_valid_words(self):
        '''
        Used to safely access a copy of self.valid_words outside of the class.
        This helps you avoid accidentally mutating class attributes.
        
        Returns: a COPY of self.valid_words
        '''
        return self.valid_words[:]
                
    def build_transpose_dict(self, vowels_permutation):
        '''
        vowels_permutation (string): a string containing a permutation of vowels (a, e, i, o, u)
        
        Creates a dictionary that can be used to apply a cipher to a letter.
        The dictionary maps every uppercase and lowercase letter to an
        uppercase and lowercase letter, respectively. Vowels are shuffled 
        according to vowels_permutation. The first letter in vowels_permutation 
        corresponds to a, the second to e, and so on in the order a, e, i, o, u.
        The consonants remain the same. The dictionary should have 52 
        keys of all the uppercase letters and all the lowercase letters.

        Example: When input "eaiuo":
        Mapping is a->e, e->a, i->i, o->u, u->o
        and "Hello World!" maps to "Hallu Wurld!"

        Returns: a dictionary mapping a letter (string) to 
                 another letter (string). 
        '''
        
        transpose_dict = {}
        
        # Map consonants to themselves
        for char in CONSONANTS_LOWER:
            transpose_dict[char] = char
        for char in CONSONANTS_UPPER:
            transpose_dict[char] = char
            
        # Map vowels based on permutation
        # VOWELS_LOWER is 'aeiou'
        for i in range(5):
            # Mapping lowercase
            transpose_dict[VOWELS_LOWER[i]] = vowels_permutation[i]
            # Mapping uppercase
            transpose_dict[VOWELS_UPPER[i]] = vowels_permutation[i].upper()
        
        return transpose_dict
    
    def apply_transpose(self, transpose_dict):
        '''
        transpose_dict (dict): a transpose dictionary
        
        Returns: an encrypted version of the message text, based 
        on the dictionary
        '''
        
        encrypted_text = []
        for char in self.message_text:
            if char in transpose_dict:
                encrypted_text.append(transpose_dict[char])
            else:
                # Keep punctuation, spaces, numbers, etc. as is
                encrypted_text.append(char)
        return "".join(encrypted_text)
        
class EncryptedSubMessage(SubMessage):
    def __init__(self, text):
        '''
        Initializes an EncryptedSubMessage object

        text (string): the encrypted message text

        An EncryptedSubMessage object inherits from SubMessage and has two attributes:
            self.message_text (string, determined by input text)
            self.valid_words (list, determined using helper function load_words)
        '''
        SubMessage.__init__(self, text)

    def decrypt_message(self):
        '''
        Attempt to decrypt the encrypted message 
        
        Idea is to go through each permutation of the vowels and test it
        on the encrypted message. For each permutation, check how many
        words in the decrypted text are valid English words, and return
        the decrypted message with the most English words.
        
        If no good permutations are found (i.e. no permutations result in 
        at least 1 valid word), return the original string. If there are
        multiple permutations that yield the maximum number of words, return any
        one of them.

        Returns: the best decrypted message    
        
        Hint: use your function from Part 4A
        '''
        vowel_perms = get_permutations(VOWELS_LOWER)
        max_valid_words = 0
        best_message = self.message_text # Default return original if no words found
        
        for p in vowel_perms:
            # Build transpose dict for this permutation attempt
            # Note: We treat the permutation as the key to transform current text
            temp_dict = self.build_transpose_dict(p)
            decrypted_attempt = self.apply_transpose(temp_dict)
            
            # Count valid words in this attempt
            valid_count = 0
            words = decrypted_attempt.split()
            for w in words:
                if is_word(self.valid_words, w):
                    valid_count += 1
            
            # Update best message if we found more valid words
            if valid_count > max_valid_words:
                max_valid_words = valid_count
                best_message = decrypted_attempt
                
        return best_message
    

if __name__ == '__main__':

    # Example test case
    print("--- Example Test Case ---")
    message = SubMessage("Hello World!")
    permutation = "eaiuo"
    enc_dict = message.build_transpose_dict(permutation)
    print("Original message:", message.get_message_text(), "Permutation:", permutation)
    print("Expected encryption:", "Hallu Wurld!")
    print("Actual encryption:", message.apply_transpose(enc_dict))
    enc_message = EncryptedSubMessage(message.apply_transpose(enc_dict))
    print("Decrypted message:", enc_message.decrypt_message())
     
    #TODO: WRITE YOUR TEST CASES HERE
    print("\n--- Student Test Case 1: SubMessage ---")
    # Test case: Simple encryption with a different permutation
    msg1 = SubMessage("Python is fun")
    perm1 = "uoeia" # a->u, e->o, i->e, o->i, u->a
    dict1 = msg1.build_transpose_dict(perm1)
    print("Input: 'Python is fun', Permutation: 'uoeia'")
    # P(y)th(o->i)n (i->e)s f(u->a)n => Pythin es fan
    print("Expected: Pythin es fan")
    print("Actual:", msg1.apply_transpose(dict1))

    print("\n--- Student Test Case 2: SubMessage ---")
    # Test case: Check uppercase handling and punctuation
    msg2 = SubMessage("Eat? No, Tea!")
    perm2 = "iouea" # a->i, e->o, i->u, o->e, u->a
    dict2 = msg2.build_transpose_dict(perm2)
    print("Input: 'Eat? No, Tea!', Permutation: 'iouea'")
    # E(->O)at(a->i)? N(o->e), T(e->o)a(a->i)! => Oit? Ne, Tei!
    print("Expected: Oit? Ne, Tei!")
    print("Actual:", msg2.apply_transpose(dict2))

    print("\n--- Student Test Case 3: EncryptedSubMessage ---")
    # Test case: Decrypting a known string
    # "Like a rolling stone" -> encrypted with 'uoeia' (i->e, e->o, a->u, o->i)
    # L(i->e)k(e->o) (a->u) r(o->i)ll(i->e)ng st(o->i)n(e->o) -> Leko u rilleng stino
    encrypted_text1 = "Leko u rilleng stino"
    enc_msg_obj1 = EncryptedSubMessage(encrypted_text1)
    print(f"Input Encrypted: '{encrypted_text1}'")
    print("Expected Decrypted: Like a rolling stone")
    print("Actual Decrypted:", enc_msg_obj1.decrypt_message())

    print("\n--- Student Test Case 4: EncryptedSubMessage ---")
    # Test case: String with no valid decryption (should return original)
    # Or a string with numbers/symbols heavily involved
    nonsense_text = "Xyz 123"
    enc_msg_obj2 = EncryptedSubMessage(nonsense_text)
    print(f"Input Encrypted: '{nonsense_text}'")
    print("Expected Decrypted: Xyz 123 (Or unchanged since no vowels/words found)")
    print("Actual Decrypted:", enc_msg_obj2.decrypt_message())
