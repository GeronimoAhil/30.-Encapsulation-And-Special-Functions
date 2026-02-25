class reverse:

    def __init__(self,python):
        self.python = python
    
    def reverse_words(self):
        words = self.python.split()

        reversed_words = words[::-1]
        reversed_string = ' '.join(reversed_words)
        return reversed_string
    
text = "Hello, Good morning!"
reverser = reverse(text)
reversed_text = reverser.reverse_words()
print("Original string: ", text)
print("\nReversed string: ", reversed_text)