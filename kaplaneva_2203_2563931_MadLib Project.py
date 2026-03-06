#Intro
print('A Piglet Adventure: Madlib. \n Welcome! You are about to enter a word game. \n I will prompt you for nouns, verbs, adjectives, proper nouns, and adverbs. \n Using those words I will create an exhilirating story for you!')

#Questions
prompt1= 'Enter a place'
prompt2= 'Enter an adjective'
prompt3= 'Enter a verb'
prompt4= 'Enter a noun'
prompt5= 'Enter an adverb'
prompt6= 'Enter a number'
prompt7= 'Enter a proper noun'

#Userinput
place1=input(prompt1)
adjective1= input(prompt2)
adjective2= input(prompt2)
adjective3= input(prompt2)
adjective4= input(prompt2)
verb1=input(prompt3)
verb2=input(prompt3)
verb3=input(prompt3)
adverb1=input(prompt5)
adverb2= input(prompt5)
noun1=input(prompt4)
noun2=input(prompt4)
noun3=input(prompt4)
noun4=input(prompt4)
noun5=input(prompt4)
noun6=input(prompt4)
number1=int(input(prompt6))+2
propernoun1= input(prompt7)

#Story
print('Once upon a time, there lived a' + adjective1 + ' piglet by the name of' + propernoun1 + '. She was quite' + adjective2 + ' and wore a' + noun1 + '.\n Unlike other piglets, this one could' + verb1 + ' which was odd because pigs are not supposed to' + verb1 + '.\n  Not' + verb2 + ', not' + verb3 + ' but' + verb1 + '!\n The piglet discovered their talent after eating a' + noun2 + '.')
print('Now, you may be wondering, was it a normal day? No. One' + adjective3 + ' afternoon,' + propernoun1 + ' flew over' + place1 + ' at ' + str(number1) + ' feet high, scaring the' + noun3 + ',' + noun4 + ', and' + noun5 + '. Everyone watching reacted' + adverb1 + ', convinced they were witnessing something' + adjective4 + '.')
print('The pig eventually landed on a' + noun6 + ' and celebrated' + adverb2 + '. And from that day on, whenever something impossible happened, someone would shake their head and say, ''Well, I guess pigs can really fly!''')
