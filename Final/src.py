from cmu_graphics import *
import pandas as pd
import random
import math
import os

def onAppStart(app):
    app.game='StartPage'
    app.back='background.jpg'

    # Set-up parameters
    app.click=True
    app.extension=50
    app.display=20
    app.duration=30
    app.selected_list=data_selection(app)
    app.first_to_show=0
    app.last_to_show=app.display
    app.status=False  # if is holding or not
    app.cost=None     # the buy-in price
    app.revenue=0     # total revenue gained
    app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
    app.instruction_status=False
    app.HPI_1=False
    app.HPI_2=False
    app.HPI_3=False
    app.playing_back="playing_back.jpg"

    app.highest, app.lowest, app.pix=find_pix_single(app) # number of pixels to be displayed per unit money
    app.fund=200000.00

    # math_para
    app.yesterday_list=app.current_list[-2]
    app.yesterday_end_price=app.yesterday_list[4]
    
    # math_para_2 + fundemental design
    app.today_list=app.current_list[-1]
    app.start_price=app.today_list[1]
    app.end_price=app.today_list[4]
    app.high_price=app.today_list[2]
    app.low_price=app.today_list[3]
    app.trade_volume=app.today_list[5]
    app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
    app.truncated_rate=math.trunc(app.change_rate*100)/100
    app.block_color='green'
    app.refreshing_color='black'
    app.exit_one_icon=False
    
    # double-player mode parameters
    app.first_revenue=0    # revenue of first player
    app.second_revenue=0   # revenue off second player
    app.turn=0  # whose turn 
    app.first_status=False
    app.second_status=False

    #urls
    app.setting_url='Setting_icon.png'
    app.exit_url='Exit.png'
    app.pointing_url='Pointing.png'
    app.rightarrow='rightarrow.png'
    app.setting_ins='Setting_Ins.png'
    app.refresh_icon='Refresh_icon.png'
    app.AI_e_icon='AI easy.png'
    app.AI_m_icon='AI medium.png'
    app.AI_h_icon='AI hard.png'
    app.homepage_ins='Mainpage_Ins.png'
    app.setting_back='Setting_back.png'
    app.single_ins='Single_Ins.png'
    app.AI_1='AI_Ins_1.png'
    app.AI_2='AI_Ins_2.png'
    app.double_1='Double_Ins_1.png'
    app.double_2='Double_Ins_1.png'
    app.candle='candle.png'

    #settings
    app.mainpage_icon_settings=False
    app.mainpage_icon_info=False
    app.fund_x=850
    app.prep_selection=0
    app.instruction_prep_selection=0
    app.extension_x=831
    app.display_x=738
    app.fund_availability=False

    app.instruction_icon_exit=False
    app.settings_icon_exit=False
    app.HomePI_icon_exit=False
    app.SingleI_icon_exit=False
    app.AII_icon_exit=False
    app.DoubleI_icon_exit=False
    app.SettingsI_icon_exit=False
    app.surpass=False

    app.SI_1=False
    app.SI_2=False
    app.SI_3=False
    app.SI_4=False

    app.doubleKNH_2=False
    app.doubleKNH_1=False
    app.doubleB_1=False
    app.doubleB_2=False
    app.AIS_1=False
    app.AIB_1=False
    app.AIKNH_1=False
    app.AIKH_1=False

    # H-AI mode parameters
    app.human_revenue=0    # revenue of first player
    app.computer_revenue=0   # revenue off second player
    app.turn=0  # whose turn 
    app.human_status=False
    app.computer_status=False
    app.exit_label_AI_selection=False

    app.keepnotholdingcolor='black'
    app.buycolor='black'
    app.keepholdingcolor="black"
    app.sellcolor='black'

    app.selection_easy=False
    app.selection_medium=False
    app.selection_hard=False

    app.AI_type=None
    app.c_op=None

def find_pix_single(app):
    highest=0
    lowest=9999
    for sublist in app.current_list:
        high=sublist[2]
        low=sublist[3]
        if highest<high:
            highest=high
        if lowest>low:
            lowest=low
        print(highest,lowest)
    
    return (highest, lowest, 500/(highest-lowest))
    
def updateRank(app):
    if os.path.exists('highscore.txt'):
        with open('highscore.txt', 'r') as f:
            highscores= f.readlines()

    top_grades=[float(line.strip()) for line in highscores]

    for grade in top_grades:
        if grade<app.revenue:
            app.surpass=True

    top_grades.append(app.revenue)
    top_grades=sorted(top_grades, reverse=True)[:20]

    with open('highscore.txt', 'w') as f:
        for grade in top_grades:
            f.write(f'{grade}\n')

def find_pix_double(app):
    highest=0
    lowest=9999
    for sublist in app.current_list:
        high=sublist[2]
        low=sublist[3]
        if highest<high:
            highest=high
        if lowest>low:
            lowest=low
        print(highest,lowest)


    return (highest, lowest,300/(highest-lowest))

    
def data_selection(app):
    file_random = random.randint(1,10)

    df=pd.read_excel(f'{file_random}.xlsx') 
    data_list = df.values.tolist()

    data_list_length=len(data_list)
    date_random = random.randint(0, data_list_length-app.extension)

    selected_list=[]

    for i in range(date_random, date_random+app.extension):
        selected_list.append(data_list[i])

    return selected_list

def onMousePress(app,mouseX, mouseY):
    if app.game=='StartPage':
        if 410<=mouseX<=620 and 350<=mouseY<=400:
            app.selected_list=data_selection(app)
            app.first_to_show=0
            app.last_to_show=app.display
            app.status=False  # if is holding or not
            app.cost=None     # the buy-in price
            app.revenue=0     # total revenue gained
            app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
            app.highest, app.lowest, app.pix=find_pix_single(app) # number of pixels to be displayed per unit money
            app.yesterday_list=app.current_list[-2]
            app.yesterday_end_price=app.yesterday_list[4]
    
            # math_para_2 + fundemental design
            app.today_list=app.current_list[-1]
            app.start_price=app.today_list[1]
            app.end_price=app.today_list[4]
            app.high_price=app.today_list[2]
            app.low_price=app.today_list[3]
            app.trade_volume=app.today_list[5]
            app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
            app.truncated_rate=math.trunc(app.change_rate*100)/100
            app.block_color='green'

            app.game="GameMode"

        elif 410<=mouseX<=730 and 450<=mouseY<=500:
            app.selected_list=data_selection(app)
            app.first_to_show=0
            app.last_to_show=app.display
            app.human_revenue=0    # revenue of human player
            app.computer_revenue=0   # revenue of computer
            app.turn=0  # whose turn 
            app.human_status=False
            app.computer_status=False
            app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
            app.highest, app.lowest, app.pix=find_pix_double(app)

            app.today_list=app.current_list[-1]
            app.start_price=app.today_list[1]
            app.yesterday_list=app.current_list[-2]
            app.yesterday_end_price=app.yesterday_list[4]
            app.end_price=app.today_list[4]
            app.high_price=app.today_list[2]
            app.low_price=app.today_list[3]
            app.trade_volume=app.today_list[5]
            app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
            app.truncated_rate=math.trunc(app.change_rate*100)/100
            app.block_color='green'
            app.click=True
            app.game="AI_selection"

        elif 410<=mouseX<=620 and 550<=mouseY<=600:
            app.selected_list=data_selection(app)
            app.first_to_show=0
            app.last_to_show=app.display
            app.first_revenue=0    # revenue of first player
            app.second_revenue=0   # revenue off second player
            app.turn=0  # whose turn 
            app.first_status=False
            app.second_status=False
            app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
            app.highest, app.lowest, app.pix=find_pix_single(app)

            app.today_list=app.current_list[-1]
            app.start_price=app.today_list[1]
            app.yesterday_list=app.current_list[-2]
            app.yesterday_end_price=app.yesterday_list[4]
            app.end_price=app.today_list[4]
            app.high_price=app.today_list[2]
            app.low_price=app.today_list[3]
            app.trade_volume=app.today_list[5]
            app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
            app.truncated_rate=math.trunc(app.change_rate*100)/100
            app.block_color='green'
            app.click=True
            app.game="Double_player"

        elif 1385<=mouseX<=1415 and 60<=mouseY<=90:
            app.instruction_status=True
            app.game="Instructions"
        
        elif 1330<=mouseX<=1370 and 55<=mouseY<=95:
            app.game='Settings'

    elif app.game=="GameMode":
        app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
        app.highest, app.lowest, app.pix=find_pix_single(app)

        app.today_list=app.current_list[-1]
        app.start_price=app.today_list[1]
        app.yesterday_list=app.current_list[-2]
        app.yesterday_end_price=app.yesterday_list[4]
        app.end_price=app.today_list[4]
        app.high_price=app.today_list[2]
        app.low_price=app.today_list[3]
        app.trade_volume=app.today_list[5]
        app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
        app.truncated_rate=math.trunc(app.change_rate*100)/100
        app.block_color='green'

        if 70<=mouseX<=130 and 20<=mouseY<=80:
            app.game='StartPage'

        if app.status==True:
            if 950<=mouseX<=1150 and 450<=mouseY<=500:   # in hold operation
                app.first_to_show+=1
                app.last_to_show+=1
                app.revenue+=app.truncated_rate
                onMousePress(app,50,800)

            elif 1275<=mouseX<=1425 and 450<=mouseY<=500:   # sell operation
                app.first_to_show+=1
                app.last_to_show+=1
                app.revenue+=app.truncated_rate
                app.status=False
                onMousePress(app,50,800)

        elif app.status==False:
            if 935<=mouseX<=1165 and 450<=mouseY<=500:     # not in hold operation
                app.first_to_show+=1
                app.last_to_show+=1
                onMousePress(app,50,800)

            elif 1275<=mouseX<=1425 and 450<=mouseY<=500:   # buy in operation
                app.first_to_show+=1
                app.last_to_show+=1
                app.status=True
                onMousePress(app,50,800)

        if app.last_to_show>=app.extension:
            updateRank(app)
            app.game="Settlement"
        
    elif app.game=='Settlement':
        if 650<=mouseX<=950 and 500<=mouseY<=600:
            app.game='StartPage'
            app.surpass=False

    elif app.game=="Double_player":
        app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
        app.highest,app.lowest, app.pix=find_pix_double(app)

        app.today_list=app.current_list[-1]
        app.start_price=app.today_list[1]
        app.yesterday_list=app.current_list[-2]
        app.yesterday_end_price=app.yesterday_list[4]
        app.end_price=app.today_list[4]
        app.high_price=app.today_list[2]
        app.low_price=app.today_list[3]
        app.trade_volume=app.today_list[5]
        app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
        app.truncated_rate=math.trunc(app.change_rate*100)/100
        app.block_color='green'

        if 120<=mouseX<280 and 725<=mouseY<=775:
            app.game='StartPage'

        if app.turn==0:
            if app.first_status==True:
                if 90<=mouseX<=290 and 275<=mouseY<=325:   # in hold operation
                    app.turn=1
                    app.first_revenue+=app.truncated_rate

                elif 115<=mouseX<=265 and 350<=mouseY<=400:   # sell operation
                    app.first_revenue+=app.truncated_rate
                    app.turn=1
                    app.first_status=False

            elif app.first_status==False:
                if 75<=mouseX<=305 and 275<=mouseY<=325:     # not in hold operation
                    app.turn=1

                elif 115<=mouseX<=265 and 350<=mouseY<=400:   # buy in operation
                    app.first_status=True
                    app.turn=1
        
        elif app.turn==1:
            if app.second_status==True:
                if 1240<=mouseX<=1440 and 275<=mouseY<=325:   # in hold operation
                    app.turn=0
                    app.first_to_show+=1
                    app.last_to_show+=1
                    app.second_revenue+=app.truncated_rate
                    onMousePress(app,0,800)

                elif 1265<=mouseX<=1415 and 350<=mouseY<=400:   # sell operation
                    app.second_revenue+=app.truncated_rate
                    app.turn=0
                    app.first_to_show+=1
                    app.last_to_show+=1
                    app.second_status=False
                    onMousePress(app,0,800)

            elif app.second_status==False:
                if 1225<=mouseX<=1455 and 275<=mouseY<=325:     # not in hold operation
                    app.first_to_show+=1
                    app.last_to_show+=1
                    app.turn=0
                    onMousePress(app,0,800)

                elif 1265<=mouseX<=1415 and 350<=mouseY<=400:   # buy in operation
                    app.second_status=True
                    app.first_to_show+=1
                    app.last_to_show+=1
                    app.turn=0
                    onMousePress(app,0,800)
        
        if app.last_to_show>=app.extension:
            app.game="Double_settlement"

    elif app.game=='Double_settlement':
        if 650<=mouseX<=950 and 600<=mouseY<=700:
            app.game='StartPage'

    elif app.game=='Instructions':
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='StartPage'

        elif 600<=mouseX<=1400 and 200<=mouseY<=300:
            app.game="Home_P_I"

        elif 600<=mouseX<=1400 and 300<mouseY<=400:
            app.game="Single_I"

        elif 600<=mouseX<=1400 and 400<mouseY<=500:
            app.game="AI_I"

        elif 600<=mouseX<=1400 and 500<mouseY<=600:
            app.game='Double_I'

        elif 600<=mouseX<=1400 and 600<mouseY<=700:
            app.game='Settings_I'
    
    elif app.game=='Settings':
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='StartPage'
        elif 1155<=mouseX<=1195 and 205<=mouseY<=245:
            app.game='Settings_I'
        elif 945<=mouseX<=995 and 300<=mouseY<=350:
            if os.path.exists('highscore.txt'):
                with open('highscore.txt', 'w') as f:
                    pass

    elif app.game=="AI":
        app.current_list=app.selected_list[app.first_to_show:app.last_to_show]
        app.highest,app.lowest, app.pix=find_pix_double(app)

        app.today_list=app.current_list[-1]
        app.start_price=app.today_list[1]
        app.yesterday_list=app.current_list[-2]
        app.yesterday_end_price=app.yesterday_list[4]
        app.end_price=app.today_list[4]
        app.high_price=app.today_list[2]
        app.low_price=app.today_list[3]
        app.trade_volume=app.today_list[5]
        app.change_rate=(app.end_price-app.yesterday_end_price)/app.yesterday_end_price*100
        app.truncated_rate=math.trunc(app.change_rate*100)/100
        app.block_color='green'

        if 120<=mouseX<170 and 700<=mouseY<=750:
            app.game='StartPage'

        if (75<=mouseX<=305 and 275<=mouseY<=325) or (115<=mouseX<=265 and 350<=mouseY<=400):
            AI(app)
            if app.c_op=="Buy":
                app.computer_status=True
            elif app.c_op=="Sell":
                app.computer_status=False
                app.computer_revenue+=app.truncated_rate
            elif app.c_op=='Keep Holding':
                app.computer_status=True
                app.computer_revenue+=app.truncated_rate
            elif app.c_op=='Keep Not Holding':
                app.computer_status=False
        
        if app.human_status==True:
            if 90<=mouseX<=290 and 275<=mouseY<=325:   # in hold operation
                app.human_revenue+=app.truncated_rate
                app.first_to_show+=1
                app.last_to_show+=1
                onMousePress(app,0,800)
                
            elif 115<=mouseX<=265 and 350<=mouseY<=400:   # sell operation
                app.human_revenue+=app.truncated_rate
                app.human_status=False
                app.first_to_show+=1
                app.last_to_show+=1
                onMousePress(app,0,800)

        elif app.human_status==False:
            if 75<=mouseX<=305 and 275<=mouseY<=325:     # not in hold operation
                app.first_to_show+=1
                app.last_to_show+=1
                onMousePress(app,0,800)

            elif 115<=mouseX<=265 and 350<=mouseY<=400:   # buy in operation
                app.human_status=True
                app.first_to_show+=1
                app.last_to_show+=1
                onMousePress(app,0,800)

        if app.last_to_show>=app.extension:
            app.game="AI_settlement"

    elif app.game=="Home_P_I":
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='Instructions'
    elif app.game=="Single_I":
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='Instructions'
    elif app.game=="Double_I":
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='Instructions'
    elif app.game=="AI_I":
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='Instructions'
    elif app.game=='Settings_I':
        if 1300<=mouseX<=1500 and 50<=mouseY<=100:
            app.game='Instructions'

    elif app.game=='AI_selection':
        if 185<=mouseX<=585 and 230<=mouseY<=680:
            app.game='AI'
            app.AI_type='Easy'
        elif 570<=mouseX<=970 and 230<=mouseY<=680:
            app.game='AI'
            app.AI_type='Medium'
        elif 955<=mouseX<=1355 and 230<=mouseY<=680:
            app.game='AI'
            app.AI_type='Hard'
        elif 1370<=mouseX<=1430 and 45<=mouseY<105:
            app.game='StartPage'

    elif app.game=='AI_settlement':
        if 630<=mouseX<=970 and 600<=mouseY<=700:
            app.game='StartPage'

def onMouseMove(app,mouseX,mouseY):
    if app.game=='StartPage':
        if 1385<=mouseX<=1415 and 60<=mouseY<=90:
            app.mainpage_icon_settings=False
            app.mainpage_icon_info=True
        
        elif 1330<=mouseX<=1370 and 55<=mouseY<=95:
            app.mainpage_icon_settings=True
            app.mainpage_icon_info=False

        else:
            app.mainpage_icon_settings=False
            app.mainpage_icon_info=False
        
        if 280<=mouseX<=620 and 350<=mouseY<=400:
            app.prep_selection=1

        elif 280<=mouseX<=730 and 450<=mouseY<=500:
            app.prep_selection=2

        elif 280<=mouseX<=620 and 550<=mouseY<=600:
            app.prep_selection=3

        else:
            app.prep_selection=0

    elif app.game=='Double_player':
        if app.first_status==False:
            if 75<=mouseX<=305 and 275<=mouseY<=325:
                app.doubleKNH_1=True
                app.doubleB_1=False
            elif 115<=mouseX<=265 and 350<=mouseY<=400:
                app.doubleKNH_1=False
                app.doubleB_1=True
            else:
                app.doubleKNH_1=False
                app.doubleB_1=False
        
        elif app.first_status==True:
            if 90<=mouseX<=290 and 275<=mouseY<=325:
                app.doubleKH_1=True
                app.doubleS_1=False
            elif 115<=mouseX<=265 and 350<=mouseY<=400:
                app.doubleKH_1=False
                app.doubleS_1=True
            else:
                app.doubleKH_1=False
                app.doubleS_1=False
        
        if app.second_status==False:
            if 1225<=mouseX<=1455 and 275<=mouseY<=325:    
                app.doubleKNH_2=True
                app.doubleB_2=False
            elif 1265<=mouseX<=1415 and 350<=mouseY<=400:   
                app.doubleKNH_2=False
                app.doubleB_2=True
            else:
                app.doubleKNH_2=False
                app.doubleB_2=False

        elif app.second_status==True:
            if 1240<=mouseX<=1440 and 275<=mouseY<=325:   # in hold operation
                app.doubleKH_2=True
                app.doubleS_2=False
            elif 1265<=mouseX<=1415 and 350<=mouseY<=400:   # sell operation
                app.doubleKH_2=False
                app.doubleS_2=True
            else:
                app.doubleKH_2=False
                app.doubleS_2=False

    elif app.game=='Instructions':
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.instruction_icon_exit=True
        else:
            app.instruction_icon_exit=False

        if 600<=mouseX<=1400 and 200<=mouseY<=300:
            app.instruction_prep_selection=1

        elif 600<=mouseX<=1400 and 300<mouseY<=400:
            app.instruction_prep_selection=2

        elif 600<=mouseX<=1400 and 400<mouseY<=500:
            app.instruction_prep_selection=3

        elif 600<=mouseX<=1400 and 500<mouseY<=600:
            app.instruction_prep_selection=4

        elif 600<=mouseX<=1400 and 600<mouseY<=700:
            app.instruction_prep_selection=5

        else:
            app.instruction_prep_selection=0
    
    elif app.game=='AI':
        if app.human_status==False:
            if 75<=mouseX<=305 and 275<=mouseY<=325:
                app.AIKNH_1=True
                app.AIB_1=False
            elif 115<=mouseX<=265 and 350<=mouseY<=400:
                app.AIKNH_1=False
                app.AIB_1=True
            else:
                app.AIKNH_1=False
                app.AIB_1=False
        
        elif app.human_status==True:
            if 90<=mouseX<=290 and 275<=mouseY<=325:
                app.AIKH_1=True
                app.AIS_1=False
            elif 115<=mouseX<=265 and 350<=mouseY<=400:
                app.AIKH_1=False
                app.AIS_1=True
            else:
                app.AIKH_1=False
                app.AIS_1=False

    elif app.game=='Settings':
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.settings_icon_exit=True
        else:
            app.settings_icon_exit=False
        
        if 945<=mouseX<=995 and 300<=mouseY<=350:
            app.refreshing_color='red'
        else:
            app.refreshing_color='black'
    
    elif app.game=="Home_P_I":
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.HomePI_icon_exit=True
        else:
            app.HomePI_icon_exit=False

        if 135<=mouseX<=440 and 350<=mouseY<=670:
            app.HPI_1=True
            app.HPI_2=False
            app.HPI_3=False
        elif 505<=mouseX<=845 and 350<=mouseY<=670:
            app.HPI_1=False
            app.HPI_2=True
            app.HPI_3=False
        elif 752<=mouseX<=812 and 278<=mouseY<=304:
            app.HPI_1=False
            app.HPI_2=False
            app.HPI_3=True
        else:
            app.HPI_1=False
            app.HPI_2=False
            app.HPI_3=False

    elif app.game=="Single_I":
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.SingleI_icon_exit=True
        else:
            app.SingleI_icon_exit=False
    elif app.game=="Double_I":
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.DoubleI_icon_exit=True
        else:
            app.DoubleI_icon_exit=False
    elif app.game=="AI_I":
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.AII_icon_exit=True
        else:
            app.AII_icon_exit=False
    
    elif app.game=='Settings_I':
        if 1370<=mouseX<=1430 and 45<=mouseY<=105:
            app.SettingsI_icon_exit=True
        else:
            app.SettingsI_icon_exit=False

        if 255<=mouseX<=705 and 345<=mouseY<=375:
            app.SI_1=True
            app.SI_2=False
            app.SI_3=False
            app.SI_4=False
        elif 350<=mouseX<=610 and 391<=mouseY<=429:
            app.SI_1=False
            app.SI_2=True
            app.SI_3=False
            app.SI_4=False
        elif 90<=mouseX<=870 and 462<=mouseY<=492:
            app.SI_1=False
            app.SI_2=False
            app.SI_3=True
            app.SI_4=False
        elif 84<=mouseX<=876 and 540<=mouseY<=570:
            app.SI_1=False
            app.SI_2=False
            app.SI_3=False
            app.SI_4=True
        else:
            app.SI_1=False
            app.SI_2=False
            app.SI_3=False
            app.SI_4=False
        
    elif app.game=='GameMode':
        if 70<=mouseX<=130 and 20<=mouseY<=80:
            app.exit_one_icon=True
        else:
            app.exit_one_icon=False

        if app.status==True:
            if 950<=mouseX<=1150 and 450<=mouseY<=500:
                app.keepholdingcolor='red'
                app.buycolor='black'
                app.sellcolor='black'
                app.keepnotholdingcolor='black'
            elif 1275<=mouseX<=1425 and 450<=mouseY<=500:
                app.keepholdingcolor='black'
                app.buycolor='black'
                app.sellcolor='red'
                app.keepnotholdingcolor='black'
            else:
                app.keepholdingcolor='black'
                app.buycolor='black'
                app.sellcolor='black'
                app.keepnotholdingcolor='black'
        
        elif app.status==False:
            if 935<=mouseX<=1165 and 450<=mouseY<=500:
                app.keepholdingcolor='black'
                app.buycolor='black'
                app.sellcolor='black'
                app.keepnotholdingcolor='red'
            elif 1275<=mouseX<=1425 and 450<=mouseY<=500:
                app.keepholdingcolor='black'
                app.buycolor='red'
                app.sellcolor='black'
                app.keepnotholdingcolor='black'
            else:
                app.keepholdingcolor='black'
                app.buycolor='black'
                app.sellcolor='black'
                app.keepnotholdingcolor='black'

    elif app.game=='AI_selection':
        if 285<=mouseX<=485 and 230<=mouseY<=600:
            app.selection_easy=True
            app.selection_medium=False
            app.selection_hard=False
        elif 670<=mouseX<=870 and 230<=mouseY<=600:
            app.selection_easy=False
            app.selection_medium=True
            app.selection_hard=False
        elif 1055<=mouseX<=1255 and 230<=mouseY<=600:
            app.selection_easy=False
            app.selection_medium=False
            app.selection_hard=True
        else:
            app.selection_easy=False
            app.selection_medium=False
            app.selection_hard=False

        if 1370<=mouseX<=1430 and 45<=mouseY<105:
            app.exit_label_AI_selection=True
        else:
            app.exit_label_AI_selection=False

        
def onMouseDrag(app,mouseX,mouseY):
    if app.game=='Settings':
        if 200<=mouseY<=375:
            if mouseX<=550:
                app.fund_x=550
                app.fund=0.00
            elif 550<mouseX<1300:
                app.fund_x=mouseX
                app.fund=int((mouseX-550)/750*500000)
            elif mouseX>=1300:
                app.fund_x=1300
                app.fund=500000.00
        elif 375<mouseY<=535:
            if mouseX<=550:
                app.extension_x=550
                app.extension=20
                if 20<=app.display:
                    app.extension=app.display
                    app.extension_x=550+int(750*(app.extension-20)/80)
                else:
                    app.extension=20
                    app.extension_x=550
            elif 550<mouseX<1300:
                original_extension=int((mouseX-550)/750*80)+20
                if original_extension<=app.display:
                    app.extension_x=550+int(750*(app.extension-20)/80)
                    app.extension=app.display
                else:
                    app.extension=original_extension
                    app.extension_x=mouseX
            elif mouseX>=1300:
                app.extension_x=1300
                app.extension=100
        elif 535<mouseY<=700:
            if mouseX<=550:
                app.display_x=550
                app.display=10
            elif 550<mouseX<=1300:
                original_display=int((mouseX-550)/750*40)+10
                if original_display>=app.extension:
                    app.display=app.extension
                    app.display_x=550+int(750*(app.extension-10)/40)
                else:
                    app.display_x=mouseX
                    app.display=original_display
            elif mouseX>1300:
                if app.extension<=50:
                    app.display_x=550+int(750*(app.extension-10)/40)
                    app.display=app.extension
                else:
                    app.display=50
                    app.display_x=1300

        app.duration=app.extension-app.display

def redrawAll(app):
    if app.game=="GameMode":
        drawFundemental(app)   # in the game play
    elif app.game=="StartPage":
        drawStartPage(app)     # the startpage
    elif app.game=="Settlement":
        drawSettlement(app)    # the settlement page
    elif app.game=='Instructions':
        drawInstructions(app)
    elif app.game=='Double_player':
        drawDouble(app)
    elif app.game=="Double_settlement":
        drawDoubleSettlement(app)
    elif app.game=="Settings":
        drawSettings(app)
    elif app.game=="AI":
        drawAI(app)
    elif app.game=="Home_P_I":
        drawHPI(app)
    elif app.game=="Single_I":
        drawSI(app)
    elif app.game=="Double_I":
        drawDI(app)
    elif app.game=="AI_I":
        drawAI_I(app)
    elif app.game=='Settings_I':
        drawSet_I(app)
    elif app.game=='AI_selection':
        drawAI_selection(app)
    elif app.game=='AI_settlement':
        drawAI_Settlement(app)

def drawFundemental(app):
    drawImage(app.playing_back,770,400,width=1540,height=800,opacity=30,align='center')
    drawLine(800,0,800,1000)  
    drawLine(800,350,1700,350)
    drawImage(app.exit_url,100,50,width=60,height=60,align='center')

    if app.exit_one_icon==True:
        drawLabel("Back to start page",100,100,size=15)
        drawRect(35,90,130,20,fill=None,border='black')
    

    for i in range(0,app.display):
        thatday_list=app.current_list[i]
        thatstart_price=thatday_list[1]
        thatend_price=thatday_list[4]
        thathigh_price=thatday_list[2]
        thatlow_price=thatday_list[3]

        if thatend_price>thatstart_price:
            block_color='green'
        elif thatend_price<thatstart_price:
            block_color='red'
        else:
            block_color='grey'

        start_y=175+int((app.highest-thatstart_price)*app.pix)
        end_y=175+int((app.highest-thatend_price)*app.pix)

        big_interval=680/app.display
        small_interval=int(2*(big_interval)/3)

        k_left=50+int(i*big_interval)
        k_right=int(k_left+small_interval)

        if thatstart_price<thatend_price:
            drawRect(k_left,end_y,small_interval,abs(end_y-start_y),fill=block_color)
        elif thatend_price<thatstart_price:
            drawRect(k_left,start_y,small_interval,abs(end_y-start_y),fill=block_color)
        elif thatend_price==thatstart_price:
            drawLine(k_left,start_y,k_right,end_y)

        high_y=int(175+(app.highest-thathigh_price)*app.pix)
        low_y=int(175+(app.highest-thatlow_price)*app.pix)

        drawLine(k_left+int(small_interval/2),high_y,k_left+int(small_interval/2),low_y,fill=block_color)
    

    if app.truncated_rate<0:
        truncate_color="red"
    elif app.truncated_rate==0:
        truncate_color='grey'
    else:
        truncate_color='green'
    
    if app.start_price<app.yesterday_end_price:
        start_color='red'
    elif app.start_price==app.yesterday_end_price:
        start_color='grey'
    else:
        start_color='green'

    if app.end_price<app.yesterday_end_price:
        end_color='red'
    elif app.end_price==app.yesterday_end_price:
        end_color='grey'
    else:
        end_color='green'

    if app.high_price<app.yesterday_end_price:
        high_color='red'
    elif app.high_price==app.yesterday_end_price:
        high_color='grey'
    else:
        high_color='green'

    if app.low_price<app.yesterday_end_price:
        low_color='red'
    elif app.low_price==app.yesterday_end_price:
        low_color='grey'
    else:
        low_color='green'

    drawLabel(f'Today is the Day {app.first_to_show+1}. ({app.duration-app.first_to_show-1} days left)', 1200,40,size=25,font='Arial',bold=True)
    drawLabel(f'Open Price: {app.start_price}',1070,100,size=25,font='Arial',fill=start_color)
    drawLabel(f'Close Price: {app.end_price}',1320,100,size=25,font='Arial',fill=end_color)
    drawLabel(f'Highest Price: {app.high_price}',1070,160,size=25,font='Arial',fill=high_color)
    drawLabel(f'Lowest Price: {app.low_price}',1320,160,size=25,font='Arial',fill=low_color)
    drawLabel(f'Rate of Change: {app.truncated_rate}%',1200,220,size=25,font='Arial',fill=truncate_color)
    drawLabel(f'Volume: {app.trade_volume}',1200,280,size=25,font='Arial')

    if app.status==False:
        drawLabel('Current Status: Not in hold', 1200,700, size=35,bold=True,fill='blue')
    else:
        drawLabel('Current Status: In hold', 1200,700,size=35,bold=True,fill='brown')

    if app.revenue<0:
        revenue_color='red'
    elif app.revenue==0:
        revenue_color='grey'
    else:
        revenue_color='green'

    if app.status==True:
        drawRect(950,450,200,50,fill=None,border="black")
        drawLabel("Keep Holding",1050,475,size=25,fill=app.keepholdingcolor)
        drawRect(1275,450,150,50,fill=None,border="black")
        drawLabel("Sell",1350,475,size=25,fill=app.sellcolor)
        drawLabel(f"Total revenue: {math.trunc(app.revenue*100)/100}%", 1200,600,size=50,fill=revenue_color,bold=True)
    elif app.status==False:
        drawRect(935,450,230,50,fill=None,border="black")
        drawLabel("Keep Not Holding",1050,475,size=25,fill=app.keepnotholdingcolor)
        drawRect(1275,450,150,50,fill=None,border="black")
        drawLabel("Buy",1350,475,size=25,fill=app.buycolor)
        drawLabel(f"Total revenue: {math.trunc(app.revenue*100)/100}%", 1200,600,size=50,fill=revenue_color,bold=True)

def drawStartPage(app):
    drawImage(app.back,770,400,width=1540,height=800,align='center',opacity=50)
    drawLabel('Simulated Stock Trading Game',800,110,size=70,font='Palatino Linotype',bold=True)
    drawLabel("Start a Game!",475,275,size=60,fill='Orange',font='Georgia',bold=True)
    drawLabel('One Player', 400, 375,size=40,align='left',font='Georgia',bold=True)
    drawLabel("Game with an AI!", 400,475,size=40,align='left',font='Georgia',bold=True)
    drawLabel("Two Players", 400, 575,size=40,align='left',font='Georgia',bold=True)
    drawImage(app.setting_url,1350,75,width=40,height=40,align="center")
    drawLabel('i',1400,75,size=20,font='consolas',fill='black',align="center")
    drawCircle(1400,75,15,border='Black',fill=None)
    drawRect(150,200,650,510,fill=None,border='black')
    drawRect(850,200,650,510,fill=None,border='black')
    drawLabel("Ranking Board",1175,250,size=40,font='Georgia',bold=True)
    drawLabel("(Top 10 Grades for Single-Player Mode)",1175,290,size=20,font='Georgia')

    if os.path.exists('highscore.txt'):
        with open('highscore.txt', 'r') as f:
            highscores= f.readlines()

    top_grades=[float(line.strip()) for line in highscores]

    if len(top_grades)>=1:
        drawLabel("Gold:   "+str(pythonRound(top_grades[0],2))+'% Revenue',1175,340,size=50,font='Georgia',align='center',fill='gold',bold=True)
    if len(top_grades)>=3:
        drawLabel("Silver:   "+str(pythonRound(top_grades[2],2))+'% Revenue',1175,400,size=35,font='Georgia',align='center',fill='silver',bold=True)
    if len(top_grades)>=5:
        drawLabel("Bronze:   "+str(pythonRound(top_grades[4],2))+'% Revenue',1175,450,size=30,font='Georgia',align='center',fill='brown',bold=True)
    if len(top_grades)>=7:
        drawLabel("4th place:   "+str(pythonRound(top_grades[6],2))+'% Revenue',1175,490,size=25,font='Georgia',align='center',fill='black')
    if len(top_grades)>=9:
        drawLabel("5th place:   "+str((top_grades[8],2))+'% Revenue',1175,520,size=25,font='Georgia',align='center',fill='black')
    if len(top_grades)>=11:
        drawLabel("6th place:   "+str(pythonRound(top_grades[10],2))+'% Revenue',1175,550,size=25,font='Georgia',align='center',fill='black')
    if len(top_grades)>=13:
        drawLabel("7th place:   "+str(pythonRound(top_grades[12],2))+'% Revenue',1175,580,size=25,font='Georgia',align='center',fill='black')
    if len(top_grades)>=15:
        drawLabel("8th place:   "+str(pythonRound(top_grades[14],2))+'% Revenue',1175,610,size=25,font='Georgia',align='center',fill='black')
    if len(top_grades)>=17:
        drawLabel("9th place:   "+str(pythonRound(top_grades[16],2))+'% Revenue',1175,640,size=25,font='Georgia',align='center',fill='black')
    if len(top_grades)>=19:
        drawLabel("10th place:   "+str(pythonRound(top_grades[18],2))+'% Revenue',1175,670,size=25,font='Georgia',align='center',fill='black')

    if app.mainpage_icon_settings==True:
        drawRect(1310,102,80,21,fill=None,border="black")
        drawLabel("Settings",1350,112,size=14,bold=True)
    elif app.mainpage_icon_info==True:
        drawRect(1350,102,100,21,fill=None,border="black")
        drawLabel('Instructions',1400,112,size=14,bold=True)

    if app.prep_selection==0:
        drawCircle(300,375,25,fill='green')
        drawCircle(300,475,25,fill='green')
        drawCircle(300,575,25,fill='green')
    elif app.prep_selection==1:
        drawImage(app.pointing_url,300,375,width=60,height=40,align='center')
        drawCircle(300,475,25,fill='green')
        drawCircle(300,575,25,fill='green')
    elif app.prep_selection==2:
        drawCircle(300,375,25,fill='green')
        drawImage(app.pointing_url,300,475,width=60,height=40,align='center')
        drawCircle(300,575,25,fill='green')
    elif app.prep_selection==3:
        drawCircle(300,375,25,fill='green')
        drawCircle(300,475,25,fill='green')
        drawImage(app.pointing_url,300,575,width=60,height=40,align='center')

    if app.instruction_status==False:
        drawLabel("Suggest reading the instructions before playing!",1375,35,size=12,fill='red',font='Georgia')
        drawPolygon(1230,23,1520,23,1520,45,1410,45,1400,55,1390,45,1230,45,fill=None,border="red")
        drawCircle(1411,64,7,fill='red')

        
def drawSettlement(app):
    drawImage(app.setting_back,0,0,width=1540,height=800,opacity=80)
    drawLabel("End of the round!",800,250,size=60,fill='orange',bold=True)
    drawLabel(f"Total Revenue Gained: {math.trunc(app.revenue*100)/100}%",800,400,size=30)
    drawLabel("Return to start page",800,550,size=30,bold=True)
    drawRect(630,500,340,100,fill=None,border='black')
    if app.surpass==True:
        drawLabel("Congratulations! New High Score!",800,150,size=60,fill='Orange')

def drawDouble(app):
    drawImage(app.playing_back,770,400,width=1540,height=800,opacity=30,align='center')
    drawLine(385,0,385,800)
    drawLine(1155,0,1155,800)
    drawLine(385,300,1155,300)

    for i in range(0,app.display):
        thatday_list=app.current_list[i]
        thatstart_price=thatday_list[1]
        thatend_price=thatday_list[4]
        thathigh_price=thatday_list[2]
        thatlow_price=thatday_list[3]

        if thatend_price>thatstart_price:
            block_color='green'
        elif thatend_price<thatstart_price:
            block_color='red'
        else:
            block_color='grey'

        start_y=420+int((app.highest-thatstart_price)*app.pix)
        end_y=420+int((app.highest-thatend_price)*app.pix)

        big_interval=680/app.display
        small_interval=int(2*big_interval/3)

        k_left=int(440+i*big_interval)
        k_right=int(k_left+small_interval)

        if thatstart_price<thatend_price:
            drawRect(k_left,end_y,small_interval,abs(end_y-start_y),fill=block_color)
        elif thatend_price<thatstart_price:
            drawRect(k_left,start_y,small_interval,abs(end_y-start_y),fill=block_color)
        elif thatend_price==thatstart_price:
            drawLine(k_left,start_y,k_right,end_y)

        high_y=420+(app.highest-thathigh_price)*app.pix
        low_y=420+(app.highest-thatlow_price)*app.pix

        drawLine(k_left+int(small_interval/2),high_y,k_left+int(small_interval/2),low_y,fill=block_color)
    
    drawLabel(f'Today is the Day {app.first_to_show+1}. ({app.duration-app.first_to_show-1} days left)', 770,35,size=25,font='Arial')
    drawLabel(f'Open Price: {app.start_price}',550,100,size=25,font='Arial')
    drawLabel(f'Close Price: {app.end_price}',990,100,size=25,font='Arial')
    drawLabel(f'Highest Price: {app.high_price}',550,155,size=25,font='Arial')
    drawLabel(f'Lowest Price: {app.low_price}',990,155,size=25,font='Arial')
    drawLabel(f'Rate of Change: {app.truncated_rate}%',770,210,size=25,font='Arial')
    drawLabel(f'Volume: {app.trade_volume}',770,265,size=25,font='Arial')

    drawLabel("Player 1",190,200,size=50)

    if app.first_status==True:
        if app.turn==0 and app.doubleKH_1==False:
            drawCircle(80,300,15,fill='green')
        elif app.turn==0 and app.doubleKH_1==True:
            drawImage(app.pointing_url, 75,300,width=60,height=40,align='center')
        elif app.turn==1:
            drawCircle(80,300,15,fill='red')
        
        if app.turn==0 and app.doubleS_1==False:
            drawCircle(125,375,15,fill='green')
        elif app.turn==0 and app.doubleS_1==True:
            drawImage(app.pointing_url, 120,375,width=60,height=40,align='center')
        elif app.turn==1:
            drawCircle(125,375,15,fill='red')

        drawLabel("Keep Holding",190,300,size=25)
        drawLabel("Sell",190,375,size=25)
        drawLabel("Total revenue:",190,475,size=50)
        drawLabel(f'{(math.trunc(app.first_revenue*100)/100)}%',190,550,size=30,bold=True)

    elif app.first_status==False:
        if app.turn==0 and app.doubleKNH_1==False:
            drawCircle(60,300,15,fill='green')
        elif app.turn==0 and app.doubleKNH_1==True:
            drawImage(app.pointing_url, 50,300,width=60,height=40,align='center')
        elif app.turn==1:
            drawCircle(60,300,15,fill='red')
        
        if app.turn==0 and app.doubleB_1==False:
            drawCircle(130,375,15,fill='green')
        elif app.turn==0 and app.doubleB_1==True:
            drawImage(app.pointing_url, 120,375,width=60,height=40,align='center')
        elif app.turn==1:
            drawCircle(130,375,15,fill='red')

        drawLabel("Keep Not Holding",190,300,size=25)
        drawLabel("Buy",190,375,size=25)
        drawLabel("Total revenue:", 190,475,size=40)
        drawLabel(f'{(math.trunc(app.first_revenue*100)/100)}%',190,550,size=30,bold=True)
    
    if app.first_status==True:
        drawLabel("Current Status: In Hold", 190,625,size=25,fill='brown')
    elif app.first_status==False:
        drawLabel("Current Status: Not In Hold", 190,625,size=25,fill='blue')

    drawLabel("Player 2",1340,200,size=50)
    if app.second_status==True:
        drawLabel("Keep Holding",1340,300,size=25)
        drawLabel("Sell",1340,375,size=25)
        drawLabel("Total revenue:",1340,475,size=50)
        drawLabel(f'{(math.trunc(app.second_revenue*100)/100)}%',1340,550,size=30,bold=True)
    elif app.second_status==False:
        drawLabel("Keep Not Holding",1340,300,size=25)
        drawLabel("Buy",1340,375,size=25)
        drawLabel("Total revenue:",1340,475,size=40)
        drawLabel(f'{(math.trunc(app.second_revenue*100)/100)}%',1340,550,size=30,bold=True)
    
    if app.second_status==True:
        if app.turn==1 and app.doubleKH_2==False:
            drawCircle(1225,300,15,fill='green')
        elif app.turn==1 and app.doubleKH_2==True:
            drawImage(app.pointing_url, 1220,300,width=60,height=40,align='center')
        elif app.turn==0:
            drawCircle(1225,300,15,fill='red')
        
        if app.turn==1 and app.doubleS_2==False:
            drawCircle(1280,375,15,fill='green')
        elif app.turn==1 and app.doubleS_2==True:
            drawImage(app.pointing_url, 1275,375,width=60,height=40,align='center')
        elif app.turn==0:
            drawCircle(1280,375,15,fill='red')

        drawLabel("Current Status: In Hold",1340,625,size=25,fill='brown')

    elif app.second_status==False:
        if app.turn==1 and app.doubleKNH_2==False:
            drawCircle(1210,300,15,fill='green')
        elif app.turn==1 and app.doubleKNH_2==True:
            drawImage(app.pointing_url, 1210,300,width=60,height=40,align='center')
        elif app.turn==0:
            drawCircle(1210,300,15,fill='red')
        
        if app.turn==1 and app.doubleB_2==False:
            drawCircle(1280,375,15,fill='green')
        elif app.turn==1 and app.doubleB_2==True:
            drawImage(app.pointing_url, 1280,375,width=60,height=40,align='center')
        elif app.turn==0:
            drawCircle(1280,375,15,fill='red')

        drawLabel("Current Status: Not In Hold",1340,625,size=25,fill='blue')

    if app.turn==0:
        drawRect(175,80,30,60,fill='green',border=None)
        drawPolygon(160,140,220,140,190,180,fill='green',border=None)
        drawLabel("It's Your Turn!", 190,50,fill='green',size=20,font="Arial")
        drawCircle(1340,120,50,fill='red')
        drawLabel("Hold On!",1340,40,fill="red",size=20)
    elif app.turn==1:
        drawRect(1325,80,30,60,fill='green',border=None)
        drawPolygon(1310,140,1370,140,1340,180,fill='green',border=None)
        drawLabel("It's Your Turn!",1340,50,fill='green',size=20,font="Arial")
        drawCircle(190,120,50,fill='red')
        drawLabel("Hold On!",190,40,fill="red",size=20)
    
    drawImage(app.exit_url,120,725,width=50,height=50,align='left')

def drawDoubleSettlement(app):
    drawRect(0,0,1540,800,fill='blue',opacity=25)
    drawLabel("End of the round!",800,150,size=80)
    if app.first_revenue>app.second_revenue:
        drawLabel("Player 1 Won!",800,300,size=50,fill='red')
    elif app.second_revenue>app.first_revenue:
        drawLabel("Player 2 Won!",800,300,size=50,fill='red')
    elif app.second_revenue==app.first_revenue:
        drawLabel("Tie!",800,300,size=50,fill='red')
    drawLabel("Player 1",510,450,size=35)
    drawLabel(f"Player 1's Revenue: {math.trunc(app.first_revenue*100)/100}%",510,515,size=30,bold=True)
    drawLabel('Player 2',1020,450,size=35)
    drawLabel(f"Player 2's Revenue: {math.trunc(app.second_revenue*100)/100}%",1020,515,size=30,bold=True)
    drawLabel("Return to start page",800,650,size=30)
    drawRect(650,600,300,100,fill=None,border='black')

def drawInstructions(app):
    drawImage(app.setting_back,0,0,width=1540,height=800,opacity=80)
    drawLabel("Instructions Menu",800,125,size=60,fill='orange',font='Georgia')
    drawLabel('Instructions for Home Page', 600, 250,size=40,align='left',font='Georgia')
    drawLabel('Instructions for One Player', 600, 350,size=40,align='left',font='Georgia')
    drawLabel("Instructions for Game with an AI", 600,450,size=40,align='left',font='Georgia')
    drawLabel("Instructions for Two Players", 600, 550,size=40,align='left',font='Georgia')
    drawLabel("Instructions for Settings", 600, 650,size=40,align='left',font='Georgia')
    if app.instruction_prep_selection==0:
        drawCircle(300,250,25,fill='green')
        drawCircle(300,350,25,fill='green')
        drawCircle(300,450,25,fill='green')
        drawCircle(300,550,25,fill='green')
        drawCircle(300,650,25,fill='green')
    elif app.instruction_prep_selection==1:
        drawImage(app.pointing_url,300,250,width=60,height=40,align='center')
        drawCircle(300,350,25,fill='green')
        drawCircle(300,450,25,fill='green')
        drawCircle(300,550,25,fill='green')
        drawCircle(300,650,25,fill='green')
    elif app.instruction_prep_selection==2:
        drawCircle(300,250,25,fill='green')
        drawImage(app.pointing_url,300,350,width=60,height=40,align='center')
        drawCircle(300,450,25,fill='green')
        drawCircle(300,550,25,fill='green')
        drawCircle(300,650,25,fill='green')
    elif app.instruction_prep_selection==3:
        drawCircle(300,250,25,fill='green')
        drawCircle(300,350,25,fill='green')
        drawImage(app.pointing_url,300,450,width=60,height=40,align='center')
        drawCircle(300,550,25,fill='green')
        drawCircle(300,650,25,fill='green')
    elif app.instruction_prep_selection==4:
        drawCircle(300,250,25,fill='green')
        drawCircle(300,350,25,fill='green')
        drawCircle(300,450,25,fill='green')
        drawImage(app.pointing_url,300,550,width=60,height=40,align='center')
        drawCircle(300,650,25,fill='green')
    elif app.instruction_prep_selection==5:
        drawCircle(300,250,25,fill='green')
        drawCircle(300,350,25,fill='green')
        drawCircle(300,450,25,fill='green')
        drawCircle(300,550,25,fill='green')
        drawImage(app.pointing_url,300,650,width=60,height=40,align='center')

    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')

    if app.instruction_icon_exit==True:
        drawRect(1315,110,170,20,fill=None,border='black')
        drawLabel("Back to Home Page", 1400,120,size=14,bold=True)

def drawSettings(app):
    drawImage(app.setting_back,0,0,width=1540,height=800,opacity=80)
    drawLabel("Settings",800,125,size=80,font='Georgia')
    drawLabel("Please read the instructions before customizing the settings",750,225,size=30,fill='red',font='Arial')
    drawImage(app.rightarrow,1175,225,width=40,height=40,align='center')

    drawLabel("Reset the ranking board",750,325,size=30,font='Georgia')
    drawRect(945,300,50,50,fill=None,border=app.refreshing_color)
    drawImage(app.refresh_icon,970,325,width=40,height=40,align='center')
    drawLabel("Duration of the Game (Days)",270,450,size=30,font='Georgia')
    drawArc(550,450,20,20,90,180,fill="black",border='black')
    drawRect(550,440,750,20,fill="black")
    drawArc(1300,450,20,20,-90,180,fill="black",border='black')
    drawLabel("Days to Display on the Graph (Days)",270,600,size=30,font='Georgia')
    drawArc(550,600,20,20,90,180,fill="black",border='black')
    drawRect(550,590,750,20,fill="black")
    drawArc(1300,600,20,20,-90,180,fill="black",border='black')

    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')

    drawRect(550,445,750,10,fill='white')
    drawCircle(app.extension_x,450,20,fill='red',border='black')
    drawLabel(app.extension,1400,450,size=20)
    drawRect(550,595,750,10,fill='white')
    drawCircle(app.display_x,600,20,fill='red',border='black')
    drawLabel(app.display,1400,600,size=20)

    if app.settings_icon_exit==True:
        drawRect(1315,110,170,20,fill=None,border='black')
        drawLabel("Back to Home Page", 1400,120,size=14,bold=True)

def drawAI(app):
    drawImage(app.playing_back,770,400,width=1540,height=800,opacity=20,align='center')
    drawLine(385,0,385,800)
    drawLine(1155,0,1155,800)
    drawLine(385,300,1155,300)
    drawImage(app.exit_url,120,725,width=50,height=50,align='left')

    for i in range(0,app.display):
        thatday_list=app.current_list[i]
        thatstart_price=thatday_list[1]
        thatend_price=thatday_list[4]
        thathigh_price=thatday_list[2]
        thatlow_price=thatday_list[3]

        if thatend_price>thatstart_price:
            block_color='green'
        elif thatend_price<thatstart_price:
            block_color='red'
        else:
            block_color='grey'

        start_y=420+int((app.highest-thatstart_price)*app.pix)
        end_y=420+int((app.highest-thatend_price)*app.pix)

        big_interval=680/app.display
        small_interval=int(2*big_interval/3)

        k_left=int(440+i*big_interval)
        k_right=int(k_left+small_interval)

        if thatstart_price<thatend_price:
            drawRect(k_left,end_y,small_interval,abs(end_y-start_y),fill=block_color)
        elif thatend_price<thatstart_price:
            drawRect(k_left,start_y,small_interval,abs(end_y-start_y),fill=block_color)
        elif thatend_price==thatstart_price:
            drawLine(k_left,start_y,k_right,end_y)

        high_y=420+(app.highest-thathigh_price)*app.pix
        low_y=420+(app.highest-thatlow_price)*app.pix

        drawLine(k_left+int(small_interval/2),high_y,k_left+int(small_interval/2),low_y,fill=block_color)

        if app.truncated_rate<0:
            truncate_color="red"
        elif app.truncated_rate==0:
            truncate_color='grey'
        else:
            truncate_color='green'
    
        if app.start_price<app.yesterday_end_price:
            start_color='red'
        elif app.start_price==app.yesterday_end_price:
            start_color='grey'
        else:
            start_color='green'

        if app.end_price<app.yesterday_end_price:
            end_color='red'
        elif app.end_price==app.yesterday_end_price:
            end_color='grey'
        else:
            end_color='green'

        if app.high_price<app.yesterday_end_price:
            high_color='red'
        elif app.high_price==app.yesterday_end_price:
            high_color='grey'
        else:
            high_color='green'

        if app.low_price<app.yesterday_end_price:
            low_color='red'
        elif app.low_price==app.yesterday_end_price:
            low_color='grey'
        else:
            low_color='green'

        if app.first_revenue<0:
            frevenue_color='red'
        elif app.first_revenue==0:
            frevenue_color='grey'
        else:
            frevenue_color='green'
        
        if app.second_revenue<0:
            srevenue_color='red'
        elif app.second_revenue==0:
            srevenue_color='grey'
        else:
            srevenue_color='green'
    
    drawLabel(f'Today is the Day {app.first_to_show}.', 770,35,size=25,font='Arial')
    drawLabel(f'Open Price: {app.start_price}',550,100,size=25,font='Arial',fill=start_color)
    drawLabel(f'Close Price: {app.end_price}',990,100,size=25,font='Arial',fill=end_color)
    drawLabel(f'Highest Price: {app.high_price}',550,155,size=25,font='Arial',fill=high_color)
    drawLabel(f'Lowest Price: {app.low_price}',990,155,size=25,font='Arial',fill=low_color)
    drawLabel(f'Rate of Change: {app.truncated_rate}%',770,210,size=25,font='Arial',fill=truncate_color)
    drawLabel(f'Volume: {app.trade_volume}',770,265,size=25,font='Arial')

    drawLabel("Player 1",190,210,size=50,font='Georgia')
    if app.human_status==True:
        drawLabel("Keep Holding",190,300,size=25)
        drawLabel("Sell",190,375,size=25)

        if app.AIKH_1==False:
            drawCircle(80,300,15,fill='green')
        elif app.AIKH_1==True:
            drawImage(app.pointing_url, 75,300,width=60,height=40,align='center')
        
        if app.AIS_1==False:
            drawCircle(125,375,15,fill='green')
        elif app.AIS_1==True:
            drawImage(app.pointing_url, 120,375,width=60,height=40,align='center')

        drawLabel("Total revenue:",190,475,size=40,font='Georgia',bold=True)
        drawLabel(f'{(math.trunc(app.human_revenue*100)/100)}%',190,550,size=30,fill=frevenue_color,font='Georgia',bold=True)

    elif app.human_status==False:
        if app.AIKNH_1==False:
            drawCircle(60,300,15,fill='green')
        elif app.AIKNH_1==True:
            drawImage(app.pointing_url, 50,300,width=60,height=40,align='center')
        
        if app.AIB_1==False:
            drawCircle(130,375,15,fill='green')
        elif app.AIB_1==True:
            drawImage(app.pointing_url, 120,375,width=60,height=40,align='center')

        drawLabel("Keep Not Holding",190,300,size=25)
        drawLabel("Buy",190,375,size=25)
        drawLabel("Total revenue:", 190,475,size=40,font='Georgia',bold=True)
        drawLabel(f'{(math.trunc(app.human_revenue*100)/100)}%',190,550,size=30,fill=frevenue_color,font='Georgia',bold=True)
    
    if app.human_status==True:
        drawLabel("Current Status: In Hold", 190,625,size=25,fill='brown')
    elif app.human_status==False:
        drawLabel("Current Status: Not In Hold", 190,625,size=25,fill='blue')

    drawLabel(app.AI_type+' AI',1340,200,size=50,font='Georgia')
    if app.computer_status==True:
        drawLabel("Total revenue:",1340,475,size=40,font='Georgia',bold=True)
        drawLabel(f'{(math.trunc(app.computer_revenue*100)/100)}%',1340,550,size=30,fill=srevenue_color,font='Georgia',bold=True)
    elif app.computer_status==False:
        drawLabel("Total revenue:",1340,475,size=40,font='Georgia',bold=True)
        drawLabel(f'{(math.trunc(app.computer_revenue*100)/100)}%',1340,550,size=30,fill=srevenue_color,font='Georgia',bold=True)
    
    if app.computer_status==True:
        drawLabel("Current Status: In Hold",1340,625,size=25,fill='brown')
    elif app.computer_status==False:
        drawLabel("Current Status: Not In Hold",1340,625,size=25,fill='blue')

    drawLabel("AI's operation",1340,265,size=20,font='Georgia')
    drawRect(1340,350,250,130,fill=None,border='black',align='center')

    drawLabel("AI choose to:",1340,310,size=20,font='Georgia')
    if app.c_op=='Buy':
        drawLabel(app.c_op,1340,350,size=20,font='Georgia',fill='brown')
    elif app.c_op=='Sell':
        drawLabel(app.c_op,1340,350,size=20,font="Georgia",fill='blue')
    else:
        drawLabel(app.c_op,1340,350,size=20,font='Georgia')
    
    drawLabel("in the last turn",1340,390,size=20,font='Georgia')


def drawAI_selection(app):
    drawImage(app.setting_back,0,0,width=1540,height=800)
    drawLabel("Please select the difficulty of AI",780,150,size=80,font='Georgia')
    drawImage(app.AI_e_icon,385,350,width=200,height=200,align='center')
    drawImage(app.AI_m_icon,770,350,width=200,height=200,align='center')
    drawImage(app.AI_h_icon,1155,350,width=200,height=200,align='center')
    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')

    if app.selection_easy==True:
        drawRect(185,230,400,450,fill='green',opacity=25,border='green')
        drawImage(app.AI_e_icon,385,350,width=200,height=200,align='center')
        drawLabel('Easy AI',385,500,size=50,font='Georgia')
        drawLabel("Recommended for beginners",385,550,size=30,font='Georgia')

    if app.selection_medium==True:
        drawRect(570,230,400,450,fill='green',opacity=25,border='green')
        drawImage(app.AI_m_icon,770,350,width=200,height=200,align='center')
        drawLabel('Medium AI',770,500,size=50,font='Georgia')
        drawLabel("Recommended for players",770,550,size=30,font='Georgia')
        drawLabel("with little experience",770,600,size=30,font='Georgia')

    if app.selection_hard==True:
        drawRect(955,230,400,450,fill='green',opacity=25,border='green')
        drawImage(app.AI_h_icon,1155,350,width=200,height=200,align='center')
        drawLabel('Hard AI',1155,500,size=50,font='Georgia')
        drawLabel("Recommended for masters",1155,550,size=30,font='Georgia')
    
    if app.exit_label_AI_selection==True:
        drawRect(1315,110,170,20,fill=None,border='black')
        drawLabel("Back to Home Page", 1400,120,size=14,bold=True)


def strategy_top_cross_star(app):
    cross_star=True
    day_5_end=app.current_list[-5][4]
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_1_start=app.current_list[-1][1]
    day_1_high=app.current_list[-1][2]
    day_4_change_rate=(day_4_end-day_5_end)/day_4_end
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_inner_change_rate=(day_1_end-day_1_start)/day_1_start
    if day_4_change_rate<0 or day_3_change_rate<0 or day_2_change_rate<0: #ascending trend
        cross_star=False
    if (day_2_end-day_5_end)/day_2_end<0.06: #with some scale of ascending
        cross_star=False
    if day_1_inner_change_rate>0.06*(day_2_change_rate+day_3_change_rate+day_4_change_rate): #cross-star shape
        cross_star=False
    if (day_1_high-max(day_1_end,day_1_start))/day_2_end<0.20*(day_2_change_rate+day_3_change_rate+day_4_change_rate):  #high price
        cross_star=False
    if cross_star==True:
        if app.computer_status==True:
            return 'Sell'
        else:
            return 'Not Holding'

def strategy_bottom_cross_star(app):
    cross_star=True
    day_5_end=app.current_list[-5][4]
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_1_start=app.current_list[-1][1]
    day_1_low=app.current_list[-1][3]
    day_4_change_rate=(day_4_end-day_5_end)/day_4_end
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_inner_change_rate=abs((day_1_end-day_1_start)/day_1_start)
    if day_4_change_rate>0 or day_3_change_rate>0 or day_2_change_rate>0: #ascending trend
        cross_star=False
    if (day_2_end-day_5_end)/day_2_end>-0.06: #with some scale of ascending
        cross_star=False
    if day_1_inner_change_rate>0.06*abs(day_2_change_rate+day_3_change_rate+day_4_change_rate): #cross-star shape
        cross_star=False
    if (day_1_low-max(day_1_end,day_1_start))/day_2_end<0.20*abs(day_2_change_rate+day_3_change_rate+day_4_change_rate):  #high price
        cross_star=False
    if cross_star==True:
        if app.computer_status==True:
            return 'Keep Holding'
        else:
            return 'Buy'
        
def strategy_descending(app):
    descend=True
    negative_count=0
    day_10_end=app.current_list[-10][4]
    day_9_end=app.current_list[-9][4]
    day_8_end=app.current_list[-8][4]
    day_7_end=app.current_list[-7][4]
    day_6_end=app.current_list[-6][4]
    day_5_end=app.current_list[-5][4]
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_10_vol=app.current_list[-10][5]
    day_9_vol=app.current_list[-9][5]
    day_8_vol=app.current_list[-8][5]
    day_7_vol=app.current_list[-7][5]
    day_6_vol=app.current_list[-6][5]
    day_5_vol=app.current_list[-5][5]
    day_4_vol=app.current_list[-4][5]
    day_3_vol=app.current_list[-3][5]
    day_2_vol=app.current_list[-2][5]
    day_1_vol=app.current_list[-1][5]
    day_9_change_rate=(day_9_end-day_10_end)/day_9_end
    day_8_change_rate=(day_8_end-day_9_end)/day_8_end
    day_7_change_rate=(day_7_end-day_8_end)/day_7_end
    day_6_change_rate=(day_6_end-day_7_end)/day_6_end
    day_5_change_rate=(day_5_end-day_6_end)/day_5_end
    day_4_change_rate=(day_4_end-day_5_end)/day_4_end
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_change_rate=(day_1_end-day_2_end)/day_1_end
    change_rate_L=[day_1_change_rate,day_2_change_rate,day_3_change_rate,day_4_change_rate,day_5_change_rate,day_6_change_rate,day_7_change_rate,day_8_change_rate,day_9_change_rate]
    
    if (day_1_end-day_10_end)/day_10_end>-0.12:
        descend=False

    for i in range(0,9):
        if change_rate_L[i]<0:
            negative_count+=1

    if negative_count<5 or negative_count==9:
        descend=False

    vol_aver=(day_10_vol+day_9_vol+day_8_vol+day_7_vol+day_6_vol+day_5_vol+day_4_vol+day_3_vol+day_2_vol+day_1_vol)/10
    if day_1_vol<0.7*vol_aver:
        descend=False

    if day_1_vol>1.3*vol_aver and day_1_change_rate>0.01:
        descend=False

    if descend==True:
        if app.computer_status==False:
            return 'Not Holding'
        else:
            return "Sell"
    
def strategy_ascending(app):
    ascend=True
    positive_count=0
    day_10_end=app.current_list[-10][4]
    day_9_end=app.current_list[-9][4]
    day_8_end=app.current_list[-8][4]
    day_7_end=app.current_list[-7][4]
    day_6_end=app.current_list[-6][4]
    day_5_end=app.current_list[-5][4]
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_10_vol=app.current_list[-10][5]
    day_9_vol=app.current_list[-9][5]
    day_8_vol=app.current_list[-8][5]
    day_7_vol=app.current_list[-7][5]
    day_6_vol=app.current_list[-6][5]
    day_5_vol=app.current_list[-5][5]
    day_4_vol=app.current_list[-4][5]
    day_3_vol=app.current_list[-3][5]
    day_2_vol=app.current_list[-2][5]
    day_1_vol=app.current_list[-1][5]
    day_9_change_rate=(day_9_end-day_10_end)/day_9_end
    day_8_change_rate=(day_8_end-day_9_end)/day_8_end
    day_7_change_rate=(day_7_end-day_8_end)/day_7_end
    day_6_change_rate=(day_6_end-day_7_end)/day_6_end
    day_5_change_rate=(day_5_end-day_6_end)/day_5_end
    day_4_change_rate=(day_4_end-day_5_end)/day_4_end
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_change_rate=(day_1_end-day_2_end)/day_1_end
    change_rate_L=[day_1_change_rate,day_2_change_rate,day_3_change_rate,day_4_change_rate,day_5_change_rate,day_6_change_rate,day_7_change_rate,day_8_change_rate,day_9_change_rate]
    
    if (day_1_end-day_10_end)/day_10_end<0.12:
        ascend=False

    for i in range(0,9):
        if change_rate_L[i]<0:
            positive_count+=1

    if positive_count<5 or positive_count==9:
        ascend=False

    vol_aver=(day_10_vol+day_9_vol+day_8_vol+day_7_vol+day_6_vol+day_5_vol+day_4_vol+day_3_vol+day_2_vol+day_1_vol)/10
    if day_1_vol<0.7*vol_aver:
        ascend=False

    if day_1_vol>1.3*vol_aver and day_1_change_rate<-0.01:
        ascend=False
    
    if ascend==True:
        if app.computer_status==False:
            return 'Buy'
        else:
            return 'Keep Holding'

def strategy_underpass_platform(app):
    penetrating=True
    day_8_end=app.current_list[-8][4]
    day_7_end=app.current_list[-7][4]
    day_6_end=app.current_list[-6][4]
    day_5_end=app.current_list[-5][4]
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_7_change_rate=(day_7_end-day_8_end)/day_7_end
    day_6_change_rate=(day_6_end-day_7_end)/day_6_end
    day_5_change_rate=(day_5_end-day_6_end)/day_5_end
    day_4_change_rate=(day_4_end-day_5_end)/day_4_end
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_change_rate=(day_1_end-day_2_end)/day_1_end
    change_rate_L=[day_2_change_rate,day_3_change_rate,day_4_change_rate,day_5_change_rate,day_6_change_rate,day_7_change_rate]
    day_1_low=app.current_list[-2][3]
    day_2_low=app.current_list[-2][3]
    day_3_low=app.current_list[-3][3]
    day_4_low=app.current_list[-4][3]
    day_5_low=app.current_list[-5][3]
    day_6_low=app.current_list[-6][3]
    day_7_low=app.current_list[-7][3]
    low_price=min(day_2_low,day_3_low,day_4_low,day_5_low,day_6_low,day_7_low)

    if day_1_low>=low_price:
        penetrating=False

    if int(day_7_change_rate)!=0:
        if abs((day_2_change_rate-day_7_change_rate)/day_7_change_rate)>=0.05:
            penetrating=False
    
    if day_1_change_rate>=-0.035:
        penetrating=False

    for i in range(0,6):
        if change_rate_L[i]>0.035:
            penetrating=False
    
    if penetrating==True:
        if app.computer_status==False:
            return 'Not Holding'
        else:
            return "Sell"
        
def strategy_upcrossing_platform(app):
    penetrating=True
    day_8_end=app.current_list[-8][4]
    day_7_end=app.current_list[-7][4]
    day_6_end=app.current_list[-6][4]
    day_5_end=app.current_list[-5][4]
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_7_change_rate=(day_7_end-day_8_end)/day_7_end
    day_6_change_rate=(day_6_end-day_7_end)/day_6_end
    day_5_change_rate=(day_5_end-day_6_end)/day_5_end
    day_4_change_rate=(day_4_end-day_5_end)/day_4_end
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_change_rate=(day_1_end-day_2_end)/day_1_end
    change_rate_L=[day_2_change_rate,day_3_change_rate,day_4_change_rate,day_5_change_rate,day_6_change_rate,day_7_change_rate]
    day_1_high=app.current_list[-2][2]
    day_2_high=app.current_list[-2][2]
    day_3_high=app.current_list[-3][2]
    day_4_high=app.current_list[-4][2]
    day_5_high=app.current_list[-5][2]
    day_6_high=app.current_list[-6][2]
    day_7_high=app.current_list[-7][2]
    high_price=max(day_2_high,day_3_high,day_4_high,day_5_high,day_6_high,day_7_high)

    if day_1_high<=high_price:
        penetrating=False

    if int(day_7_change_rate)!=0:
        if abs((day_2_change_rate-day_7_change_rate)/day_7_change_rate)<=-0.05:
            penetrating=False
    
    if day_1_change_rate<=0.035:
        penetrating=False

    for i in range(0,6):
        if change_rate_L[i]<-0.035:
            penetrating=False
    
    if penetrating==True:
        if app.computer_status==False:
            return 'Buy'
        else:
            return "Keep Holding"
        
def strategy_bouncing_bottom(app):
    bouncing_b=False
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_change_rate=(day_1_end-day_2_end)/day_1_end
    if (day_3_change_rate<-0.01 and day_2_change_rate<-0.01 and day_1_change_rate<-0.01 and (day_1_change_rate+day_2_change_rate+day_3_change_rate)<-0.07):
        bouncing_b=True
    
    if bouncing_b==True:
        if app.computer_status==False:
            return 'Buy'
        else:
            return "Keep Holding"
        
def strategy_bouncing_top(app):
    bouncing_t=False
    day_4_end=app.current_list[-4][4]
    day_3_end=app.current_list[-3][4]
    day_2_end=app.current_list[-2][4]
    day_1_end=app.current_list[-1][4]
    day_3_change_rate=(day_3_end-day_4_end)/day_3_end
    day_2_change_rate=(day_2_end-day_3_end)/day_2_end
    day_1_change_rate=(day_1_end-day_2_end)/day_1_end
    if (day_3_change_rate>0.01 and day_2_change_rate>0.01 and day_1_change_rate>0.01 and (day_1_change_rate+day_2_change_rate+day_3_change_rate)>0.07):
        bouncing_t=True
    
    if bouncing_t==True:
        if app.computer_status==False:
            return 'Not Holding'
        else:
            return "Sell"
        
def drawHPI(app):
    drawRect(0,0,1540,800,fill='blue',opacity=50)
    drawRect(0,0,1540,800,fill='white',opacity=50)
    drawLabel('Instructions for Home Page',800,75,size=50,font='Georgia')
    drawLabel('Please move the mouse inside the dashes box to see the details',800,125,size=20,font='Georgia')
    drawLabel('Example',455,200,size=35,font="Georgia")

    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')

    drawImage(app.homepage_ins,30,250,width=850,height=450,border='black')
    drawRect(155,350,305,320,fill=None,border='white',dashes=True)
    drawRect(505,350,340,320,fill=None,border='white',dashes=True)
    drawRect(787,291,70,26,fill=None,border='white',dashes=True,align='center')

    if app.HPI_1==True:
        drawLabel("Players can choose game mode here",1200,350,size=25,font='Georgia')
        drawLabel("and click to start to game",1200,450,size=25,font='Georgia')
        drawRect(155,350,305,320,fill=None,border='red',dashes=True)
    
    if app.HPI_2==True:
        drawLabel("This is the ranking board for Single Player Mode",1200,300,size=25,font='Georgia')
        drawLabel("Only the top 10 grades are recorded here",1200,400,size=25,font='Georgia')
        drawLabel("Go and start a game to challenge yourself!",1200,500,size=25,font='Georgia')
        drawRect(505,350,340,320,fill=None,border='red',dashes=True)

    if app.HPI_3==True:
        drawLabel("You can access the Instructions and the Settings here",1200,400,size=25,font='Georgia')
        drawRect(787,291,70,26,fill=None,border='red',dashes=True,align='center')

    drawRect(30,250,850,450,fill=None,border='black')
    if app.HomePI_icon_exit==True:
        drawRect(1305,110,190,20,fill=None,border='black')
        drawLabel("Back to Instruction Menu", 1400,120,size=14,bold=True)

def drawSI(app):
    drawRect(0,0,1540,800,fill='blue',opacity=50)
    drawRect(0,0,1540,800,fill='white',opacity=50)
    drawLabel("Instructions for Single Player",800,100,size=50,font='Georgia')

    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')
    drawImage(app.single_ins,385,350,width=700,height=350,align='center')
    drawImage(app.candle,1155,350,width=700,height=350,align='center')
    drawRect(35,175,700,350,fill=None,border='black')
    drawRect(805,175,700,350,fill=None,border='black')
    drawLine(770,150,770,750)

    drawLabel('Welcome to the game! This is a simultion game based on the real past data',385,550,size=18,font="Georgia")
    drawLabel('The game will randomly choose a history of a stock and simulate on it',385,580,size=18,font="Georgia")
    drawLabel('The player need to analyze the past trend and make their decisions',385,610,size=18,font="Georgia")
    drawLabel('There are K-line diagram to the left and informations to the top right for consulting',385,640,size=18,font="Georgia")
    drawLabel('Player can operate with two buttons to the bottom right, there is also an updated total revenue.',385,670,size=18,font="Georgia")
    drawLabel('When the player is not holding the stock, he(she) can Buy or Wait',385,700,size=18,font="Georgia")
    drawLabel('When the player is holding the stock, he(she) can Sell or Hold',385,730,size=18,font="Georgia")
    drawLabel('Go and give a try!',385,760,size=18,font="Georgia")

    drawLabel("This is an introduction to the Candlestick graph and K-line diagram", 1155,550,size=18,font="Georgia")
    drawLabel("If the open price is higher than the close price, the stick is green",1155,580,size=18,font="Georgia")
    drawLabel("If the open price is lower than the close price, the stick is red",1155,610,size=18,font="Georgia")
    drawLabel("The line in the middle points to the highest price and thelowest price",1155,640,size=18,font="Georgia")
    drawLabel("A certain number of candlesticks gather together can form the K-line diagram",1155,670,size=18,font="Georgia")
    drawLabel("K-line Diagram can clearly display the trend of the stock to people",1155,700,size=18,font="Georgia")
    drawLabel("Try to make a trade with the help of the Candlestick graph and K-line diagram!",1155,730,size=18,font="Georgia")

    if app.SingleI_icon_exit==True:
        drawRect(1305,110,190,20,fill=None,border='black')
        drawLabel("Back to Instruction Menu", 1400,120,size=14,bold=True)

def drawDI(app):
    drawRect(0,0,1540,800,fill='blue',opacity=50)
    drawRect(0,0,1540,800,fill='white',opacity=50)
    drawLabel("Instructions for Double Player", 800,100,size=50,font='Georgia')

    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')

    drawImage(app.double_1,385,350,width=700,height=350,align='center')
    drawImage(app.double_2,1155,350,width=700,height=350,align='center')
    drawRect(35,175,700,350,fill=None,border='black')
    drawRect(805,175,700,350,fill=None,border='black')
    drawLine(770,150,770,750)

    drawLabel('This mode needs two players to start a game. They will use the same mouse to operate.',385,550,size=18,font="Georgia")
    drawLabel('Player 1 will use the left operation table and Player 2 will use the right one',385,580,size=18,font="Georgia")
    drawLabel('There are CandleStick graph in the middle and the dashboard with information',385,610,size=18,font="Georgia")
    drawLabel('The two players are competing on the same set of data',385,640,size=18,font="Georgia")
    drawLabel('Player 1 will act first in each day, followed by Player 2',385,670,size=18,font="Georgia")
    drawLabel('After Player 2 finised his decision, the game will automatically jump to the next day.',385,700,size=18,font="Georgia")
    drawLabel('They will make decisions alternatively till the end of the round.',385,730,size=18,font="Georgia")
    
    drawLabel("There is a operation hold for one player if it's not his turn", 1155,550,size=18,font="Georgia")
    drawLabel("If it's the player's turn, there will be a green arrow above his(her) name",1155,580,size=18,font="Georgia")
    drawLabel("If it's not the player's turn, there will be red light above his(her) name",1155,610,size=18,font="Georgia")
    drawLabel("After any player made his decision in his turn, their operation hold will switch",1155,640,size=18,font="Georgia")
    drawLabel("Also, the player can see their status based on the color of operation bottons",1155,670,size=18,font="Georgia")
    drawLabel("Call your friend and enjoy the game!",1155,700,size=18,font="Georgia")
    if app.DoubleI_icon_exit==True:
        drawRect(1305,110,190,20,fill=None,border='black')
        drawLabel("Back to Instruction Menu", 1400,120,size=14,bold=True)

def drawAI_I(app):
    drawRect(0,0,1540,800,fill='blue',opacity=50)
    drawRect(0,0,1540,800,fill='white',opacity=50)
    drawLabel("Instructions for Gaming with AI", 800, 100, size=50, font="Georgia")

    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')
    drawImage(app.AI_1,385,350,width=700,height=350,align='center')
    drawImage(app.AI_2,1155,350,width=700,height=350,align='center')
    drawRect(35,175,700,350,fill=None,border='black')
    drawRect(805,175,700,350,fill=None,border='black')
    drawLine(770,150,770,750)

    drawLabel("First, choose the level of diffifulty of AI.",385,600,size=25,font="Georgia")
    drawLabel("There are three levels: Easy, Medium and Hard.",385,650,size=25,font="Georgia")

    drawLabel("The Gaming set of AI mode is similar to the Two-player mode.",1155,550,size=18,font='Georgia')
    drawLabel("You need to operate with the bottons to the left side to do your trade",1155,580,size=18,font='Georgia')
    drawLabel("On each day, the player will be the first one to make dicision, followed by the AI",1155,610,size=18,font='Georgia')
    drawLabel("The AI will immediately respond and action after you make you choice on each day",1155,640,size=18,font='Georgia')
    drawLabel("Then, the game will jump to the next day automatically and you need not wait.",1155,670,size=18,font='Georgia')
    drawLabel("The process of this mode is alike One-player mode,",1155,700,size=18,font='Georgia')
    drawLabel("the player can do not need to wait for the opponent's decision",1155,730,size=18,font='Georgia')
    drawLabel("Enjoy your game with AI and try to beat the AIs!",1155,760,size=18,font='Georgia')
    if app.AII_icon_exit==True:
        drawRect(1305,110,190,20,fill=None,border='black')
        drawLabel("Back to Instruction Menu", 1400,120,size=14,bold=True)

def drawSet_I(app):
    drawRect(0,0,1540,800,fill='blue',opacity=50)
    drawRect(0,0,1540,800,fill='white',opacity=50)
    drawLabel("Instructions for Modifying the Settings",800,100,size=50,font='Georgia')
    drawLabel("Move the mouse inside the dashed line boxes to see details",800,175,size=30,font='Georgia')
    drawImage(app.exit_url,1400,75,width=60,height=60,align='center')
    drawImage(app.setting_ins,80,250,width=800,height=400,border='black')
    drawLabel("Example", 460,700,size=25,font='Georgia')
    drawRect(80,250,800,400,fill=None,border='black')
    drawRect(480,477,780,30,fill=None,dashes=True,border='black',align='center')
    drawRect(480,555,793,30,fill=None,dashes=True,border='black',align='center')
    drawRect(480,410,260,38,fill=None,dashes=True,border='black',align='center')
    drawRect(480,360,450,30,fill=None,dashes=True,border='black',align='center')
    
    if app.SettingsI_icon_exit==True:
        drawRect(1305,110,190,20,fill=None,border='black')
        drawLabel("Back to Instruction Menu", 1400,120,size=14,bold=True)

    if app.SI_3==True:
        drawRect(480,477,780,30,fill=None,dashes=True,border='red',align='center')
        drawLabel("Drag to customize the duration of the game",1200,300,size=25,font='Georgia')
        drawLabel("This change apply to all the three game modes",1200,350,size=25,font='Georgia')
        drawLabel("You can customize the extension from 20 to 100 days",1200,400,size=25,font='Georgia')

    if app.SI_4==True:
        drawRect(480,555,792,30,fill=None,dashes=True,border='red',align='center')
        drawLabel("Drag to customize the extension of days",1200,300,size=25,font='Georgia')
        drawLabel("to be displayed in the candle stick graph",1200,350,size=25,font='Georgia')
        drawLabel("This change apply to all the three game modes",1200,400,size=25,font='Georgia')
        drawLabel("You can customize the extension from 10 to 50 days",1200,450,size=25,font='Georgia')

    if app.SI_1==True:
        drawRect(480,360,450,30,fill=None,dashes=True,border='red',align='center')
        drawLabel("Click the rightarrow and you will be sent to",1200,420,size=30,font="Georgia")
        drawLabel("the instructions for settings",1200,470,size=30,font="Georgia")
    
    if app.SI_2==True:
        drawRect(480,410,260,38,fill=None,dashes=True,border='red',align='center')
        drawLabel("Click to clear the ranking board",1200,375,size=35,font="Georgia")

def easyAI(app):
    k = random.randint(1,2)
    if app.computer_status==True:
        if k==1:
            app.c_op='Sell'
        elif k==2:
            app.c_op='Keep Holding'
    elif app.computer_status==False:
        if k==1:
            app.c_op='Buy'
        elif k==2:
            app.c_op='Keeping Not Holding'

def mediumAI(app):
    p = random.randint(1,2)
    if p==1:
        k=random.randint(1,2)
        if app.computer_status==True:
            if k==1:
                app.c_op='Sell'
            elif k==2:
                app.c_op='Keep Holding'
        elif app.computer_status==False:
            if k==1:
                app.c_op='Buy'
            elif k==2:
                app.c_op='Keeping Not Holding'
    if p==2:
        if strategy_top_cross_star(app)=='Buy':
            app.c_op='Buy'
        elif strategy_top_cross_star(app)=='Sell':
            app.c_op='Sell'
        elif strategy_top_cross_star(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_top_cross_star(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_bottom_cross_star(app)=='Buy':
            app.c_op='Buy'
        elif strategy_bottom_cross_star(app)=='Sell':
            app.c_op='Sell'
        elif strategy_bottom_cross_star(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_bottom_cross_star(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_descending(app)=='Buy':
            app.c_op='Buy'
        elif strategy_descending(app)=='Sell':
            app.c_op='Sell'
        elif strategy_descending(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_descending(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_ascending(app)=='Buy':
            app.c_op='Buy'
        elif strategy_ascending(app)=='Sell':
            app.c_op='Sell'
        elif strategy_ascending(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_ascending(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_underpass_platform(app)=='Buy':
            app.c_op='Buy'
        elif strategy_underpass_platform(app)=='Sell':
            app.c_op='Sell'
        elif strategy_underpass_platform(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_underpass_platform(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_upcrossing_platform(app)=='Buy':
            app.c_op='Buy'
        elif strategy_upcrossing_platform(app)=='Sell':
            app.c_op='Sell'
        elif strategy_upcrossing_platform(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_upcrossing_platform(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_bouncing_bottom(app)=='Buy':
            app.c_op='Buy'
        elif strategy_bouncing_bottom(app)=='Sell':
            app.c_op='Sell'
        elif strategy_bouncing_bottom(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_bouncing_bottom(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_bouncing_top(app)=='Buy':
            app.c_op='Buy'
        elif strategy_bouncing_top(app)=='Sell':
            app.c_op='Sell'
        elif strategy_bouncing_top(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_bouncing_top(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        
def hardAI(app):
    p = random.randint(1,3)
    if p==1:
        k=random.randint(1,2)
        if app.computer_status==True:
            if k==1:
                app.c_op='Sell'
            elif k==2:
                app.c_op='Keep Holding'
        elif app.computer_status==False:
            if k==1:
                app.c_op='Buy'
            elif k==2:
                app.c_op='Keeping Not Holding'
    else:
        if strategy_top_cross_star(app)=='Buy':
            app.c_op='Buy'
        elif strategy_top_cross_star(app)=='Sell':
            app.c_op='Sell'
        elif strategy_top_cross_star(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_top_cross_star(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_bottom_cross_star(app)=='Buy':
            app.c_op='Buy'
        elif strategy_bottom_cross_star(app)=='Sell':
            app.c_op='Sell'
        elif strategy_bottom_cross_star(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_bottom_cross_star(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_descending(app)=='Buy':
            app.c_op='Buy'
        elif strategy_descending(app)=='Sell':
            app.c_op='Sell'
        elif strategy_descending(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_descending(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_ascending(app)=='Buy':
            app.c_op='Buy'
        elif strategy_ascending(app)=='Sell':
            app.c_op='Sell'
        elif strategy_ascending(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_ascending(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_underpass_platform(app)=='Buy':
            app.c_op='Buy'
        elif strategy_underpass_platform(app)=='Sell':
            app.c_op='Sell'
        elif strategy_underpass_platform(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_underpass_platform(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_upcrossing_platform(app)=='Buy':
            app.c_op='Buy'
        elif strategy_upcrossing_platform(app)=='Sell':
            app.c_op='Sell'
        elif strategy_upcrossing_platform(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_upcrossing_platform(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_bouncing_bottom(app)=='Buy':
            app.c_op='Buy'
        elif strategy_bouncing_bottom(app)=='Sell':
            app.c_op='Sell'
        elif strategy_bouncing_bottom(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_bouncing_bottom(app)=='Not Holding':
            app.c_op='Keep Not Holding'
        elif strategy_bouncing_top(app)=='Buy':
            app.c_op='Buy'
        elif strategy_bouncing_top(app)=='Sell':
            app.c_op='Sell'
        elif strategy_bouncing_top(app)=='Keep Holding':
            app.c_op='Keep Holding'
        elif strategy_bouncing_top(app)=='Not Holding':
            app.c_op='Keep Not Holding'

def AI(app):
    if app.AI_type=='Easy':
        easyAI(app)
    elif app.AI_type=='Medium':
        mediumAI(app)
    elif app.AI_type=='Hard':
        hardAI(app)

def drawAI_Settlement(app):
    drawLabel("End of the round!",800,150,size=80)
    if app.human_revenue>app.computer_revenue:
        drawLabel("Human Player Won!",800,300,size=50,fill='red',bold=True)
    elif app.computer_revenue>app.human_revenue:
        drawLabel(app.AI_type+" AI Won!",800,300,size=50,fill='red',bold=True)
    elif app.computer_revenue==app.human_revenue:
        drawLabel("Tie!",800,300,size=50,fill='red')
    drawLabel("Human Player",510,450,size=35)
    drawLabel(f"Human Player's Revenue: {math.trunc(app.human_revenue*100)/100}%",510,515,size=30)
    drawLabel(app.AI_type+" AI",1020,450,size=35)
    drawLabel(f" {app.AI_type} AI's Revenue: {math.trunc(app.computer_revenue*100)/100}%",1020,515,size=30)
    drawLabel("Return to start page",800,650,size=30,bold=True,font="Georgia")
    drawRect(630,600,340,100,fill=None,border='black')

def main():
    runApp()

main()