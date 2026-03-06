print("Welcome to the Story O' Matic 5000! Just anwers a few short questions and enjoy your story.")
fav_season = input("What is your favourite season? ")
fav_place = input("What is your favorite place? ")
epic_person = input("Name an epic person. ")
epic_adjective = input("How would you describe an epic person? ")
protaganist_item = input("What would you give to a protaganist? ")
scary_thing = input("Name something scary. ")
scarything_number = input("how many scary things are there? ")
int_scarything_number = int(scarything_number)
scarything_number = int_scarything_number / 3
int_scarything_number = str(scarything_number)
scarything_number = int_scarything_number
closing = input("When is your favourite place closed? ")
storypart1 = "On a wonderful " + fav_season + " day our hero, Quindarious Gooch, is on his way to the " + fav_place + ". "
storypart2 = "On his way, he encounters the " + epic_adjective + " " + epic_person + ". " + epic_person + " gives our protaganist a " + protaganist_item + " to help him on his quest! "
storypart3 = "Oh no! A horde of " + scarything_number + " " + scary_thing + " has appeared! Good thing our hero has " + protaganist_item + " that " + epic_person + " gave him. "
storypart4 = "After a fierce battle, Quindarius Gooch defeats the " + scary_thing + " and finally makes it to the " + fav_place + ". Unfortunately, today is " + closing + " and " + fav_place + " is closed."
print(storypart1 + storypart2)
print(storypart3 + storypart4)
