"""

左键下棋，右键悔棋

"""
import sys
import pygame as pg

'''-----统一声明变量/常量-----'''
SIZE = (800, 800)
BG_COLOR = (210,180,140)
LINE_COLOR = (80,50,30)
BLACK = (30,30,30)
WHITE = (245,245,245)
WIN_LINE_COLOR = (0,255,255)
TEXT_AREA = pg.Rect(440,0,70,40)

player = 1
stone_count = 0
history = []
board_list = []
for i in range(15):
    board_list.append([])
    for j in range(15):
        board_list[i].append(0)
#print(board_list)
'''-------设置与初始化-------'''
init_result = pg.init()
screen = pg.display.set_mode(SIZE)
pg.display.set_caption("五子棋")
clock = pg.time.Clock()
font = pg.font.Font(None, 22)

#print("初始化结果：",init_result)
'''---------定义函数---------'''
#坐标转换函数
def index_position(index):
    return tuple(number*50+65 for number in index)

def position_index(position):
    return tuple(round((number-65)/50) for number in position)

#玩家判断函数
def current_player(player_number):
    if player_number == 1:
        return '黑方',BLACK
    elif player_number == -1:
        return '白方',WHITE
    else:
        print('意外的玩家类型：',player_number)
        return -1

#落子函数
def place_stone(stone_pos,stone_color):
    pg.draw.circle(screen,stone_color,stone_pos,20)

#批量落子函数
def batch_place_stone(stone_list):
    for stone in stone_list:
        place_stone(index_position(stone[0]),current_player(stone[1])[1])

#当前玩家提示
def now_player():
    write_font = pg.font.Font('msyh.ttc', 30)
    screen.blit(write_font.render(str('当前玩家为：'+current_player(player)[0]),True,BLACK),(270,0))

#胜利提示线函数
def win_line(start_position,end_position):
    pg.draw.line(screen,WIN_LINE_COLOR,start_position,end_position,3)

#胜负判断函数
def check_win():
    return_value = []
    for a in range(11):
        for b in range(15):
            count_raw = 0
            for c in range(5):
                count_raw += board_list[a+c][b]
            if abs(count_raw) == 5:
                return_value.append([count_raw//5,(a,b),(a+4,b)])
    for a in range(15):
        for b in range(11):
            count_col = 0
            for c in range(5):
                count_col += board_list[a][b+c]
            if abs(count_col) == 5:
                return_value.append([count_col//5,(a,b),(a,b+4)])
    for a in range(11):
        for b in range(11):
            count_raw_col = 0
            count_col_raw = 0
            for c in range(5):
                count_raw_col += board_list[a+c][b+c]
                count_col_raw += board_list[a-c+4][b+c]
            if abs(count_raw_col) == 5:
                return_value.append([count_raw_col//5,(a,b),(a+4,b+4)])
            if abs(count_col_raw) == 5:
                return_value.append([count_col_raw//5,(a+4,b),(a,b+4)])
    return return_value

# 绘制棋盘
def draw_board():
    # 填充棋盘背景色
    screen.fill(BG_COLOR)
    # 画网格线
    for a in range(15):
        pg.draw.line(screen, LINE_COLOR, (a * 50 + 65, 65), (a * 50 + 65, 765), 2)  # 竖线
        pg.draw.line(screen, LINE_COLOR, (65, a * 50 + 65), (765, a * 50 + 65), 2)  # 横线
    # 标序号
    screen.blit(font.render('0', True, (0, 0, 0)), (25, 45))
    for a in range(14):
        screen.blit(font.render(str(a + 1), True, (0, 0, 0)), (a * 49.7 + 110, 45))
    for a in range(14):
        screen.blit(font.render(str(a + 1), True, (0, 0, 0)), (25, a * 50 + 104))
    # 画天元星位
    star_position = [(3, 3), (3, 11), (11, 3), (11, 11), (7, 7)]
    for pos in star_position:
        pg.draw.circle(screen, BLACK, index_position(pos), 7)

'''----------绘制----------'''
draw_board()
now_player()

pg.display.flip()
'''--------游戏主循环--------'''
running_1 = True
running_2 = True
while running_1:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running_1 = False
        elif event.type == pg.MOUSEBUTTONDOWN and running_2:
            if event.button == 1:
                click_position = pg.mouse.get_pos()
                stone_index = position_index(click_position)
                #print(click_position)
                #print(stone_index)
                if all(0 <= number <= 14 for number in stone_index) and board_list[stone_index[0]][stone_index[1]] == 0:
                    place_stone(index_position(stone_index),current_player(player)[1])
                    board_list[stone_index[0]][stone_index[1]] = player
                    history.append((stone_index,player))
                    check_result = check_win()
                    #print(check_result)
                    if check_result:
                        for i in range(len(check_result)):
                            winner,start_pos,end_pos = check_result[i]
                            win_line(index_position(start_pos),index_position(end_pos))
                        running_2 = False
                    player = -player
                    screen.fill(BG_COLOR, TEXT_AREA)
                    now_player()
                    pg.display.flip()
            elif event.button == 3 and not history:
                last_stone = history.pop()
                board_list[last_stone[0][0]][last_stone[0][1]] = 0
                player = -player
                draw_board()
                batch_place_stone(history)
                now_player()
                pg.display.flip()
#安全关闭
pg.quit()
sys.exit()