import random

def original_text(lines):
    print("----------------------------------\nOriginal Text\n----------------------------------")
    for line in lines:
        print(line, end="")



with open("ateam_Original.txt", "r") as file:
    lines = file.readlines()

def change_text(lines):
    random_line = random.randrange(len(lines))
    changed_lines = []
    for number, line in enumerate(lines, start=1):
        if number - 1 != random_line:
            line = line.replace("\n", "")


            if len(line) > 20:
                line = line.lower()
            else:
                line = line.upper()

            new_line = str(number) + ":" + " " + line
            changed_lines.append(new_line)
        else:
            changed_lines.append("")
    return changed_lines

changed_lines = change_text(lines)
original_text(lines)

print("\n\n----------------------------------\nAltered Text\n----------------------------------")


for line in changed_lines:
    print(line)

filename = "ateam_Changed.txt"
mode = "w"

altered_file = open(filename, mode)
for line in changed_lines:
    altered_file.write(line + "\n")
altered_file.close()