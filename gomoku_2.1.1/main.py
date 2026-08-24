from game_init import *
from config import *
from function import*

#备份初始状态
state_backup = copy.deepcopy(state)
print(state_backup)

#绘制所有界面
draw_home()
draw_game()
draw_setting()

#显示主界面
screen.blit(home,(0,0))
pg.display.flip()

'''----------游戏主循环----------'''
running = True
in_home = True
in_game = False
in_setting = False
check_result = []
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif in_home:
            if event.type == pg.MOUSEBUTTONDOWN and event.button == 1:
                if CLOSE_AREA.collidepoint(event.pos):
                    running = False
                elif SETTING_AREA.collidepoint(event.pos):# 切换至设置界面
                    """in_home = False
                    in_setting = True
                    draw_setting()
                    screen.blit(setting,(0,0))
                    pg.display.flip()"""
                elif START_AREA.collidepoint(event.pos):# 切换至游戏界面
                    in_home = False
                    in_game = True
                    state['game_running'] = True
                    draw_game()
                    batch_place_stone(state['history'])
                    now_player()
                    if check_result:
                        for i in range(len(check_result)):
                            winner, start_pos, end_pos = check_result[i]
                            win_line(index_position(start_pos), index_position(end_pos))
                        state['game_running'] = False
                    screen.blit(game, (0, 0))
                    pg.display.flip()
        elif in_setting:
            pass
        elif in_game:
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    click_position = event.pos
                    if RESTART_AREA.collidepoint(click_position):
                        state.clear()
                        state.update(copy.deepcopy(state_backup))
                        state['game_running'] = True
                        check_result = []
                        #print(state)
                        draw_game()
                        screen.blit(game, (0, 0))
                        pg.display.flip()
                    elif BACK_AREA.collidepoint(click_position):
                        in_home = True
                        in_game = False
                        pg.draw.rect(home, BTN_COLOR, START_AREA)
                        home.blit(fonts[35].render(check_start_continue(), True, (0, 0, 0)), (330, 400))
                        screen.blit(home, (0, 0))
                        pg.display.flip()
                    else:
                        stone_index = position_index(click_position)
                        # print(click_position)
                        # print(stone_index)
                        if all(0 <= number <= 14 for number in stone_index) and state['board_list'][stone_index[0]][stone_index[1]] == 0 and state['game_running']:
                            place_stone(index_position(stone_index), current_player(state['player'])[1])
                            state['board_list'][stone_index[0]][stone_index[1]] = state['player']
                            state['history'].append((stone_index, state['player']))
                            check_result = check_win()
                            # print(check_result)
                            if check_result:
                                for i in range(len(check_result)):
                                    winner, start_pos, end_pos = check_result[i]
                                    win_line(index_position(start_pos), index_position(end_pos))
                                state['game_running'] = False
                            state['player'] = -state['player']
                            now_player()
                            screen.blit(game, (0, 0))
                            pg.display.flip()
                elif event.button == 3 and state['history']:
                    last_stone = state['history'].pop()
                    state['board_list'][last_stone[0][0]][last_stone[0][1]] = 0
                    state['player'] = -state['player']
                    state['game_running'] = True
                    draw_game()
                    batch_place_stone(state['history'])
                    now_player()
                    screen.blit(game, (0, 0))
                    pg.display.flip()

pg.quit()
sys.exit()