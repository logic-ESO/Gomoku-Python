from game_init import *
from config import *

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
    pg.draw.circle(game,stone_color,stone_pos,20)

#批量落子函数
def batch_place_stone(stone_list):
    for stone in stone_list:
        place_stone(index_position(stone[0]),current_player(stone[1])[1])

#当前玩家提示
def now_player():
    pg.draw.rect(game,BG_COLOR,PLAYER_AREA)
    game.blit(fonts[35].render(str('当前玩家为：'+current_player(state['player'])[0]),True,BLACK),(270,0))

#胜利提示线函数
def win_line(start_position,end_position):
    pg.draw.line(game,WIN_LINE_COLOR,start_position,end_position,3)

#胜负判断函数
def check_win():
    return_value = []
    for a in range(11):
        for b in range(15):
            count_raw = 0
            for c in range(5):
                count_raw += state['board_list'][a+c][b]
            if abs(count_raw) == 5:
                return_value.append([count_raw//5,(a,b),(a+4,b)])
    for a in range(15):
        for b in range(11):
            count_col = 0
            for c in range(5):
                count_col += state['board_list'][a][b+c]
            if abs(count_col) == 5:
                return_value.append([count_col//5,(a,b),(a,b+4)])
    for a in range(11):
        for b in range(11):
            count_raw_col = 0
            count_col_raw = 0
            for c in range(5):
                count_raw_col += state['board_list'][a+c][b+c]
                count_col_raw += state['board_list'][a-c+4][b+c]
            if abs(count_raw_col) == 5:
                return_value.append([count_raw_col//5,(a,b),(a+4,b+4)])
            if abs(count_col_raw) == 5:
                return_value.append([count_col_raw//5,(a+4,b),(a,b+4)])
    return return_value

#填充背景
def draw_bg(surface):
    surface.fill(BG_COLOR)

#判断按钮文字
def check_start_continue():
    if state['history']:
        start_text = '继续游戏'
    else:
        start_text = '开始游戏'
    return start_text

# 绘制主界面
def draw_home():
    draw_bg(home)

    home.blit(fonts[80].render('五子棋', True, (0, 0, 0)), (280, 100))
    home.blit(fonts[35].render('gomoku', True, (0, 0, 0)), (330, 200))
    home.blit(fonts[15].render('by   logic-ESO', True, (0, 0, 0)), (350, 260))
    #绘制按钮
    pg.draw.rect(home,BTN_COLOR,START_AREA)
    pg.draw.rect(home,BTN_COLOR,SETTING_AREA)
    pg.draw.rect(home,BTN_COLOR,CLOSE_AREA)

    home.blit(fonts[35].render('开始游戏', True, (0, 0, 0)), (330, 400))
    home.blit(fonts[35].render('设置', True, (0, 0, 0)),(363,500))
    home.blit(fonts[35].render('关闭', True, (0, 0, 0)),(363,600))

#绘制棋盘
def draw_game():
    draw_bg(game)
    # 绘制网格线
    for a in range(15):
        pg.draw.line(game, LINE_COLOR, (a * 50 + 65, 65), (a * 50 + 65, 765), 2)  # 竖线
        pg.draw.line(game, LINE_COLOR, (65, a * 50 + 65), (765, a * 50 + 65), 2)  # 横线
    # 标序号
    game.blit(fonts[22].render('0', True, (0, 0, 0)), (27, 39))
    for a in range(14):
        game.blit(fonts[22].render(str(a + 1), True, (0, 0, 0)), (a * 49.4 + 110, 39))
    for a in range(14):
        game.blit(fonts[22].render(str(a + 1), True, (0, 0, 0)), (25, a * 50 + 100))
    # 画天元星位
    star_position = [(3, 3), (3, 11), (11, 3), (11, 11), (7, 7)]
    for pos in star_position:
        pg.draw.circle(game, BLACK, index_position(pos), 7)
    #玩家提示
    now_player()
    #绘制按钮
    pg.draw.rect(game, BTN_COLOR, RESTART_AREA)
    pg.draw.rect(game, BTN_COLOR, BACK_AREA)

    game.blit(fonts[35].render('重新开始', True, (0, 0, 0)), (50, -4))
    game.blit(fonts[35].render('返回主界面', True, (0, 0, 0)), (605, -4))

#绘制设置界面
def draw_setting():
    pass