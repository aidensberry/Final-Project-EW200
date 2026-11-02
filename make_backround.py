import pygame
TS = 64
# each tile is 1 Ts by 1.5TS
# size of screen is 15 tiles by 10 tiles
tile = pygame.image.load("blockPack_tilesheet.png")
dirt = (1* TS, 100, TS , 1.5 * TS -10)
stone_block= (1*TS, 400, TS, 1.5*TS)
grass_fragment = (4*TS, 0*TS, 20, 20)
stairs = (0* TS, 400 , TS, 1.5* TS)
def make_backround(screen):
    for i in range(15):
        screen.blit(tile, (TS * i , 8.5* TS), stone_block)
    for i in range(7):
        screen.blit(tile, ((8*TS) + (i*TS), (8.125 * TS)), stone_block)
    for i in range(7):
        screen.blit(tile, ((8*TS) + (i*TS), (7.75 *TS)), stone_block)
    for i in range(7):
        screen.blit(tile, ((8*TS) +(i*TS), (7.4 * TS)), stone_block)
    for i in range(6):
        screen.blit(tile, ((9*TS) + (i*TS), (7 *TS)), stone_block)
    """
    for i in range(5):
        screen.blit(tile, ((14 *TS), ((7 * TS)) - (i*TS)), stone_block)
    for i in range(5):
        screen.blit(tile, ((13 *TS), ((7 * TS)) - (i*TS)), stone_block)
    """
    screen.blit(tile, ((12*TS), (2*TS)), stone_block)
    screen.blit(tile, ((13*TS), (2*TS)), stone_block)
    screen.blit(tile, (TS * 5 , 8.125* TS),stairs)
    screen.blit(tile, (TS*6, 8.125 *TS), stone_block)
    screen.blit(tile, (TS * 6, 7.75*TS), stairs)
    screen.blit(tile, (TS*7, 8.125 *TS), stone_block)
    screen.blit(tile, (TS * 7, 7.75*TS), stone_block)
    screen.blit(tile, (TS *7 , 7.4 * TS), stairs)
    screen.blit(tile, (TS *8, 7 * TS), stairs)
    