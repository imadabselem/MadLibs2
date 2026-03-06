import random

y = random.randint(1,1)

print("Welcome to mad lib. There is 1 madlib total and it is randomly picked." + "\n")
print("You will be asked a series of questions, answer them then see the story at the end!")



if y == 1:
    Name1 = input("Make up a name with 4 middle names. ")
    Quote1 = input("Make up a quote that sounds wise and smart but isn't ")
    Despair2 = input("Shocked sound effect ")
    Adjective1 = input("Adjective that makes you sound superior ")
    Name2 = input("Make up a new word ")
    Say1 = input("Something you'd say after hearing something stupid ")
    Despair1 = input("Scream ")
    Adjective3 = input("Your live reaction to this face _> -_- ")
    MilitaryTactic2 = input("2 words ")
    Name4 = input("Name that sounds suspicously normal ")
    Relief1 = input("What you would say after getting something finally done after like 3 hours ")
    Adjective2 = input("What word do you feel when you hear the word unrelevant? ")
    Name3 = input("A name that sounds loyal ")
    MasterMind1 = input("Any tool ")
    Number1 = input("Give a number. A NUMBER. ex.) not ten, 10! ")
    Quote2 = input("Make up a quote that some philosopher would make in the ancient times that can gaslight people ")
    Verb1 = input("A verb that sounds apologetic ")
    MilitaryTactic1 = input("Make up a name for a philosophic quote ")
    Noun1 = input("A place that sounds wrong ")
    Illegal1 = input("A word you'd use when you catch someone doing something ")
    Name5 = input("A name you'd give a rival ")
    Action1 = input("Something you'd say to a villian if you were a superhero ")

    int(Number1)
    Number1 = Number1 * 7
    str(Number1)

    a = "Madlib 1: The military tactics:\n" + Name1 + " We have to fight the " + Name2 + " and whatever shall we do oh great " + Name1 + "?" + "\n"
    b = "Don't worry " + Name3 + ", I am the " + Adjective1 + " " + Name1 + "-\n" + "Sir that's not my name my name is " + Name4 + "\n" + "SILENCE! You dare disrupt the " + Adjective1 + " " + Name1 + "? You're lucky you aren't in the " + Noun1 + "!\n"
    c = "Sorry sir, i'll be more " + Verb1 + ".\n" + Relief1 + " Now to defeat the enemy we shall use the " + MilitaryTactic1 + "! It states how " + Quote1 + "\n"
    d = "Woah sir that is the " + Adjective2 + " thing ive ever heard. I see the enemy though, so get ready to " + Action1 + "!" + "\n"
    e = "Hi I am your enemy and my name is the " + Name5 + " and you are cooked after I use the " + MilitaryTactic2 + " which states " + Quote2 + ". Now you will " + Action1 + " " + Name1 + "." + "\n"
    f = "Wow you guys are so " + Adjective3 + " at this!" +  "\n" + Despair1 + ", wait I WILL USE THE " + MasterMind1 + "\n"
    g = "No BUT I am the enemy and that is " + Illegal1 + "! " + Despair2 +  "\n" + "Yay we WON the battle! that was " + Say1 + "\n"
    h = "Now every one give me " + Number1 + "pushups!"
    print(a + b + c + d + e + f + g + h)
