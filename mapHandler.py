import pygame
import sys
import asyncio

width = 1280
length = 600

score = 0

objects = []
mapCols = pygame.sprite.Group()
trueWall = pygame.sprite.Group()
class mapObject(pygame.sprite.Sprite):
    def __init__(self, objName, image, objVerts):
        super().__init__()
        self.objName = objName
        self.objVerts = objVerts
        if self.objName == "wall": trueWall.add(self)

        self.dragable = objName == "drag"
        if self.dragable: self.objName = "wall"
        
        if self.objName == "wall": mapCols.add(self)
        self.image = pygame.transform.scale(image, (self.objVerts.get("sizeX"), self.objVerts.get("sizeY")))
        self.rect = self.image.get_rect()
        self.rect.x = self.objVerts.get("spawnVec").x
        self.rect.y = self.objVerts.get("spawnVec").y
        objects.append(self)

locs = [
        pygame.Rect(20, 480, 60, 60),
        pygame.Rect(100, 350, 60, 60),

        pygame.Rect(400, 450, 60, 60),

        pygame.Rect(550, 290, 60, 60),
        pygame.Rect(650, 170, 60, 60),

        pygame.Rect(780, 70, 60, 60),
        pygame.Rect(860, 270, 60, 60),
        pygame.Rect(900, 400, 60, 60),

        pygame.Rect(1050, 75, 60, 60),
        pygame.Rect(1180, 470, 60, 60)
    ]

def checkCols():
    for value in objects:
        touch = []
        if value.dragable: touch = pygame.sprite.spritecollide(value, trueWall, False)
        elif value.objName == "player" or value.objName == "enemy": touch = pygame.sprite.spritecollide(value, mapCols, False)
        for block in touch:
            if (block.objName == "wall"):
                if (value.rect.top > block.rect.centery) and (block.rect.right - 1 >= value.rect.centerx >= block.rect.left + 1): value.rect.top = block.rect.bottom
                elif (value.rect.bottom < block.rect.centery) and (block.rect.right - 1 >= value.rect.centerx >= block.rect.left + 1):  value.rect.bottom = block.rect.top
                elif (value.rect.right < block.rect.centerx) and (block.rect.bottom - 1 >= value.rect.centery >= block.rect.top + 1):  value.rect.right = block.rect.left
                elif (value.rect.left > block.rect.centerx) and (block.rect.bottom - 1 >= value.rect.centery >= block.rect.top + 1):  value.rect.left = block.rect.right

def specialBounds():
    for val in objects:
        if (val.dragable):
            if val.rect.x > val.objVerts.get("maxX"): val.rect.x = val.objVerts.get("maxX")
            if val.rect.x < val.objVerts.get("minX"): val.rect.x = val.objVerts.get("minX") 
            if val.rect.y > val.objVerts.get("maxY"): val.rect.y = val.objVerts.get("maxY")
            if val.rect.y < val.objVerts.get("minY"): val.rect.y = val.objVerts.get("minY")

def genMap():
    mapObject("drag", pygame.image.load("movingWall.png").convert_alpha(), {"spawnVec": pygame.Vector2(640, 100), "sizeX":50, "sizeY": 100, "minX": 640, "maxX": 640, "minY": 100, "maxY":360})

    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(0, 0), "sizeX":width/2 - 100, "sizeY": 50})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2 + 100, 0), "sizeX":width/2 - 100, "sizeY": 50})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(0, length - 50), "sizeX":width/2 - 100, "sizeY": 50})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2 + 100, length - 50), "sizeX":width/2 - 100, "sizeY": 50})

    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(350, 200), "sizeX":150, "sizeY": 60})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(820, 340), "sizeX":90, "sizeY": 50})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2 - 70, 100), "sizeX":180, "sizeY": 70})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2 - 35, 170), "sizeX":40, "sizeY": 100})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(850, 390), "sizeX":30, "sizeY": 100})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(1000, 300), "sizeX":200, "sizeY": 40})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(200, 420), "sizeX":250, "sizeY": 30})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(290, 330), "sizeX":30, "sizeY": 90})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(1100, length - 150), "sizeX":30, "sizeY": 100})
    
    mapObject("drag", pygame.image.load("movingWall.png").convert_alpha(), {"spawnVec": pygame.Vector2(950, 50), "sizeX":30, "sizeY": 100, "minX": 900, "maxX": 1200, "minY": 50, "maxY":50})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(1070, 150), "sizeX":150, "sizeY": 60})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2 - 100, length - 150), "sizeX":200, "sizeY": 50})
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2 + 50, length - 240), "sizeX":50, "sizeY": 90})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(820, 200), "sizeX":100, "sizeY": 60})
    
    mapObject("wall", pygame.image.load("wall.png").convert_alpha(), {"spawnVec": pygame.Vector2(50, 100), "sizeX":200, "sizeY": 50})

    mapObject("drag", pygame.image.load("movingWall.png").convert_alpha(), {"spawnVec": pygame.Vector2(1000, 300), "sizeX":30, "sizeY": 110, "minX": 1000, "maxX": 1200, "minY": 340, "maxY":340})
    
    mapObject("drag", pygame.image.load("movingWall.png").convert_alpha(), {"spawnVec": pygame.Vector2(80, length/2 + 100), "sizeX":30, "sizeY": 100, "minX": 70, "maxX": 400, "minY": length/2 + 150, "maxY":length - 150})

def loadScreen(screen, currentScreen):
    if (currentScreen == "waiting"):
        font = pygame.font.SysFont("timesnewroman", 32)
        screen.fill((20, 24, 40))
        gameName = font.render(f"PAC-RIEN", True, (255, 255, 255))
        bestScore = font.render(f"BEST SCORE: {score}", True, (255, 255, 255))
        playAgain = font.render(f"PRESS 1 TO PLAY" , True, (255, 255, 255))
        screen.blit(gameName, (10, 60))
        screen.blit(bestScore, (10, 100))
        screen.blit(playAgain, (10, 140))
    if (currentScreen == "playing"): 
        checkCols()
        specialBounds()
        screen.fill((20, 24, 40))
        for val in objects: 
            if val.rect.x > width: val.rect.x = 0
            if val.rect.x < 0: val.rect.x = width 
            if val.rect.y > length: val.rect.y = 0
            if val.rect.y < 0: val.rect.y = length
            screen.blit(val.image, val.rect)
        font = pygame.font.SysFont("Arial", 32)
        surfScore = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(surfScore, (10, 60))
