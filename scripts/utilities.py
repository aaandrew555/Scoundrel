import os
os.system("color")



# File Functions
def ReadFile(file_name):
    try:
        file = open(file_name, "r", encoding='utf-8')
        content = file.read()
    except Exception as e:
        print("Couldn't open the file '{}'!".format(file_name))
    else:
        return content
    finally:
        file.close()

def WriteFile(file_name, text):
    try:
        file = open(file_name, "w")
        file.write(text)
    except Exception as e:
        print("Couldn't write to the file '{}'!".format(file_name))
    finally:
        file.close()



# Color Printing
colors = {
    "black": "\033[0;30m",
    "red": "\033[0;31m",
    "green": "\033[0;32m",
    "brown": "\033[0;33m",
    "blue": "\033[0;34m",
    "purple": "\033[0;35m",
    "cyan": "\033[0;36m",
    "light_gray": "\033[0;37m",
    "dark_gray": "\033[1;30m",
    "light_red": "\033[1;31m",
    "light_green": "\033[1;32m",
    "yellow": "\033[1;33m",
    "light_blue": "\033[1;34m",
    "light_purple": "\033[1;35m",
    "light_cyan": "\033[1;36m",
    "light_white": "\033[1;37m",
    "bold": "\033[1m",
    "faint": "\033[2m",
    "italic": "\033[3m",
    "underline": "\033[4m",
    "blink": "\033[5m",
    "negative": "\033[7m",
    "crossed": "\033[9m",
    "end": "\033[0m"
}

def ColorPrint(text, color):
	print(ColorStr(text, color))

def ColorStr(text, color):
	if isinstance(color, list):
		all_colors = ""
		for clr in color:
			all_colors += colors[clr]
		return all_colors + text + colors["end"]
	else:
		return colors[color] + text + colors["end"]

# Function to change color of the game
death_colors = [colors["light_white"], colors["bold"], colors["light_gray"], colors["dark_gray"], colors["black"], colors["end"]]
def ChangeColors(color):
    for key in list(colors.keys()):
        colors[key] = color
    print(color)



# Printing Functions
def NewLine(number = 1):
	print("\n" * (number - 1))



# Utility Functions
def GetElement(array, index):
    if index < 0:
        return -1
    try:
        return array[index]
    except:
        return -1

def GetInt(number):
    try:
        return int(number)
    except:
        return -1