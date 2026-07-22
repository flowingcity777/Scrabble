letters = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
points = [1, 3, 3, 2, 1, 4, 2, 4, 1, 8, 5, 1, 3, 4, 1, 3, 10, 1, 1, 1, 1, 4, 4, 8, 4, 10]

# Build Point Dictionary
letter_to_points = dict(zip(letters, points))
letter_to_points[" "] = 0

lowercase_letters = {key.lower(): value for key, value in letter_to_points.items()}
letter_to_points.update(lowercase_letters)

# Score a Word
def score_word(word):
  point_total = 0
  for letter in word:
    if letter in letter_to_points:
      point_total += letter_to_points[letter]
    else:
      point_total += 0
  return point_total

brownie_points = score_word("BROWNIE")
print(brownie_points)

# Score a Game
player_to_words = {"player 1": ["BLUE", "TENNIS", "EXIT"], "wordNerd": ["EARTH", "EYES", "MACHINE"], "Lexi Con": ["ERASER", "BELLY", "HUSKY"], "Prof Reader": ["ZAP", "COMA", "PERIOD"]}
#print(player_to_words)

player_to_points = {}
for player, words in player_to_words.items():
  player_points = 0
  for word in words:
    player_points += score_word(word)
    player_to_points[player] = player_points
print(player_to_points)

# Ideas for Further Practice
def play_word(player, word):
  player_to_words[player].append(word)

def update_point_totals():
  for player, words in player_to_words.items():
    player_points = 0
    for word in words:
      player_points += score_word(word)
    player_to_points[player] = player_points
print(player_points)

def display_leaderboard():
  print("\n--- CURRENT STANDINGS ---")
  sorted_players = sorted(player_to_points.items(), key=lambda item: item[1], reverse=True)

  for player, points in sorted_players:
    print(f"{player}: {points} pts")
  print("-----------------------\n")

play_word("Lexi Con", "refrigerator")
update_point_totals()
display_leaderboard()
