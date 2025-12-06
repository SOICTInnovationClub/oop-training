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
    try:
        inFile = open(file_name, 'r')
        # wordlist: list of strings
        wordlist = []
        for line in inFile:
            wordlist.extend([word.lower() for word in line.split(' ')])
        print("  ", len(wordlist), "words loaded.")
        return wordlist
    except FileNotFoundError:
        print(f"Warning: File {file_name} not found!")
        return []

def is_word(word_list, word):
    '''
    Determines if word is a valid word, ignoring
    capitalization and punctuation

    word_list (list): list of words in the dictionary.
    word (string): a possible word.
    
    Returns: True if word is in word_list, False otherwise
    '''
    word = word.lower()
    word = word.strip(" !@#$%^&*()-_+={}[]|\:;'<>?,./\"")
    return word in word_list

def get_story_string():
    """
    Returns: a story in encrypted text.
    """
    try:
        f = open("story.txt", "r")
        story = str(f.read())
        f.close()
        return story
    except FileNotFoundError:
        print("Warning: story.txt not found!")
        return ""

### END HELPER CODE ###

WORDLIST_FILENAME = 'words.txt'

class Message(object):
    def __init__(self, text):
        '''
        Initializes a Message object
                
        text (string): the message's text

        a Message object has two attributes:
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

    def build_shift_dict(self, shift):
        '''
        Creates a dictionary that can be used to apply a cipher to a letter.
        The dictionary maps every uppercase and lowercase letter to a
        character shifted down the alphabet by the input shift. The dictionary
        should have 52 keys of all the uppercase letters and all the lowercase
        letters only.        
        
        shift (integer): the amount by which to shift every letter of the 
        alphabet. 0 <= shift < 26

        Returns: a dictionary mapping a letter (string) to 
                 another letter (string). 
        '''
        lower_keys = string.ascii_lowercase
        upper_keys = string.ascii_uppercase
        shift_dict = {}

        for i in range(26):
            # Map lowercase
            shift_dict[lower_keys[i]] = lower_keys[(i + shift) % 26]
            # Map uppercase
            shift_dict[upper_keys[i]] = upper_keys[(i + shift) % 26]
        
        return shift_dict

    def apply_shift(self, shift):
        '''
        Applies the Caesar Cipher to self.message_text with the input shift.
        Creates a new string that is self.message_text shifted down the
        alphabet by some number of characters determined by the input shift        
        
        shift (integer): the shift with which to encrypt the message.
        0 <= shift < 26

        Returns: the message text (string) in which every character is shifted
             down the alphabet by the input shift
        '''
        mapping_dict = self.build_shift_dict(shift)
        encrypted_text = []
        for char in self.message_text:
            if char in mapping_dict:
                encrypted_text.append(mapping_dict[char])
            else:
                encrypted_text.append(char)
        return "".join(encrypted_text)

class PlaintextMessage(Message):
    def __init__(self, text, shift):
        '''
        Initializes a PlaintextMessage object        
        
        text (string): the message's text
        shift (integer): the shift associated with this message

        A PlaintextMessage object inherits from Message and has five attributes:
            self.message_text (string, determined by input text)
            self.valid_words (list, determined using helper function load_words)
            self.shift (integer, determined by input shift)
            self.encryption_dict (dictionary, built using shift)
            self.message_text_encrypted (string, created using shift)

        '''
        Message.__init__(self, text)
        self.shift = shift
        self.encryption_dict = self.build_shift_dict(shift)
        self.message_text_encrypted = self.apply_shift(shift)

    def get_shift(self):
        '''
        Used to safely access self.shift outside of the class
        
        Returns: self.shift
        '''
        return self.shift

    def get_encryption_dict(self):
        '''
        Used to safely access a copy self.encryption_dict outside of the class
        
        Returns: a COPY of self.encryption_dict
        '''
        return self.encryption_dict.copy()

    def get_message_text_encrypted(self):
        '''
        Used to safely access self.message_text_encrypted outside of the class
        
        Returns: self.message_text_encrypted
        '''
        return self.message_text_encrypted

    def change_shift(self, shift):
        '''
        Changes self.shift of the PlaintextMessage and updates other 
        attributes determined by shift.        
        
        shift (integer): the new shift that should be associated with this message.
        0 <= shift < 26

        Returns: nothing
        '''
        self.shift = shift
        self.encryption_dict = self.build_shift_dict(shift)
        self.message_text_encrypted = self.apply_shift(shift)


class CiphertextMessage(Message):
    def __init__(self, text):
        '''
        Initializes a CiphertextMessage object
                
        text (string): the message's text

        a CiphertextMessage object has two attributes:
            self.message_text (string, determined by input text)
            self.valid_words (list, determined using helper function load_words)
        '''
        # --- ĐÃ SỬA LỖI TẠI DÒNG DƯỚI ĐÂY ---
        Message.__init__(self, text) 

    def decrypt_message(self):
        '''
        Decrypt self.message_text by trying every possible shift value
        and find the "best" one. We will define "best" as the shift that
        creates the maximum number of real words when we use apply_shift(shift)
        on the message text. If s is the original shift value used to encrypt
        the message, then we would expect 26 - s to be the best shift value 
        for decrypting it.

        Returns: a tuple of the best shift value used to decrypt the message
        and the decrypted message text using that shift value
        '''
        best_shift = 0
        max_valid_words = 0
        best_message = ""

        # Try all possible shifts from 0 to 25
        for s in range(26):
            # Apply shift to the current ciphertext
            decrypted_try = self.apply_shift(s)
            
            # Split into words to check validity
            words = decrypted_try.split(' ')
            valid_count = 0
            
            # Count valid words
            for word in words:
                if is_word(self.valid_words, word):
                    valid_count += 1
            
            # Update best shift if we found more valid words
            if valid_count > max_valid_words:
                max_valid_words = valid_count
                best_shift = s
                best_message = decrypted_try
                
        return (best_shift, best_message)

if __name__ == '__main__':

    # Example test case (PlaintextMessage)
    plaintext = PlaintextMessage('hello', 2)
    print('Expected Output: jgnnq')
    print('Actual Output:', plaintext.get_message_text_encrypted())

    # Example test case (CiphertextMessage)
    ciphertext = CiphertextMessage('jgnnq')
    print('Expected Output:', (24, 'hello'))
    print('Actual Output:', ciphertext.decrypt_message())

    # TODO: WRITE YOUR TEST CASES HERE
    print("\n------------------------------")
    print("MY CUSTOM TEST CASES:")
    
    # 1. Test PlaintextMessage
    print("\n1. Testing PlaintextMessage:")
    my_msg = PlaintextMessage("Python is awesome!", 4)
    print("Original:", my_msg.get_message_text())
    print("Shift:", my_msg.get_shift())
    print("Encrypted:", my_msg.get_message_text_encrypted())
    
    # Thay đổi shift
    print("-> Changing shift to 1...")
    my_msg.change_shift(1)
    print("New Encrypted:", my_msg.get_message_text_encrypted())

    # 2. Test CiphertextMessage
    print("\n2. Testing CiphertextMessage:")
    # Giả sử ta có chuỗi đã mã hóa: "Python is awesome!" -> shift 1 -> "Qzuipo jt bxftpnf!"
    encrypted_str = "Qzuipo jt bxftpnf!" 
    cipher_msg = CiphertextMessage(encrypted_str)
    
    # Giải mã
    result = cipher_msg.decrypt_message()
    print(f"Input Encrypted: {encrypted_str}")
    print(f"Best Shift found: {result[0]}")
    print(f"Decrypted Text: {result[1]}")

    # TODO: best shift value and unencrypted story 
    print("\n------------------------------")
    print("DECODING STORY.TXT:")
    
    story_text = get_story_string()
    if story_text:
        story_cipher = CiphertextMessage(story_text)
        decoded_story = story_cipher.decrypt_message()
        print(f"Best Shift: {decoded_story[0]}")
        print("Story Content:\n")
        print(decoded_story[1])
    else:
        print("Could not load story.txt to decrypt.")