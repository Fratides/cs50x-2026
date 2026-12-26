words = set() #Here we will store the words from the dictionary.

def check(word):
    return word.lower() in words #This function checks if the word is in the dictionary. It converts the word to lowercase before checking, so that the check is case-insensitive.

def load(dictionary):
    with open(dictionary) as file:
        words.update(file.read().splitlines())
        return True #This function loads the words from the dictionary file into the set. It returns True if the file was loaded successfully.

def size():
    return len(words) #This function returns the number of words in the dictionary.

def unload():
    return True #This function unloads the dictionary from memory. In this case, it simply returns True since we are using a set to store the words, which will be automatically garbage collected when the program ends.
