import pygame as pg

#常量
SIZE = (800, 800)#屏幕尺寸

BG_COLOR = (210,180,140)
LINE_COLOR = (80,50,30)
BLACK = (30,30,30)
WHITE = (245,245,245)
WIN_LINE_COLOR = (0,255,255)
BTN_COLOR = (200,160,120)

START_AREA = pg.Rect(325,400,150,50)#开始按钮
SETTING_AREA = pg.Rect(325,500,150,50)#设置按钮
CLOSE_AREA = pg.Rect(325,600,150,50)#关闭按钮

PLAYER_AREA = pg.Rect(270,0,270,45)#玩家提示区域
RESTART_AREA = pg.Rect(40,0,155,45)#重新开始按钮
BACK_AREA = pg.Rect(600,0,185,45)#返回主界面按钮

#变量
state = {
    'player': 1,
    'stone_count': 0,
    'board_list': [[0]*15 for _ in range(15)],
    'history': [],
    'game_running': False,
}

#print(state)