with open("the_choices_file.csv", "r") as file:
    lines = file.readlines()

print("The Itsy Bitsy Aardvark\n")
choices = []

for line in lines:
    line = line.replace("\n", "")
    row_choices = line.split(",")
    choices.append(row_choices)

letters = "abcde"

def get_user_choice(row_choices):

    print("Please choose " + row_choices[0] + ":")

    for number in range(1, 6):
        print(letters[number - 1] + ". " + row_choices[number])


    user_choice = input("Enter choice (a-e): ")
    user_choice = user_choice.lower()

    while user_choice not in ["a", "b", "c", "d", "e", "1", "2", "3", "4", "5"]:
        user_choice = input("Enter choice (a-e): ")
        user_choice = user_choice.lower()

    if user_choice in "12345":
        user_choice = int(user_choice)
    else:
        if user_choice == "a":
            user_choice = 1
        elif user_choice == "b":
            user_choice = 2
        elif user_choice == "c":
            user_choice = 3
        elif user_choice == "d":
            user_choice = 4
        elif user_choice == "e":
            user_choice = 5

    return row_choices[user_choice]

selected_words = []

for row in choices:
    selected_words.append(get_user_choice(row))


with open("the_story_file.txt", "r") as file:
    story = file.read()

for number, word in enumerate(selected_words, start=1):
    story = story.replace("_" + str(number) + "_", word.upper())

print("\nYour Completed Story:\n\n" + story)