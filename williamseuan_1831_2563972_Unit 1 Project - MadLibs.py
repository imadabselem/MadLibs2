print("Welcome to my Mad Lib!\n\nI may ask you for nouns, verbs, adjectives, proper nouns and adverbs, or numbers, and using those words I will provide a story.\n\n- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -\n")

n1=input("Please give a noun: ")
n2=input("Name any place: ")
v1=input("Now please give a verb: ")
i1=int(input("How about a number?: "))
i2=int(input("Another number please: "))
a1=input("I'll need an adjective as well: ")
pn1=input("Finally, give the character a name: ")
print("\n- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -\n")

print(pn1+" was "+v1+"ing through "+n2+" when suddenly, they saw many "+a1+" "+n1+"s. There were so many, "+pn1+" could've sworn there were at least "+str(i1)+" of them, so they"+" ran"*i2+" back home!")
