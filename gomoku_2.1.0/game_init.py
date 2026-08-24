import sys
import copy
import pygame as pg
from config import SIZE

'''-------设置与初始化-------'''
init_result = pg.init()
screen = pg.display.set_mode(SIZE)
pg.display.set_caption("五子棋")
home = pg.Surface(SIZE)
game = pg.Surface(SIZE)
setting = pg.Surface(SIZE)

clock = pg.time.Clock()

fonts = {
    15: pg.font.Font('msyh.ttc', 15),
    22: pg.font.Font('msyh.ttc', 22),
    35: pg.font.Font('msyh.ttc', 35),
    80: pg.font.Font('msyh.ttc', 80)
}