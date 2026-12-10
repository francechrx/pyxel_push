import pyxel as px
import os
import json

px.init(112, 144, title="So<code>ban")

#Création de la classe App qui contient les méthodes pour dessiner et mettre à jour le jeu
class App:
    size = 16
    #Initialisation de la classe App
    def __init__(self):
        #Chargement du niveau à partir d'un fichier texte
        px.load("my_resource.pyxres")
        px.playm(0, loop=True)
        self.menu = True
        self.levels = ["level1.txt", "level2.txt", "level3.txt"]
        self.current_level = 0
        self.best_scores = {}
        self.load_level()
        self.load_scores()
        self.game_over = False

        
    def load_level(self):
        dossier = os.path.dirname(__file__)
        with open(os.path.join(dossier,"levels/", self.levels[self.current_level]), "r") as f:
            self.level = [line for line in f]
        #Initialisation des positions du joueur, des boîtes et des cibles et du nombre de mouvements
        self.player_x = None
        self.player_y = None
        self.boxes = []
        self.targets = []
        self.moves = 0
        #Récupération des positions du joueur, des boîtes et des cibles à partir du niveau
        for y, line in enumerate(self.level):
            for x, char in enumerate(line):
                if char == "$":
                    self.boxes.append((x, y))
                elif char == ".":
                    self.targets.append((x, y))
                elif char == "@":
                    self.player_x = x
                    self.player_y = y

    def load_scores(self):
        try:
            with open("best_scores.json", "r") as f:
                self.best_scores = json.load(f)
            scores = {}
            for key, value in self.best_scores.items():
                scores[int(key)] = value
            self.best_scores = scores
        except FileNotFoundError:
            self.best_scores = {}

    def save_score(self):
        with open("best_scores.json", "w") as f:
            json.dump(self.best_scores, f)

    #Méthode pour dessiner le jeu
    def draw(self):

        if self.menu:
            px.cls(1)
            px.text(35, 32, "So<code>ban", 10)
            px.rect(16, 90, 80, 14, 5)
            px.rectb(16, 90, 80, 14, 12)
            px.text(34, 95, "Press Enter", 7)
            px.text(14, 18, "A robotic puzzle game", 6)
            px.line(20, 43, 92, 43, 12)
            px.blt(48, 60, 0, 16, 16, 16, 16, colkey=0, scale=2)
            px.rectb(8, 8, 96, 128, 5)
            px.text(36, 112, "ESC - Quit", 6)
            px.text(22, 125, "Theo.C & France.C", 12)
            return


        px.cls(1)
        px.text(64, 117, f"Moves: {self.moves}", 10)
        px.text(4, 117, f"Level: {self.current_level + 1}/3", 6)
        px.line(4, 124, 108, 124, 12)
        px.text(4, 127, "Move: Arrows", 12)
        px.text(4, 137, "Restart: R", 12)
        px.text(64, 137, "Exit: esc", 12)

        if self.check_win():
            px.text(64, 127, "You win!", 10)

        if self.game_over:
            px.cls(1)
            px.text(40, 60, "You win!", 10)
            px.text(20, 80, "Press R to restart", 7)
            for level, score in self.best_scores.items():
                px.text(4, 8, "Leaderboard:", 6)
                px.text(4, 20 + level * 10, f"Level {level + 1}: {score} moves", 6)
            return


        for y, line in enumerate(self.level):
            for x, char in enumerate(line):
                if char == "#":
                    px.blt(x * self.size, y * self.size, 0, 0, 0, 16, 16, colkey=0)

        for x, y in self.targets:  
            px.blt(x * self.size, y * self.size, 0, 48, 0, 16, 16, colkey=0)

        for x, y in self.boxes:
            if (x, y) in self.targets:
                px.blt(x * self.size, y * self.size, 0, 32, 16, 16, 16, colkey=0)
            else:
                px.blt(x * self.size, y * self.size, 0, 32, 0, 16, 16, colkey=0)

        px.blt(self.player_x * self.size, self.player_y * self.size, 0, 16, 16, 16, 16, colkey=0)


    #Méthode pour gerer les entrées du joueur et mettre à jour l'état du jeu
    def update(self):

        if self.menu:
            if px.btnp(px.KEY_RETURN):
                self.menu = False
                self.load_level()
            return

        #Gestion des entrées du joueur pour déplacer le personnage et pousser les boîtes
        if px.btnp(px.KEY_RIGHT):

            if (self.player_x + 1, self.player_y) in self.boxes:
                print("Box in the way!")
                if 0 <= self.player_x + 2 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x + 2] != "#" and (self.player_x + 2, self.player_y) not in self.boxes:
                    print("Moving box!")
                    self.boxes.remove((self.player_x + 1, self.player_y))
                    self.boxes.append((self.player_x + 2, self.player_y))
                    self.player_x += 1
                    self.moves += 1
            elif 0 <= self.player_x + 1 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x + 1] != "#":
                 self.player_x += 1
                 self.moves += 1
                

        elif px.btnp(px.KEY_LEFT):
            if (self.player_x - 1, self.player_y) in self.boxes:
                print("Box in the way!")
                if 0 <= self.player_x - 2 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x - 2] != "#" and (self.player_x - 2, self.player_y) not in self.boxes:
                    print("Moving box!")
                    self.boxes.remove((self.player_x - 1, self.player_y))
                    self.boxes.append((self.player_x - 2, self.player_y))
                    self.player_x -= 1
                    self.moves += 1
            elif 0 <= self.player_x - 1 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x - 1] != "#":
                self.player_x -= 1
                self.moves += 1

        elif px.btnp(px.KEY_UP):
            if (self.player_x, self.player_y - 1) in self.boxes:
                print("Box in the way!")
                if 0 <= self.player_y - 2 < len(self.level) and self.level[self.player_y - 2][self.player_x] != "#" and (self.player_x, self.player_y - 2) not in self.boxes:
                    print("Moving box!")
                    self.boxes.remove((self.player_x, self.player_y - 1))
                    self.boxes.append((self.player_x, self.player_y - 2))
                    self.player_y -= 1
                    self.moves += 1
            elif 0 <= self.player_y - 1 < len(self.level) and self.level[self.player_y - 1][self.player_x] != "#":
                self.player_y -= 1
                self.moves += 1

        elif px.btnp(px.KEY_DOWN):
            if (self.player_x, self.player_y + 1) in self.boxes:
                print("Box in the way!")
                if 0 <= self.player_y + 2 < len(self.level) and self.level[self.player_y + 2][self.player_x] != "#" and (self.player_x, self.player_y + 2) not in self.boxes:
                    print("Moving box!")
                    self.boxes.remove((self.player_x, self.player_y + 1))
                    self.boxes.append((self.player_x, self.player_y + 2))
                    self.moves += 1
                    self.player_y += 1
            elif 0 <= self.player_y + 1 < len(self.level) and self.level[self.player_y + 1][self.player_x] != "#":
                self.player_y += 1
                self.moves += 1

        #Vérification si le joueur a gagné après chaque mise à jour
        if self.check_win():
            print("You win!")
            if self.current_level not in self.best_scores or self.moves < self.best_scores[self.current_level]:
                self.best_scores[self.current_level] = self.moves
                self.save_score()
                print(f"New best score for level {self.current_level + 1}: {self.moves} moves")
            if self.current_level < len(self.levels) - 1:
                self.current_level += 1
                self.load_level()
            else:
                self.game_over = True

        if self.game_over and px.btnp(px.KEY_R):
            self.current_level = 0
            self.menu = True
            self.load_level()
            self.game_over = False
            self.moves = 0
            

        if px.btnp(px.KEY_R):
            self.load_level()

    #Méthode pour vérifier si le joueur a gagné
    def check_win(self):
        for target in self.targets:
            if target not in self.boxes:
                return False
        return True

#Initialisation de l'application et lancement de la boucle principale
app = App()
px.run(app.update, app.draw)