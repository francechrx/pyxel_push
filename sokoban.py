import pyxel as px
import os

px.init(112, 112, title="SoCatDream")

class App:
    size=16
    def __init__(self):
        dossier=os.path.dirname(__file__)
        with open(os.path.join(dossier, "level.txt"), "r") as f:
            self.level=[line for line in f]
        px.load("my_resource.pyxres")

        self.player_x=None
        self.player_y=None
        self.boxes=[]
        
        for y, line in enumerate(self.level):
            for x, char in enumerate(line):
                if char=="@":
                    self.player_x=x
                    self.player_y=y
                elif char=="$":
                    self.boxes.append((x, y))
        print(f"Player position x:{self.player_x} position y:{self.player_y}")
        print(f"Box position:{self.boxes}")


    def draw(self):
        px.cls(6)
        for y, line in enumerate(self.level):
            for x, char in enumerate(line):
                if char=="#":
                    px.blt(x*self.size, y*self.size, 0, 0, 0, 16, 16)
                elif char==".":
                    px.blt(x*self.size, y*self.size, 0, 48, 0, 16, 16, colkey=0)
        for x, y in self.boxes:
            px.blt(x*self.size, y*self.size, 0, 32, 0, 16, 16, colkey=0)
        px.blt(self.player_x*self.size, self.player_y*self.size, 0, 16, 0, 16, 16, colkey=0)


    def update(self):
        if px.btnp(px.KEY_RIGHT):
            if (self.player_x+1, self.player_y) in self.boxes:
                print("Box in the way")
                if 0 <= self.player_x + 2 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x + 2] != "#" and (self.player_x + 2, self.player_y) not in self.boxes:
                    print("Box can be moved")
                    self.boxes.remove((self.player_x + 1, self.player_y))
                    self.boxes.append((self.player_x + 2, self.player_y))
                    self.player_x += 1
            elif 0 <= self.player_x + 1 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x + 1] != "#":
                self.player_x += 1

        elif px.btnp(px.KEY_LEFT):
            if (self.player_x-1, self.player_y) in self.boxes:
                print("Box in the way")
                if 0 <= self.player_x - 2 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x - 2] != "#" and (self.player_x - 2, self.player_y) not in self.boxes:
                    print("Box can be moved")
                    self.boxes.remove((self.player_x - 1, self.player_y))
                    self.boxes.append((self.player_x - 2, self.player_y))
                    self.player_x -= 1
            elif 0 <= self.player_x - 1 < len(self.level[self.player_y]) and self.level[self.player_y][self.player_x - 1] != "#":
                self.player_x -= 1
        
        elif px.btnp(px.KEY_UP):
            if (self.player_x, self.player_y-1) in self.boxes:
                print("Box in the way")
                if 0 <= self.player_y - 2 < len(self.level) and self.level[self.player_y - 2][self.player_x] != "#" and (self.player_x, self.player_y - 2) not in self.boxes:
                    print("Box can be moved")
                    self.boxes.remove((self.player_x, self.player_y - 1))
                    self.boxes.append((self.player_x, self.player_y - 2))
                    self.player_y -= 1
            elif 0 <= self.player_y - 1 < len(self.level) and self.level[self.player_y-1][self.player_x] != "#":
                self.player_y -= 1
        
        elif px.btnp(px.KEY_DOWN):
            if (self.player_x, self.player_y+1) in self.boxes:
                print("Box in the way")
                if 0 <= self.player_y + 2 < len(self.level) and self.level[self.player_y + 2][self.player_x] != "#" and (self.player_x, self.player_y + 2) not in self.boxes:
                    print("Box can be moved")
                    self.boxes.remove((self.player_x, self.player_y + 1))
                    self.boxes.append((self.player_x, self.player_y + 2))
                    self.player_y += 1
            elif 0 <= self.player_y + 1 < len(self.level) and self.level[self.player_y+1][self.player_x] != "#":
                self.player_y += 1
        
        


app=App()
px.run(app.update,app.draw)