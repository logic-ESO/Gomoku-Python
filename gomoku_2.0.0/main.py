from game_init import *
from config import *
from function import*

#绘制所有界面
draw_home()
draw_board()
draw_setting()

#显示主界面
screen.blit(home,(0,0))
pg.display.flip()

running_1 = True
running_2 = True
in_home = True
in_game = False
in_setting = False
while running_1:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running_1 = False
        elif in_home:
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if CLOSE_AREA.collidepoint(event.pos):
                    running_1 = False
                elif SETTING_AREA.collidepoint(event.pos):
                    in_home = False
                    in_setting = True
                elif START_AREA.collidepoint(event.pos):
                    in_home = False
                    in_game = True
                    # 显示游戏界面
                    draw_board()
                    screen.blit(game, (0, 0))
                    pg.display.flip()
        elif in_setting:
            pass
        elif in_game:
            if event.type == pg.MOUSEBUTTONDOWN and running_2 == True:
                if event.button == 1:
                    click_position = pg.mouse.get_pos()
                    stone_index = position_index(click_position)
                    # print(click_position)
                    # print(stone_index)
                    if all(0 <= number <= 14 for number in stone_index) and state['board_list'][stone_index[0]][stone_index[1]] == 0:
                        place_stone(index_position(stone_index), current_player(state['player'])[1])
                        state['board_list'][stone_index[0]][stone_index[1]] = state['player']
                        state['history'].append((stone_index, state['player']))
                        check_result = check_win()
                        # print(check_result)
                        if check_result:
                            for i in range(len(check_result)):
                                winner, start_pos, end_pos = check_result[i]
                                win_line(index_position(start_pos), index_position(end_pos))
                            running_2 = False
                        state['player'] = -state['player']
                        now_player()
                        screen.blit(game, (0, 0))
                        pg.display.flip()

pg.quit()
sys.exit()