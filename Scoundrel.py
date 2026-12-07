import random
import time
import os
import json
import random
from scripts.utilities import *



# Import files
dialogues = json.loads(ReadFile("texts/dialogues.json"))
card_art = {
	"hearts": ReadFile("texts/cards/hearts.txt"),
	"diamonds": ReadFile("texts/cards/diamonds.txt"),
	"clubs": ReadFile("texts/cards/clubs.txt"),
	"spades": ReadFile("texts/cards/spades.txt"),
	"joker": ReadFile("texts/cards/joker.txt")
}
card_height = len(card_art["hearts"].split("\n"))
card_width = len(card_art["hearts"].split("\n")[0])
title = ReadFile("texts/title.txt")



# Variables
suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
#ranks_words = ["Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Jack", "Queen", "King", "Ace"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King", "Ace"]
suit_symbols = {
	"Hearts": "♥",
	"Diamonds": "♦",
	"Clubs": "♣",
	"Spades": "♠"
}
selected_card = None



# Card class
class Card():
	def __init__(self, rank, suit):
		# Variables
		self.value = 0
		self.health = 1
		self.rank = rank
		self.suit = suit
		try:
			self.value = ranks.index(rank) + 2
			self.health = self.value
		except:
			pass

	def __str__(self):
		# Print Card
		if self.rank == "Joker":
			return ColorStr("{suit} {rank}".format(suit = self.suit, rank = self.rank), self.print_color)
		else:
			return ColorStr("{rank}{suit}".format(suit = suit_symbols[self.suit], rank = self.rank), self.print_color)
			#return ColorStr("{rank} of {suit}".format(suit = self.suit, rank = self.rank), self.print_color)

	@property
	def print_color(self):
		global selected_card
		if selected_card != None and selected_card != self:
			return "dark_gray"
		match self.suit:
			case "Red":
				return "red"
			case "Black":
				return "purple"
			case "Hearts":
				return "light_red"
			case "Diamonds":
				return "brown"
			case "Clubs":
				return "cyan"
			case "Spades":
				return "light_purple"
		return ""

	@property
	def color(self):
		if self.suit == "Hearts" or self.suit == "Diamonds" or self.suit == "Red":
			return "Red"
		else:
			return "Black"

	@property
	def type(self):
		match self.suit:
			case "Red":
				return "squire"
			case "Black":
				return "thief"
			case "Hearts":
				if self.rank == "Ace":
					return "potion"
				elif self.value >= 11 and self.value <= 13:
					return "ally"
				else:
					return "potion"
			case "Diamonds":
				if self.rank == "Ace":
					return "weapon"
				elif self.value >= 11 and self.value <= 13:
					return "blacksmith"
				else:
					return "weapon"
			case "Clubs":
				if self.rank == "Ace":
					return "enemy"
				elif self.value >= 11 and self.value <= 13:
					return "curse"
				else:
					return "enemy"
			case "Spades":
				return "enemy"
		return ""

	@property
	def title(self):
		match self.suit:
			case "Red":
				return "Squire"
			case "Black":
				return "Thief"
			case "Hearts":
				if self.rank == "Ace":
					return "The Cure"
				elif self.rank == "King":
					return "Knight"
				elif self.rank == "Queen":
					return "Adventurer"
				elif self.rank == "Jack":
					return "Companion"
				else:
					return "Health Potion"
			case "Diamonds":
				if self.rank == "Ace":
					return "The Excalibur"
				elif self.rank == "King":
					return "Blacksmith"
				elif self.rank == "Queen":
					return "Repair Kit"
				elif self.rank == "Jack":
					return "Tools"
				else:
					return "Weapon"
			case "Clubs":
				if self.rank == "Ace":
					return "Mini Boss"
				elif self.rank == "King":
					return "Great Curse"
				elif self.rank == "Queen":
					return "Curse"
				elif self.rank == "Jack":
					return "Minor Curse"
				else:
					return "Enemy"
			case "Spades":
				if self.rank == "Ace":
					return "The Boss"
				elif self.rank == "King":
					return "Elite Enemy"
				elif self.rank == "Queen":
					return "Elite Enemy"
				elif self.rank == "Jack":
					return "Elite Enemy"
				else:
					return "Enemy"
		return ""
	

	def TextArt(self):
		# Type
		type = self.suit.lower()
		if self.rank == "Joker":
			type = "joker"

		# Art Rank
		text_art = card_art[type]
		if len(self.rank) == 2:
			text_art = text_art.replace("A_", self.rank)
			text_art = text_art.replace(" A", self.rank)
			text_art = text_art.replace("A ", self.rank)
		else:
			text_art = text_art.replace("A", self.rank[0])
		# Joker Color
		text_art = text_art.replace("COLOR", f"{self.color:>5}")

		# Split into lines with color
		text_art = text_art.split("\n")
		for i, line in enumerate(text_art):
			text_art[i] = ColorStr(line, self.print_color) 
		#text_art.append(self.title)
		return text_art

	def IsEnemy(self):
		if self.type.startswith("enemy"):
			return True
		else:
			return False

	def IsInteraction(self):
		if self.color == "Red":
			return True
		else:
			return False

# Items
class Weapon():
	def __init__(self, card):
		self.card = card
		self.debuff = 0
		self.value = self.card.value
		self.damage = self.value - self.debuff

	def ChangeDurability(self, number = 0):
		old_damage = self.damage
		self.debuff -= number
		if self.debuff < 0:
			self.debuff = 0
		self.damage = self.value - self.debuff
		if self.damage < 0:
			self.Break()
		return self.damage - old_damage

	def Break(self):
		status = f"Your weapon {self.card.title} breaks"
		PrintDialogue(status)
		self = None

	def CanAttack(self, card):
		# Experiment
		return True
		return self.value >= card.health

	def __str__(self):
		if self.debuff == 0:
			return f"{self.card}"
		else:
			return f"{self.card}(-{self.debuff})"

class Ally():
	def __init__(self, card):
		self.card = card
		self.health = self.card.value - 10
		self.active = True
		self.debuff = 0

	def IsActive(self):
		return self.active

	def Use(self):
		self.active = False

	def Activate(self):
		self.active = True

	def __str__(self):
		if self.debuff == 0:
			return f"{self.card}"
		else:
			return f"{self.card}(-{self.debuff})"


# Decks
class CardContainer():
	cards = []

	def MoveTo(self, deck, number = -1, bottom = False):
		# Maximum cards to move
		if number == -1:
			number = len(self.cards)
		else:
			number = min(number, len(self.cards))
		# Move cards
		if bottom == True:
			deck.cards += self.cards[:number]
		else:
			deck.cards = self.cards[:number] + deck.cards
		self.cards = self.cards[number:]

	def MoveCard(self, deck, card_index = 0):
		if card_index >= len(self.cards):
			return
		# Move card
		deck.cards.append(self.cards[card_index])
		del self.cards[card_index]

	def DeleteCard(self, card_index = 0):
		del self.cards[card_index]

	def __len__(self):
		return len(self.cards)

	def IsEmpty(self):
		return len(self) == 0

	def __str__(self):
		text = "["
		for card in self.cards:
			text += str(card) + ", "
		return text.rstrip(", ") + "]"

class Deck(CardContainer):
	def __init__(self, empty = False):
		# Empty Deck
		if empty:
			self.cards = []
			return
		# Generate full deck
		self.cards = [Card("Joker", "Red"), Card("Joker", "Black")]
		for suit in suits:
			for rank in ranks:
				self.cards.append(Card(rank, suit))
		# Shuffle
		self.Shuffle()
		# Deck max size
		self.max_size = len(self.cards)

	def Shuffle(self):
		random.shuffle(self.cards)

	# def Draw(self, number = 1):
	# 	number = min(number, len(self.cards))
	# 	cards = []
	# 	for i in range(number):
	# 		cards.append(self.cards.pop(0))
	# 	return cards

class Room(CardContainer):
	def __init__(self, draw_deck, discard_deck):
		self.size = 4
		self.draw_deck = draw_deck
		self.discard_deck = discard_deck

	def AddCard(self):
		if (len(self) >= self.size) or (self.draw_deck.IsEmpty()):
			return False
		else:
			self.draw_deck.MoveTo(self, 1, True)
			return True

	def Generate(self):
		#self.draw_deck.MoveTo(self, self.size - len(self), True)
		while(self.AddCard()):
			PrintMenu()
			time.sleep(0.3)

	def DiscardCard(self, card_id):
		self.MoveCard(self.discard_deck, card_id)

	def FirstEnemy(self, weapon = None):
		for i, card in enumerate(self.cards):
			if card.IsEnemy():
				if weapon == None:
					return i
				elif weapon.CanAttack(card):
					return i
		return -1

	def FirstInteraction(self):
		for i, card in enumerate(self.cards):
			if card.IsInteraction():
				return i
		return -1

	def IsFull(self):
		return len(self) == self.size

	# How many actual cards are there that can't be skipped
	def OccupiedSlots(self):
		slots = 0
		for i in range(len(self.cards)):
			if self.cards[i].type != "thief":
				slots += 1
		return slots

	def RemoveThief(self):
		i = 0
		while(i < len(self.cards)):
			if self.cards[i].type == "thief":
				self.DiscardCard(i)
				continue
			i += 1

	def __str__(self):
		# Config
		max_wrap_lines = 2
	
		# Card Height
		card_art_height = card_height + 1
	
		# Empty
		if len(self.cards) == 0:
			return "\n" * card_art_height
	
		# --- Wrap titles ---
		def wrap_title(title):
			words = title.split()
			lines = [""]
	
			for word in words:
				if len(lines[-1]) == 0:
					lines[-1] = word
				elif len(lines[-1]) + 1 + len(word) <= card_width:
					lines[-1] += " " + word
				else:
					if len(lines) < max_wrap_lines:
						lines.append(word)
					else:
						lines[-1] += " " + word  # overflow into last line
	
			return lines
	
		wrapped_titles = [wrap_title(card.title) for card in self.cards]
	
		# Width each column should take (based on longest wrapped line)
		widths = []
		for lines in wrapped_titles:
			max_len = max(len(line) for line in lines) if lines else 0
			widths.append(max(card_width, max_len))
	
		# --- Index row ---
		text = ""
		for i, w in enumerate(widths):
			padding = w - card_width
			left = padding // 2
			right = padding - left
	
			cell = (" " * left) + str(i + 1).center(card_width) + (" " * right)
			text += cell + "  "
		text = ColorStr(text, "yellow") + "\n"
	
		# --- Card art ---
		text_block = [""] * card_art_height
		for i, card in enumerate(self.cards):
			w = widths[i]
			padding = w - card_width
			left = padding // 2
			right = padding - left
	
			for j, line in enumerate(card.TextArt()):
				text_block[j] += (" " * left) + line + (" " * right) + "  "
	
		# --- Title lines ---
		title_blocks = [""] * max_wrap_lines
		for i, (lines, w) in enumerate(zip(wrapped_titles, widths)):
			# pad lines to max_wrap_lines
			lines = lines + [""] * (max_wrap_lines - len(lines))
	
			for j in range(max_wrap_lines):
				title_blocks[j] += lines[j].center(w) + "  "
	
		return text + "\n".join(text_block) + "\n" + "\n".join(title_blocks)

# Player
class Player():
	def __init__(self):
		# Player Stats
		self.debuff = 0
		self.health_max = 20
		self.health = self.health_full
		self.runs_max = 1
		self.runs = self.runs_max
		self.run_timeout = 0
		self.run_timeout_max = 1
		# How many cards can stay in the room when player moves
		self.move_limit = 1

		# Weapon Object
		self.weapon = None

		# Ally
		self.ally = None


	@property
	def health_full(self):
		return self.health_max - self.debuff

	def ChangeHealth(self, number = 0):
		old_health = self.health
		self.health += number
		# Overflowing
		if self.health < 0:
			self.health = 0
		elif self.health > self.health_full:
			self.health = self.health_full
		# Return the health change
		return self.health - old_health

	def TakeDamage(self, damage = 0):
		self.ChangeHealth(damage * -1)

	def HasWeapon(self):
		return self.weapon != None

	def HasAlly(self):
		return self.ally != None

	def AllyActive(self):
		if (self.HasAlly()):
			return self.ally.IsActive()
		else:
			return False

	def IsDead(self):
		return self.health == 0


	# Player Actions
	def Move(self):
		# Decrease run timeout
		if player.run_timeout > 0:
			player.run_timeout -= 1
		# Activate Ally
		if (self.HasAlly()):
			self.ally.Activate()
		# Dialogue
		status = f"You move into the next room..."
		PrintDialogue(status)

	def CanRun(self):
		return player.runs >= 1 and player.run_timeout <= 0

	def Run(self):
		self.runs -= 1
		self.run_timeout = self.run_timeout_max
		# Dialogue
		status = f"You run away from the room..."
		PrintDialogue(status)

	def Punch(self, card):
		# Selected Card
		global selected_card
		selected_card = card
		# Taking Damage
		damage_total = card.health
		damage = card.health
		status = f"{card.title} attacks you for {card.health} damage"
		# Ally Blocking
		if (self.AllyActive()):
			self.ally.Use()
			damage -= self.ally.health
			if damage <= 0:
				damage = 0
			status += f"\n{self.ally.card.title} blocks {damage_total-damage} of the damage"
		self.TakeDamage(damage)
		PrintDialogue(status)
		# Death
		if self.IsDead():
			status = f"{card.title} kills you"
			Death(status)
		# Delete card
		card.health = 0

	def Attack(self, card):
		# Selected Card
		global selected_card
		selected_card = card
		# Can't attack
		if not self.weapon.CanAttack(card):
			status = f"Your weapon is too weak to kill {card.title}..."
			PrintDialogue(status)
			return False
		# Attack
		damage_difference = card.health - self.weapon.damage
		if (damage_difference <= 0):
			status = f"You kill {card.title} with your {self.weapon.card.title}"
		else:
			damage_total = damage_difference
			damage = damage_difference
			status = f"You kill {card.title} with your {self.weapon.card.title}"
			status += f"\nBut they deal you {damage_difference} damage"
			# Ally Blocking
			if (self.AllyActive()):
				self.ally.Use()
				damage -= self.ally.health
				if damage <= 0:
					damage = 0
				status += f"\n{self.ally.card.title} blocks {damage_total-damage} of the damage"
			self.TakeDamage(damage)
		# Remove Durability
		self.weapon.ChangeDurability(-1)
		if card.health > self.weapon.value:
			self.weapon.ChangeDurability(-1)
			status += f"\nYour weapon takes a greater damage from this fight"
		PrintDialogue(status)
		# Death
		if self.IsDead():
			status = f"You die while fighting {card.title}"
			Death(status)
		# Delete card
		card.health = 0
	

	def Interact(self, card):
		# Selected Card
		global selected_card
		selected_card = card
		# Weapon
		if (card.type == "weapon"):
			self.weapon = Weapon(card)
			status = f"You equip {card.title} as your weapon"
			PrintDialogue(status)
			# Delete card
			card.health = 0
		# Blacksmiths
		elif (card.type == "blacksmith"):
			fix_value = card.value - 10
			if self.HasWeapon():
				durability_change = self.weapon.ChangeDurability(fix_value)
				if durability_change == 0:
					status = f"{card.title} shrugs at you"
				elif self.weapon.debuff == 0:
					status = f"Thanks to {card.title} your weapon is now fully repaired!"
				else:
					status = f"You use {card.title} and fix your weapon by {fix_value}"
			else:
				status = f"You dismiss the {card.title}"
			PrintDialogue(status)
			# Delete card
			card.health = 0
		# Squire
		elif (card.type == "squire"):
			global draw_deck
			global discard_deck
			weapon_card = None
			for i in range(len(draw_deck.cards)):
				card_object = draw_deck.cards[i]
				if card_object.type == "weapon":
					weapon_card = draw_deck.cards.pop(i)
					discard_deck.cards.append(weapon_card)
					break
			if weapon_card != None:
				status = f"{card.title} brings you a new weapon {weapon_card.title}"
				self.weapon = Weapon(weapon_card)
			else:
				status = f"{card.title} fails to find any weapons for you..."
			PrintDialogue(status)
			# Delete card
			card.health = 0
		# Ally
		elif (card.type == "ally"):
			status = f"You recruit {card.title} as your ally!"
			self.ally = Ally(card)
			PrintDialogue(status)
			# Delete card
			card.health = 0
		# Healing
		else:
			heal = card.health
			if card.rank == "Ace":
				heal = self.health_max
			health_change = self.ChangeHealth(card.health)
			if health_change == 0:
				status = f"You are already at full health, {card.title} doesn't heal you"
			elif self.health == self.health_max:
				status = f"You use {card.title} and heal fully!"
			else:
				status = f"You use {card.title} and heal by {heal}"

			if card.rank == "Ace":
				self.debuff = 0
				status += f"\nAll of your curses are removed!"
			PrintDialogue(status)
			# Delete card
			card.health = 0

	def Discard(self, card):
		status = f"You discard of {card.title}!"
		PrintDialogue(status)
		# Delete card
		card.health = 0



# Functions
def RandomDialogue(option):
    try:
        dialogue = dialogues[option]
    except Exception as e:
        return ""
    else:
        if isinstance(dialogue, list):
            return random.choice(dialogue)
        else:
            return dialogue

def PrintDialogue(dialogue):
	PrintMenu()
	print(dialogue)
	input()

# Print Menu
def PrintMenu():
	# Print Title
	os.system('cls')
	ColorPrint(title, "dark_gray")
	NewLine(1)

	# GUI
	gui_health = f"Health: {ColorStr(f"{player.health}/{player.health_full}♥", "light_red")}"
	gui_deck = f"Deck: {len(draw_deck)}/{draw_deck.max_size}▐▐"
	if (player.HasWeapon()):
		gui_weapon = f"Weapon: {player.weapon}"
	else:
		gui_weapon = ColorStr(f"Weapon: None", "dark_gray")
	if (player.HasAlly()):
		if (player.AllyActive):
			gui_ally = f"Ally: {player.ally}"
		else:
			gui_ally = ColorStr(f"Ally: {player.ally}", "dark_gray")
	else:
		gui_ally = ColorStr(f"Ally: None", "dark_gray")
	
	print(f"{gui_health:<30} {gui_weapon:<30}")
	print(f"{gui_deck:<19} {gui_ally:<19}")
	NewLine(2)

	# Print Room
	print(room)
	NewLine(2)

def PrintColumns(items, columns_number = 2):
	total = len(items)
	rows = (total + columns_number - 1) // columns_number

	# split into columns (vertical)
	columns = []
	idx = 0
	for c in range(columns_number):
		col = []
		for r in range(rows):
			if idx >= total:
				break
			col.append(items[idx])
			idx += 1
		columns.append(col)

	# compute widths
	col_widths = []
	for col in columns:
		max_w = 0
		for text, _ in col:
			if len(text) > max_w:
				max_w = len(text)
		col_widths.append(max_w)

	# print
	for r in range(rows):
		line = ""
		for c in range(columns_number):
			if r < len(columns[c]):
				text, color = columns[c][r]
				padding = col_widths[c] - len(text)
				line += ColorStr(text, color) + (" " * padding) + "  "
		print(line)

# Gradual Death
def GameOver(message):
	timer = 0
	while(True):
		# Print
		os.system('cls')
		NewLine(2)
		print(f"  {message}")
		# Change Colours
		ChangeColors(death_colors[timer])
		timer += 1
		time.sleep(0.6)
		if timer >= len(death_colors):
			print(death_colors[0])
			time.sleep(0.5)
			quit()
		else:
			continue

def Death(message):
	ColorPrint(message, "red")
	input()
	GameOver(message)

def WinMenu():
	status = ColorStr(f"Congratulations, you have beaten the dungeon!", "green")
	print(status)
	input()
	quit()


# Actions
actions = {
	"move": 1,
	"run": 0,
	"punch": 0,
	"attack": 0,
	"use": 0,
	"discard": 0,
	"give up": 1
}

def GetAction(command):
	action = ""
	arguments = ""

	# No action
	command_list = command.lower().split()
	if (command_list == []):
		return action, arguments

	# Converting number input into an action
	action_element = GetElement(list(actions.keys()), GetInt(command_list[0]) - 1)
	if action_element != -1:
		command_list[0] = action_element
	command = " ".join(command_list)

	# Split the command into an action and arguments
	for action_name in list(actions.keys()):
		if (command + " ").startswith(action_name + " "):
			action = action_name
			command_list = command.split(action + " ", 1)
			if len(command_list) > 1:
				arguments = command_list[-1]
			break
	if action != "":
		return action, arguments
	
	# Converting partial action into action
	for action_name in list(actions.keys()):
		if (command).startswith(action_name[:1]):
			action = action_name
			if len(command_list) > 1:
				arguments = command_list[-1]
			break
	return action, arguments



# Decks and the Player
_TEST_MODE = True
player = Player()
draw_deck = Deck()
discard_deck = Deck(True)
room = Room(draw_deck, discard_deck)

# Game Loop
while (True):
	# Events and Dead cards
	i = 0
	while (i < len(room.cards)):
		card = room.cards[i]
		selected_card = card
		# Dead cards
		if card.health == 0:
			room.DiscardCard(i)
			continue
		# Curses
		if card.type == "curse":
			curse_value = card.value - 10
			if player.HasWeapon():
				status = f"Your {player.weapon.card.title} got cursed by {card.title}!"
				player.weapon.ChangeDurability(-curse_value)
			else:
				status = f"You got cursed by {card.title}!"
				player.debuff += curse_value
				player.ChangeHealth()
			PrintDialogue(status)
			room.DiscardCard(i)
			continue
		# Thief
		if card.type == "thief" and player.HasWeapon():
			status = f"{card.title} stole your {player.weapon}!"
			player.weapon = None
			PrintDialogue(status)
			room.DiscardCard(i)
			continue
		i += 1

	# Reset selected card
	selected_card = None

	# Print Menu
	PrintMenu()

	# Winning
	if room.IsEmpty() and draw_deck.IsEmpty():
		WinMenu()

	# Reset actions
	for action in actions.keys():
		actions[action] = 0
		if _TEST_MODE:
			actions[action] = 1

	# Enable actions
	# Move
	if room.OccupiedSlots() <= player.move_limit:
		actions["move"] = 1
	# Run
	if room.IsFull() and player.CanRun():
		actions["run"] = 1
	# Punch
	if room.FirstEnemy() != -1:
		actions["punch"] = 1
	# Attack
	if room.FirstEnemy(player.weapon) != -1 and player.HasWeapon():
		actions["attack"] = 1
	# Use
	if room.FirstInteraction() != -1:
		actions["use"] = 1
		actions["discard"] = 1
	# Give up
	actions["give up"] = 1

	# Death
	if player.IsDead():
		death_text = RandomDialogue("death")
		Death(death_text)

	# Print Actions
	print("Actions:")
	colored_items = []
	i = 0
	for action, status in actions.items():
		i += 1
		# Status color
		if status == 1:
			color = "yellow"
		else:
			color = "dark_gray"
		# Extra Info
		info = ""
		if action == "run":
			info = f"({player.runs} left)"
		colored_items.append((f"{i}) {action.title()} {info}".rstrip(), color))
	PrintColumns(colored_items, 2)


	# Player Input
	NewLine(1)
	command = input("Enter your action: " + colors["yellow"])
	print(colors["end"])
	action, arguments = GetAction(command)

	# Disabled Actions
	if action == "" or actions[action] == 0:
		continue

	# Attempt to get the card
	card_id = GetInt(arguments) - 1

	# Running Actions
	# Move
	if action == "move":
		player.Move()
		# Generate Room
		room.RemoveThief()
		# Generate Room
		room.Generate()
	# Run
	elif action == "run":
		room.MoveTo(draw_deck, len(room), True)
		player.Run()
		# Generate Room
		room.Generate()

	# Punch
	elif action == "punch":
		# Attempt to get the card
		if (arguments == ""):
			card_id = room.FirstEnemy()
		card = GetElement(room.cards, card_id)
		# Check the card
		if card != -1 and card.IsEnemy():
			player.Punch(card)
	# Attack
	elif action == "attack":
		# Attempt to get the card
		if (arguments == ""):
			card_id = room.FirstEnemy(player.weapon)
		card = GetElement(room.cards, card_id)
		# Check the card
		if card != -1 and card.IsEnemy():
			player.Attack(card)
	# Use
	elif action == "use":
		# Attempt to get the card
		if (arguments == ""):
			card_id = room.FirstInteraction()
		card = GetElement(room.cards, card_id)
		# Check the card
		if card != -1 and card.IsInteraction():
			player.Interact(card)
	# Discard
	elif action == "discard":
		# Attempt to get the card
		if (arguments == ""):
			card_id = room.FirstInteraction()
		card = GetElement(room.cards, card_id)
		# Check the card
		if card != -1 and card.IsInteraction():
			player.Discard(card)
	# Give Up
	elif action == "give up":
		death_text = RandomDialogue("give up")
		GameOver(death_text)



# Quit
NewLine(2)
quit = input(ColorStr("Press Enter to Quit!", "dark_gray"))