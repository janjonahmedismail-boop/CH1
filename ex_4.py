#Ask the user for a sentence. Print the first character and how many times it appears, then print the last character and how many times it appears
sentence = input("Enter a sentence: ")
 
if sentence:
    first = sentence[0]
    last = sentence[-1]
 
    print("First character:", first)
    print("Count:", sentence.count(first))
 
    print("Last character:", last)
    print("Count:", sentence.count(last))
else:
    print("Please enter a sentence.")
