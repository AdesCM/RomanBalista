import pygame
import random

# 초기화
pygame.init()


# 1. 게임 스크린

# UI제외 실제 게임화면

screen_width = 640
screen_height = 900

# 게임 실제 스크린 크기

gamescreen_width = 800
gamescreen_height = 900

# 클리어 변수 지정

clear_score = 300
teamkill_over = 20


# 2. 옵션, 변수
title = "Roman Ballista"
FPS = 60
screen = pygame.display.set_mode((gamescreen_width, gamescreen_height))
pygame.display.set_caption(title)

white = (255,255,255)
black = (0,0,0)
yellow = (255,255,0)
purple = (121,100,159)
red = (255,0,0)


# 발사 제어 장치

k = 0
re = 0 # 화살 관련

ture = 0 # 튜토리얼 화살 관련


# 사운드

pygame.mixer.music.load('war_sound.wav')
winner = pygame.mixer.Sound('Khazukan Kazakit Ha!.wav')


# 게임 변수

ammo = 30
score = 0
teamkill = 0
health = 100
fireammo = 5

enemykill = 720

enemy_speed = 1 


# 튜토리얼 변수들

tutoscore_x = 35
tutoscore = 0
tutoammo = 30
tutoteamkill = 0
tutofireammo = 5

# 튜토리얼 스위치용 변수들

ArrowV = True
RopeV = False
FireaV = False

Seol = True

startmenu = False

startdi = False

# 게임루프용 리스트 모음
arrow_list = []
enemy_list = []
enemy2_list = []
enemy3_list = []
supply_list = []
rope_list = []
fire_list = []


# 이동용 변수

left_go = False
right_go = False
space_go = False
he_die1 = False
tuto = False


# 그래픽용

# UI 그래픽
hpon = pygame.image.load("HP.png")
hpoff = pygame.image.load("HPX.png")
defeat = pygame.image.load("roma_defeat.png")
region = pygame.image.load("region_defeat.png")
victory = pygame.image.load("romam_victory.png")
roman = pygame.image.load("roman_win.png")

# 객체 그래픽
enemy1_die = pygame.image.load("enemy1_die.png")
enemy2_die = pygame.image.load("enemy2_die.png")
enemy3_die = pygame.image.load("enemy3_die.png")
supply_die = pygame.image.load("supply_die.png")

# 튜토리얼용 그래픽
space_bar = pygame.image.load("Space.png")
tutorial = pygame.image.load("tutorial.png")
tutorial2 = pygame.image.load("tutorial2.png")
UPkey = pygame.image.load("UP.png")
Rightkey = pygame.image.load("Right.png")
tutoarw = pygame.image.load("Arrow.png")
tutoro = pygame.image.load("rope.png")
tutofire = pygame.image.load("fire.png")
sets = pygame.image.load("tutoreal.png")

arrowV = pygame.image.load("arrowV.png")
ropeV = pygame.image.load("ropeV.png")
fireaV = pygame.image.load("fireaV.png")

madebycm = pygame.image.load("madebycm.png")
diffi = pygame.image.load("diffi.png")

start_menu = pygame.image.load("startmenu.png")
startsi = pygame.image.load("start_gold.png")

symbol = pygame.image.load("symbol.png")

# 게임 승리, 패배, Running 관련

GM = 0
GA = 0
GW = 0
GF = 0



# 3. 게임 내 설정용 클래스 + 함수들

clock = pygame.time.Clock()

class obj:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.speed = 0
        self.hp = 0
        
    def image_load(self, name):
            self.img = pygame.image.load(name)
            self.ox, self.oy = self.img.get_size()

    def draw(self):
        screen.blit(self.img, (self.x, self.y))

# a.x-b.ox <= b.x <= a.x+a.ox
# a.y-b.oy <= b.y <= a.y+a.oy -> 충돌처리

def crash(a, b):
    if (a.x-b.ox <= b.x) and (b.x <= a.x+a.ox):
        if(a.y-b.oy <= b.y) and (b.y <= a.y+a.oy):
            return True
        else:
            return False


def hpbar():
    if(health >= 100):
        screen.blit(hpon,(770,35))
    else:
        screen.blit(hpoff,(770,35))
        
    if(health >= 90):
        screen.blit(hpon,(740,35))
    else:
        screen.blit(hpoff,(740,35))
        
    if(health >= 80):
        screen.blit(hpon,(710,35))
    else:
        screen.blit(hpoff,(710,35))
        
    if(health >= 70):
        screen.blit(hpon,(680,35))
    else:
        screen.blit(hpoff,(680,35))
        
    if(health >= 60):
        screen.blit(hpon,(650,35))
    else:
        screen.blit(hpoff,(650,35))
        
    if(health >= 50):
        screen.blit(hpon,(770,10))
    else:
        screen.blit(hpoff,(770,10))
        
    if(health >= 40):
        screen.blit(hpon,(740,10))
    else:
        screen.blit(hpoff,(740,10))
        
    if(health >= 30):
        screen.blit(hpon,(710,10))
    else:
        screen.blit(hpoff,(710,10))
        
    if(health >= 20):
        screen.blit(hpon,(680,10))
    else:
        screen.blit(hpoff,(680,10))
        
    if(health >= 10):
        screen.blit(hpon,(650,10))
    else:
        screen.blit(hpoff,(650,10))
            
# 배경화면 클래스
background = obj()
background.x = 0
background.y = 0
background.image_load("background.png")

# 발리스타 클래스
ballista = obj()        
ballista.x = round((screen_width) / 2 - 98)
ballista.y = ((screen_height) - 150)
ballista.image_load("ballista_rail.png")
ballista.speed = 8

# 튜토리얼용 화살 클래스
tuarrow = obj()        
tuarrow.x = round((screen_width) / 2 - 7)
tuarrow.y = ((screen_height) - 150)
tuarrow.image_load("Arrow.png")
tuarrow.speed = 15


# 튜토리얼용 병사 클래스
sol = obj()        
sol.x = round((screen_width) / 2 - 7)
sol.y = 10
sol.image_load("enemy1.png")
sol.speed = 0






# Running 전 게임 대기 화면

GM = 0

while GM == 0:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                GM = 1
            if event.key == pygame.K_x:
                if startmenu == False:
                    startmenu = True
                elif startmenu == True:
                    startmenu = False
                    
            if event.key == pygame.K_m:
                if startdi == False:
                    startdi = True
                elif startdi == True:
                    startdi = False

            if event.key == pygame.K_q:
                if startdi == True:
                    enemy_speed = 1
                    clear_score = 300
            if event.key == pygame.K_w:
                if startdi == True:
                    enemy_speed = 1
                    clear_score = 500
            if event.key == pygame.K_e:
                if startdi == True:
                    enemy_speed = 1.2
                    clear_score = 500
                    ammo = 20
                    fireammo = 0
                
                    
    screen.fill(purple)
    screen.blit(startsi, (0,0))
    screen.blit(start_menu,(40,round((screen_height)/2)+50))
    screen.blit(symbol, (round(615/2), 300)) 
#    font = pygame.font.Font("NanumGothicExtraBold.ttf", 25)
 #   text_start = font.render("Plz press SPACE buuton for start".format(score, teamkill), True, yellow)
  #  text_made = font.render("Press x buuton for show creator".format(score, teamkill), True, yellow)
   # text_menu = font.render("Press m buuton for difficulty menu".format(score, teamkill), True, yellow)
    

    if startmenu:
        screen.blit(madebycm,(0,0))

    if startdi:
        screen.blit(diffi,(0,0))

    pygame.display.update()

# Running 전 튜토리얼

GM = 0

while GM == 0:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                GM = 1
            if event.key == pygame.K_SPACE:
                tutoammo -= 1
                tuto = True
                
            if event.key == pygame.K_RIGHT:
                if Seol == True:
                    Seol = False
                    
                elif Seol == False:
                    Seol = True

            
            if event.key == pygame.K_z:
                tuarrow.image_load("Arrow.png")
                ArrowV = True
                RopeV = False
                FireaV = False
                
            if event.key == pygame.K_x:
                tuarrow.image_load("rope.png")
                ArrowV = False
                RopeV = True
                FireaV = False
                
            if event.key == pygame.K_c:
                tuarrow.image_load("fire.png")
                ArrowV = False
                RopeV = False
                FireaV = True
                
                


    background.draw()
    ballista.draw()
    sol.draw()
    screen.blit(enemy1_die,(tutoscore_x,tutoscore_x + 315))
    screen.blit(enemy2_die,(tutoscore_x,tutoscore_x + 385))
    screen.blit(enemy3_die,(tutoscore_x,tutoscore_x + 455))
    screen.blit(supply_die,(tutoscore_x,tutoscore_x + 525))
    screen.blit(space_bar, (380, 610))
    screen.blit(Rightkey, (390, 160))
    screen.blit(UPkey,((round(screen_width/2) - 125),670))
    screen.blit(sets, (10, 750))

    font = pygame.font.Font("NanumGothicExtraBold.ttf", 15)
    text_enemy1 = font.render(" = + 10 score", True, white)
    text_enemy2 = font.render(" = + 20 score", True, white)
    text_enemy3 = font.render(" = + 30 score", True, white)
    text_supply = font.render(" = + 1 teamkill", True, white)
    text_space = font.render(" = -1 ammo & fire arrow!", True, white)
    text_press = font.render("Press the SPACE!", True, red)
    text_press_up = font.render("Start by pressing the UP key.", True, red)
    text_press_right = font.render("Press the Right key!", True, red)
    
    screen.blit(text_enemy1, (tutoscore_x + 40, tutoscore_x + 325))
    screen.blit(text_enemy2, (tutoscore_x + 40, tutoscore_x + 395))
    screen.blit(text_enemy3, (tutoscore_x + 40, tutoscore_x + 465))
    screen.blit(text_supply, (tutoscore_x + 40, tutoscore_x + 535))
    screen.blit(text_space, (462, 615))
    screen.blit(text_press, (370, 580))
    screen.blit(text_press_up, ((round(screen_width/2) - 45),690))
    screen.blit(text_press_right, (460, 180))

    text = font.render("Score : {}".format(tutoscore), True, yellow)
    screen.blit(text, (650, 65))
    
    text_ammo = font.render("Ammo : {}".format(tutoammo), True, yellow)
    screen.blit(text_ammo, (650, 155))
    
    text_teamkill = font.render("TeamKill : {}".format(tutoteamkill), True, yellow)
    screen.blit(text_teamkill, (650, 110))

    text_ammo = font.render("Oilcan : {}".format(tutofireammo), True, yellow)
    screen.blit(text_ammo, (650, 200))

    hpbar()

    tuarrow.draw()


    if tuto:
        if ture == 0 and tutoammo > 0:
            tuarrow.y -= tuarrow.speed
            if tuarrow.y <= 10:
                tuarrow.y = ((screen_height) - 150)
                tuto = False

    if ArrowV:
        screen.blit(arrowV, (10,10))

    if RopeV:
        screen.blit(ropeV, (10,10))

    if FireaV:
        screen.blit(fireaV, (10,10))

    if Seol:
        screen.blit(tutorial,(390, 230))
    else:
        screen.blit(tutorial2,(390, 230))
        
            

        

   
    pygame.display.update()
    
# ArrowV = False
# RopeV = False
# FireaV = False


# 배경음악
pygame.mixer.music.play(-1, 0.0)

# Running

GM = 0

while GM == 0:
    
    # 화면 관련 설정
    clock.tick(FPS)
    
    # 입력 설정
    for event in pygame.event.get():
         if event.type == pygame.QUIT:
             GM = 1

         if event.type == pygame.KEYDOWN:
             if event.key == pygame.K_LEFT:
                 left_go = True
                 
             elif event.key == pygame.K_RIGHT:
                 right_go = True

             elif event.key == pygame.K_SPACE:
                 space_go = True

             elif event.key == pygame.K_z:
                 ballista.image_load("ballista_rail.png")
                 re = 0

             elif event.key == pygame.K_x:
                 ballista.image_load("ballista_rail_rope.png")
                 re = 1
                 
             elif event.key == pygame.K_c:
                 ballista.image_load("ballista_rail_fire.png")
                 re = 2
                 
         elif event.type == pygame.KEYUP:
             if event.key == pygame.K_LEFT:
                 left_go = False
                 
             elif event.key == pygame.K_RIGHT:
                 right_go = False

             elif event.key == pygame.K_SPACE:
                 space_go = False


                 
    # 입력과 시간에 따른 설정(아래 내용들 죄다) 게임 내내 지속됨




    # 발리스타 키보드 이동
    
    if left_go == True:
        ballista.x -= ballista.speed
        if ballista.x <= -95:
            ballista.x = -95
            
    elif right_go == True:
        ballista.x += ballista.speed
        if ballista.x >= (screen_width) - ballista.ox + 93:
            ballista.x = (screen_width) - ballista.ox + 93

            
    # 각종 화살 발사
    
    if space_go == True and k >= 30 and ammo > 0:
        if re == 0:
            ammo -= 1
            arw = obj()
            arw.x = round(ballista.x) + 91
            arw.y = ballista.y
            arw.image_load("Arrow.png")
            arw.speed = 15
            arrow_list.append(arw)
            k = 0
        elif re == 1:
            ammo -= 1
            ro = obj()
            ro.x = round(ballista.x) + 91
            ro.y = ballista.y
            ro.image_load("rope.png")
            ro.speed = 15
            rope_list.append(ro)
            k = 0
        elif re == 2 and fireammo > 0:
            ammo -= 1
            fireammo -= 1
            f = obj()
            f.x = round(ballista.x) + 91
            f.y = ballista.y
            f.image_load("fire.png")
            f.speed = 15
            fire_list.append(f)
            k = 0

    
        

    k += 1

    
    # 각종 화살 삭제 리스트
    
    d_list = []
    for i in range(len(arrow_list)):
        arrow = arrow_list[i]
        arrow.y -= arrow.speed
        if arrow.y <= -arrow.oy:
            d_list.append(i)

    for d in d_list:
        del arrow_list[d]


    rd_list = []
    for i in range(len(rope_list)):
        rope = rope_list[i]
        rope.y -= rope.speed
        if rope.y <= -rope.oy:
            rd_list.append(i)

    for rd in rd_list:
        del rope_list[rd]


    fd_list = []
    for i in range(len(fire_list)):
        fire = fire_list[i]
        fire.y -= fire.speed
        if fire.y <= -fire.oy:
            fd_list.append(i)

    for fd in fd_list:
        del fire_list[fd]

        
    # 병사 생성

    if random.random() > 0.99:
        ene = obj()
        ene.image_load("enemy1.png")
        ene.x = random.randrange(0, screen_width - ene.ox)
        ene.y = 10
        ene.speed = enemy_speed
        enemy_list.append(ene)

    # 병사 삭제 리스트 
    
    d2_list = []


    # 병사 삭제 관련
    
    for i in range(len(enemy_list)):
        enemy = enemy_list[i]
        enemy.y += enemy.speed
        if enemy.y >= enemykill :
            d2_list.append(i)
            health -= 5

    for d2 in d2_list:
        del enemy_list[d2]

    # 부대장 생성

    if random.random() > 0.995:
        ene2 = obj()
        ene2.image_load("enemy2.png")
        ene2.x = random.randrange(0, screen_width - ene2.ox)
        ene2.y = 10
        ene2.speed = enemy_speed
        ene2.hp = 2
        enemy2_list.append(ene2)
        
        

        

    # 부대장 삭제 리스트

    d3_list = []


    # 부대장 삭제 관련

    for i in range(len(enemy2_list)):
        enemy2 = enemy2_list[i]
        enemy2.y += enemy2.speed
        if enemy2.y >= enemykill :
            d3_list.append(i)
            health -= 10

    for d3 in d3_list:
        del enemy2_list[d3]

    # 대장 생성

    if random.random() > 0.995:
        ene3 = obj()
        ene3.image_load("enemy3.png")
        ene3.x = random.randrange(0, screen_width - ene3.ox)
        ene3.y = 10
        ene3.speed = enemy_speed
        ene3.hp = 3
        enemy3_list.append(ene3)

        

    # 대장 삭제 리스트

    d4_list = []


    # 대장 삭제 관련

    for i in range(len(enemy3_list)):
        enemy3 = enemy3_list[i]
        enemy3.y += enemy3.speed
        if enemy3.y >= enemykill :
            d4_list.append(i)
            health -= 20

    for d4 in d4_list:
        del enemy3_list[d4]




    # 보급병 생성

    if random.random() > 0.995:
        sup = obj()
        sup.image_load("supply.png")
        sup.x = random.randrange(0, screen_width - sup.ox)
        sup.y = 10
        sup.speed = 1
        supply_list.append(sup)
        

    # 보급병 삭제 리스트

    d5_list = []


    # 보급병 삭제 관련

    for i in range(len(supply_list)):
        supply = supply_list[i]
        supply.y += supply.speed
        if supply.y >= enemykill :
            fireammo += 1
            d5_list.append(i)

    for d5 in d5_list:
        del supply_list[d5]
        ammo += 5



    # 충돌 처리 [병사 <-> 화살]

    da_list = []
    de1_list = []
    for i in range(len(arrow_list)):
        for j in range(len(enemy_list)):
            arrow = arrow_list[i]
            enemy = enemy_list[j]
            if crash(arrow, enemy) == True:
                da_list.append(i)
                de1_list.append(j)
                         
    da_list = list(set(da_list))
    de1_list = list(set(de1_list))

    try:
        for da in da_list:
            del arrow_list[da]
        for de1 in de1_list:
            del enemy_list[de1]
            score += 10
    except:
        pass




    # 충돌 처리 [부대장 <-> 화살]

    da2_list = []
    de2_list = []
    for i in range(len(arrow_list)):
        for j in range(len(enemy2_list)):
            arrow = arrow_list[i]
            enemy2 = enemy2_list[j]
            
            if crash(arrow, enemy2) == True:
                enemy2.hp -= 1
                da2_list.append(i)
                if enemy2.hp == 0:
                    de2_list.append(j)
                    
    da2_list = list(set(da2_list))
    de2_list = list(set(de2_list))

    try:
        for da2 in da2_list:
            del arrow_list[da2]
        for de2 in de2_list:
            del enemy2_list[de2]
            score += 20
    except:
        pass





    # 충돌 처리 [대장 <-> 화살]
        
    da3_list = []
    de3_list = []
    for i in range(len(arrow_list)):
        for j in range(len(enemy3_list)):
            arrow = arrow_list[i]
            enemy3 = enemy3_list[j]
            if crash(arrow, enemy3) == True:
                enemy3.hp -= 1
                da3_list.append(i)
                if enemy3.hp == 0:
                    de3_list.append(j)
                    
    da3_list = list(set(da3_list))
    de3_list = list(set(de3_list))

    try:
        for da3 in da3_list:
            del arrow_list[da3]
        for de3 in de3_list:
            del enemy3_list[de3]
            score += 30
    except:
        pass



    # 충돌 처리 [보급병 <-> 화살]
        
    da4_list = []
    de4_list = []
    for i in range(len(arrow_list)):
        for j in range(len(supply_list)):
            arrow = arrow_list[i]
            supply = supply_list[j]
            if crash(arrow, supply) == True:
                da4_list.append(i)
                de4_list.append(j)
    da4_list = list(set(da4_list))
    de4_list = list(set(de4_list))

    try:
        for da4 in da4_list:
            del arrow_list[da4]
        for de4 in de4_list:
            del supply_list[de4]
            teamkill += 1
    except:
        pass



    # 충돌 처리 [보급병 <-> 로프]
        
    dr_list = []
    dsu_list = []
    for i in range(len(rope_list)):
        for j in range(len(supply_list)):
            rope = rope_list[i]
            supply = supply_list[j]
            if crash(rope, supply) == True:
                dr_list.append(i)
                dsu_list.append(j)
    dr_list = list(set(dr_list))
    dsu_list = list(set(dsu_list))

    try:
        for dr in dr_list:
            del rope_list[dr]
        for dsu in dsu_list:
            del supply_list[dsu]
            ammo += 5
    except:
        pass


    # 충돌 처리 [병사 <-> 로프]
        
    dr2_list = []
    for i in range(len(rope_list)):
        for j in range(len(enemy_list)):
            rope = rope_list[i]
            enemy = enemy_list[j]
            if crash(rope, enemy) == True:
                dr2_list.append(i)
    dr2_list = list(set(dr2_list))

    try:
        for dr2 in dr2_list:
            del rope_list[dr2]
            
    except:
        pass

    # 충돌 처리 [부대장 <-> 로프]
        
    dr3_list = []
    for i in range(len(rope_list)):
        for j in range(len(enemy2_list)):
            rope = rope_list[i]
            enemy2 = enemy2_list[j]
            if crash(rope, enemy2) == True:
                dr3_list.append(i)
    dr3_list = list(set(dr3_list))

    try:
        for dr33 in dr3_list:
            del rope_list[dr3]
            
    except:
        pass

    

    # 충돌 처리 [대장 <-> 로프]
        
    dr4_list = []
    for i in range(len(rope_list)):
        for j in range(len(enemy3_list)):
            rope = rope_list[i]
            enemy3 = enemy3_list[j]
            if crash(rope, enemy3) == True:
                dr4_list.append(i)
    dr4_list = list(set(dr4_list))

    try:
        for dr4 in dr4_list:
            del rope_list[dr4]
            
    except:
        pass





    # 충돌 처리 [병사 <-> 불화살]

    dfa_list = []
    dfe1_list = []
    for i in range(len(fire_list)):
        for j in range(len(enemy_list)):
            fire = fire_list[i]
            enemy = enemy_list[j]
            if crash(fire, enemy) == True:
                dfa_list.append(i)
                dfe1_list.append(j)
                         
    dfa_list = list(set(dfa_list))
    dfe1_list = list(set(dfe1_list))

    try:
        for dfa in dfa_list:
            del fire_list[dfa]
        for dfe1 in dfe1_list:
            del enemy_list[dfe1]
            score += 10
    except:
        pass



    # 충돌 처리 [부대장 <-> 불화살]

    dfa2_list = []
    dfe2_list = []
    for i in range(len(fire_list)):
        for j in range(len(enemy2_list)):
            fire = fire_list[i]
            enemy2 = enemy2_list[j]
            if crash(fire, enemy2) == True:
                dfa2_list.append(i)
                dfe2_list.append(j)
                         
    dfa2_list = list(set(dfa2_list))
    dfe2_list = list(set(dfe2_list))

    try:
        for dfa2 in dfa2_list:
            del fire_list[dfa2]
        for dfe2 in dfe2_list:
            del enemy2_list[dfe2]
            score += 20
    except:
        pass

    # 충돌 처리 [대장 <-> 불화살]

    dfa3_list = []
    dfe3_list = []
    for i in range(len(fire_list)):
        for j in range(len(enemy3_list)):
            fire = fire_list[i]
            enemy3 = enemy3_list[j]
            if crash(fire, enemy3) == True:
                dfa3_list.append(i)
                dfe3_list.append(j)
                         
    dfa3_list = list(set(dfa3_list))
    dfe3_list = list(set(dfe3_list))

    try:
        for dfa3 in dfa3_list:
            del fire_list[dfa3]
        for dfe3 in dfe3_list:
            del enemy3_list[dfe3]
            score += 30
    except:
        pass

    # 충돌 처리 [보급병 <-> 불화살]

    dfa4_list = []
    dfe4_list = []
    for i in range(len(fire_list)):
        for j in range(len(supply_list)):
            fire = fire_list[i]
            supply = supply_list[j]
            if crash(fire, supply) == True:
                dfa4_list.append(i)
                dfe4_list.append(j)
                         
    dfa4_list = list(set(dfa4_list))
    dfe4_list = list(set(dfe4_list))

    try:
        for dfa4 in dfa4_list:
            del fire_list[dfa4]
        for dfe4 in dfe4_list:
            del supply_list[dfe4]
            teamkill += 1
    except:
        pass





    if he_die1 == True:
        screen.blit(enemy1_die,(enemy.x,enemy.y))





    # 게임 오버 조건

    if(health <= 0):
        GM = 1
        GF = 1
        
    if(teamkill >= teamkill_over):
        GM = 1
        GF = 1
        
    # 게임 클리어 조건

    if(score >= clear_score):
        GM = 1
        GW = 1

    # 화면 그리기

    background.draw()
    ballista.draw()
    
    for arrow in arrow_list:
        arrow.draw()

    for rope in rope_list:
        rope.draw()

    for fire in fire_list:
        fire.draw()
        
    for enemy in enemy_list:
        enemy.draw()

    for enemy2 in enemy2_list:
        enemy2.draw()

    for enemy3 in enemy3_list:
        enemy3.draw()
        
    for supply in supply_list:
        supply.draw()


    # 게임 내 텍스트 그리기


    font = pygame.font.Font("NanumGothicExtraBold.ttf", 20)
    
    text = font.render("Score : {}".format(score), True, yellow)
    screen.blit(text, (650, 65))
 
    text_teamkill = font.render("TeamKill : {}".format(teamkill), True, yellow)
    screen.blit(text_teamkill, (650, 110))

    text_ammo = font.render("Ammo : {}".format(ammo), True, yellow)
    screen.blit(text_ammo, (650, 155))

    text_ammo = font.render("Oilcan : {}".format(fireammo), True, yellow)
    screen.blit(text_ammo, (650, 200))


    # HP창

    hpbar()

    # 화면 업데이트

    pygame.display.update()


# 게임 종료

pygame.mixer.music.stop()

# 클리어 화면

while GW == 1:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
             GW = 0

             
    pygame.mixer.music.stop()
    screen.blit(victory,(15, 220))
    screen.blit(roman, (15,120))
    winner.play()

    
    pygame.display.update()



while GF == 1:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
             GF = 0

    screen.blit(defeat,(15, 220))
    screen.blit(region, (15,120))

    
    pygame.display.update()
    

pygame.quit()



