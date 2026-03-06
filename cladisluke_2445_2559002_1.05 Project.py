#Intro
print('''A day in the life of a BHS student:
Welcome to an amazing MadLib, where I
will ask you to input words to create a story.
Enjoy the unexpected result!''')
#Variables
name = input("Enter a proper noun: ")
adj1 = input("Enter an adjective: ")
adj2 = input("Enter an adjective: ")
noun1 = input("Enter an object: ")
num1 = input("Enter a number: ")
food = input("Enter a food: ")
drink = input("Enter a liquid: ")
adj3 = input("Enter an adjective: ")
s_obj = input("Enter a sharp object: ")
num2 = input("Enter a number: ")
verb1 = input("Enter a verb: ")
noun2 = input("Enter a noun: ")
emotion1 = input("Enter an emotion: ")
emotion2 = input("Enter an emotion: ")
#Story
print('''Our student, '''+name+''' went to their eagle block class, where they received a '''+adj1+''' Yondr pouch. 
'''+name+''' was horrified by this, as they couldn't access their '''+adj2+''' phone. At first '''+name+
''' tried to live
without using their phone, but then they tried banging it against a '''+noun1+'''.
That didn't work, so our hero tried to forget about it during lunch. They ate '''+str(int(num1)*2)+'''
servings of '''+food+''' and drank '''+str(int(num1)*3)+''' cups of '''+drink+'''. He felt very '''+adj3+''' afterwards.''')
print('''Then '''+name+''' had the great idea of cutting the pouch using a '''+s_obj+'''. He finally opened it,
but a teacher saw him do it and he was fined $'''+str(int(num2)*5)+'''. Dejected, '''+name+''' tried to '''+verb1+''' the Yonder pouch.
They finally ended the day, feeling '''+emotion1+''' and '''+emotion2+''' before falling asleep and dreaming of a '''+noun2+'''.''')
