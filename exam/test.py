# stringman.py

class StringMan:
    #set class
    def __init__(self, string, delimiter):
        self.string = string
        self.delimiter = delimiter

    def strLength(self):
        # print the length using .len
        print("The lengt of the string is: ",len(self.string))

    def cutString(self):
        # Split string to a list using .delimiter
        return self.string.split(self.delimiter)

    def showWordAt(self, string_list, index):
        # Print the word at the given index
        print("The word for index 3 is :",string_list[index])

    def showIndexAt(self, string_list, word):
        # Print the index of the word in the list
        print("The index for the word sentence is: ",string_list.index(word))
