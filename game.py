import pygame
import sys
import asyncio
import random
import mapHandler
import pathfinder

async def main():
    pygame.init()

    clock = pygame.time.Clock()
    
    width = 1280
    length = 600
    screen = pygame.display.set_mode((width, length))
    pygame.display.set_caption("Pac-Rien")

    dragging = False
    moving = pygame.Vector2(0,0)
    shift = pygame.Vector2(0,0)
    debug = False

    mapHandler.genMap()
    plr = mapHandler.mapObject("player", pygame.image.load("fauna.png").convert_alpha(), {"spawnVec": pygame.Vector2(width/2, length/2), "sizeX": 50, "sizeY": 50})
    
    coin_image = pygame.image.load("flower.png").convert_alpha()
    coin_image = pygame.transform.scale(coin_image, (60, 60))

    

    coins = []

    rien = pathfinder.drone()
    pathfinder.drone.setupBlacklist()
    pathfinder.drone.updateBlacklistZone()
    slideVec = pygame.Vector2(0, 0)
    tickHi = -1
    running = True
    doing = "waiting"
    while running:
        tickHi += 1
        if (doing == "waiting"):
            for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            running = False
                        if event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_1:
                                doing = "playing"
            mapHandler.loadScreen(screen, doing)
            pygame.display.flip()
        if (doing == "playing"):
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                        dragging = True
                        for val in mapHandler.objects:
                            if (val.rect.collidepoint(pygame.mouse.get_pos()) and val.dragable):
                                moving = val.rect
                                break
                        vec2 = pygame.Vector2(pygame.mouse.get_pos())
                        shift = pygame.Vector2(val.rect.x - vec2.x, val.rect.y - vec2.y)
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3: 
                    pos = pygame.mouse.get_pos()
                    rien.buildNewPath(pygame.Vector2(pos[0], pos[1]))
                if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                        dragging = False
                        shift, moving = pygame.Vector2(0,0), pygame.Vector2(0,0)
                        pathfinder.drone.updateBlacklistZone()
                if event.type == pygame.MOUSEMOTION:
                    if (dragging == True):
                        vec2 = pygame.Vector2(pygame.mouse.get_pos())
                        moving.x = vec2.x + shift.x
                        moving.y = vec2.y + shift.y

            if (rien.ticks == 0 and rien.status == "Idle"):
                rien.toNode()
            
            keys = pygame.key.get_pressed()
            if ((keys[pygame.K_UP] or keys[pygame.K_w]) and slideVec.y >= -2): slideVec = slideVec + pygame.Vector2(0, -1)
            if ((keys[pygame.K_LEFT] or keys[pygame.K_a]) and slideVec.x >= -2): slideVec = slideVec + pygame.Vector2(-1, 0)
            if ((keys[pygame.K_RIGHT] or keys[pygame.K_d]) and slideVec.x <= 2): slideVec = slideVec + pygame.Vector2(1, 0)
            if ((keys[pygame.K_DOWN] or keys[pygame.K_s]) and slideVec.y <= 2): slideVec = slideVec + pygame.Vector2(0, 1)
            if (keys[pygame.K_u]): debug = not debug

            limiter = 0.25
            if slideVec.x > 0: slideVec = slideVec + pygame.Vector2(-limiter, 0)
            if slideVec.x < 0: slideVec = slideVec + pygame.Vector2(limiter, 0)
            if slideVec.y > 0: slideVec = slideVec + pygame.Vector2(0, -limiter)
            if slideVec.y < 0: slideVec = slideVec + pygame.Vector2(0, limiter)

            plr.rect.x += slideVec.x
            plr.rect.y += slideVec.y

            for coin in coins:
                if plr.rect.colliderect(coin):
                    coins.remove(coin)
                    mapHandler.score += 1

            rien.tickFind()
            rien.tickMove()

            if (pygame.math.Vector2(plr.rect.center).distance_to(pygame.math.Vector2(rien.rect.center)) < 6000 and tickHi % 120 == 0):
                 rien.murderTime(pygame.Vector2(plr.rect.centerx, plr.rect.centery))
                 
            
            if pygame.sprite.collide_rect(plr, rien):
                doing = "waiting"
                plr.rect.center = (width/2, length/2)
                rien.rect.center = (10, 80)
            
            mapHandler.loadScreen(screen, doing)
            screen.blit(rien.image, rien.rect)
            if (debug): rien.displayPaths(screen)
            for c in coins:
                screen.blit(
                    coin_image,
                    (c.x, c.y)
                )

            while len(coins) < 7:
                newcoin = mapHandler.locs[random.randint(0, len(mapHandler.locs) - 1)]
                there = False
                for c in coins:
                    if c == newcoin:
                        there = True
                
                if not there:
                    coins.append(newcoin)

            pygame.display.flip()
    clock.tick(60)
    await asyncio.sleep(0)
asyncio.run(main())
