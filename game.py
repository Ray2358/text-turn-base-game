import random

main_character = {'hp':20,'attack':10,'speed':10,'stamina':20}
enemy = {'Goblin':{'hp':10,'attack':3,'speed':13,'stamina':10},
'Golden Goblin':{'hp':50,'attack':0,'speed':5,'stamina':0},
'Goblin Warrior':{'hp':15,'attack':10,'speed':9,'stamina':7},
'Orc':{'hp':25,'attack':15,'speed':2,'stamina':2},
'Goblin Champion':{'hp':40,'attack':8,'speed':8,'stamina':8},
'Ghoul':{'hp':25,'attack':9,'speed':20,'stamina':10},
'Skeleton':{'hp':20,'attack':12,'speed':14,'stamina':12},
'Dullahan':{'hp':45,'attack':14,'speed':18,'stamina':14},
'Death Knight':{'hp':140,'attack':10,'speed':10,'stamina':20},
'Unknown':{'hp':1000,'attack':1000,'speed':1000,'stamina':1000}
}
main_character_status = []
enemy_status = []
bullet_max=10
bullet=bullet_max
turn_count=1
level=1
experience=0
stage=1
#main character skillset
def double_shot(main_character_status):
    global bullet
    if bullet>=2 and main_character_status[3]>=10:
        bullet-=2
        main_character_status[3]-=10
        return main_character_status[1]/2,main_character_status[1]/2
    else:
        print('Action failed!')
        return (0,)
def focus(main_character_status):
    if main_character_status[3]>=7:
        main_character_status[3]-=7
        main_character_status[1]*=1.3
        main_character_status[2]*=1.3
        return (0,)
    else:
        print('Action failed!')
        return (0,)
def reload(main_character_status):
    global bullet
    global bullet_max
    bullet=bullet_max
    return (0,)
def execute(main_character_status):
    global bullet
    if bullet>0 and main_character_status[3]>=0:
        dam = main_character_status[1]*(1+0.05*(bullet+main_character_status[3]))
        bullet=0
        main_character_status[3]=0
        return (dam,)
    else:
        print('Action failed!')
        return (0,)

#Goblin skillset
def stab(status):
    if status[3]>=3:
        status[3]-=3
        return (status[1],)
    else:
        print('Action failed!')
        return (0,)
def swift_attack(status):
    if status[3]>=7:
        status[3]-=7
        status[2]*=1.3
        return (status[1]/2,)
    else:
        print('Action failed!')
        return (0,)
def herb(status):
    if status[3]>=10:
        status[3]-=10
        status[0]+=10
        return(0,)
    else:
        print('Action failed!')
        return (0,)
def headbutt(status):
    if status[3]>=10:
        status[3]-=10
        return((status[1]+status[2])/2,)
    else:
        print('Action failed!')
        return (0,)

#Goblin Warrior skillset
def strike(status):
    if status[3]>=2:
        status[3]-=2
        return (status[1],)
    else:
        print('Action failed!')
        return (0,)
def double_kick(status):
    if status[3]>=7:
        status[3]-=7
        return(status[1]*0.6,status[1]*0.6)
    else:
        print('Action failed!')
        return (0,)
def war_cry(status):
    if status[3]>=9:
        status[3]-=9
        status[1]*=1.3**2
        return (0,)
    else:
        print('Action failed!')
        return (0,)
def desperate_blow(status):
    if status[3]>=13:
        status[3]-=13
        status[0]-=max(3,status[0]*0.2)
        return(status[1]*2,)
    else:
        print('Action failed!')
        return (0,)

#Orc skillset
def smash(status):
    return(status[1]*0.8,)
def rage(status):
    status[1]*=1.3
    return(0,)
def life_shift(status):
    status[0]+=10
    status[1]/=1.3
    return(0,)
def mana_smash(status):
    if status[3]>=30:
        status[3]-=30
        return(status[1]*2,)
    else:
        print('Action failed!')
        return (0,)

#Goblin Champion skillset
def jab(status):
    if status[3]>=1:
        status[3]-=1
        return(status[1]*0.9,)
    else:
        print('Action failed!')
        return (0,)
def finisher(status):
    if status[3]>=6:
        status[3]-=6
        target=main_character_status if status == enemy_status else enemy_status
        if target==main_character_status:
            return(status[1]*(2 if target[0]<=main_character['hp']/2 else 0.6),)
        else:
            return(status[1]*(2 if target[0]<=enemy[current_enemy]['hp']/2 else 0.6),)
    else:
        print('Action failed!')
        return(0,)
def laurel_blessing(status):
    if status[3]>=15:
        status[3]-=15
        status[0]*=1.3
        status[1]*=1.3
        status[2]*=1.3
        status[3]*=1.3
    else:
        print('Action failed!')
    return(0,)
def rush(status):
    if status[3]>=10:
        status[3]-=10
        status[1]*=1.3
        return(status[1]*0.2,status[1]*0.2*1.1,status[1]*0.2*1.21,status[1]*0.2*1.331,status[1]*0.2*1.4641)
    else:
        print('Action failed!')
        return(0,)

#ghoul skillset
def claw(status):
    if status[3]>=2:
        status[3]-=2
        status[0]+=1
        return(status[1],)
    else:
        print('Action failed!')
        return(0,)
def life_bite(status):
    if status[3]>=7:
        status[3]-=7
        status[0]+=8
        return(status[1]*1.2,)
    else:
        print('Action failed!')
        return(0,)
def frenzy(status):
    if status[3]>=10:
        status[3]-=10
        status[0]+=random.randrange(0,6)
        return(status[1]*0.5,status[1]*0.5,status[1]*0.5)
    else:
        print('Action failed!')
        return(0,)
def devour(status):
    if status[3]>=12:
        status[3]-=12
        status[0]+=17
    else:
        print('Action failed!')
    return(0,)

#skeleton skillset
def bone_throw(status):
    if status[3]>=2:
        status[3]-=2
        status[0]-=1
        return(status[1]*1.1,)
    else:
        print('Action failed!')
        return(0,)
def bone_spear(status):
    if status[3]>=8:
        status[3]-=8
        status[0]-=3
        return(status[1]*1.6,)
    else:
        print('Action failed!')
        return(0,)
def sharpen(status):
    if status[3]>=6:
        status[3]-=6
        status[0]-=3
        status[1]*=1.69
    else:
        print('Action failed')
    return(0,)
def reassemble(status):
    target=main_character_status if status == enemy_status else enemy_status
    if status[3]>=7 and status[0]<=(main_character['hp']/2 if target==enemy_status else enemy['Skeleton']['hp']/2):
        status[3]-=7
        status[0]+=17
    else:
        print('Action failed!')
    return(0,)

#dullahan skillset
def cleave(status):
    if status[3]>=3:
        status[3]-=3
        return(status[1]*1.1,)
    else:
        print('Action failed!')
        return(0,)
def gallop(status):
    if status[3]>=8:
        status[3]-=8
        return((status[1]+status[2])/2,)
    else:
        print('Action failed!')
        return(0,)
def soul_absorbing(status):
    if status[3]>=5:
        status[3]-=5
        status[0]+=status[1]*3/4
        return(status[1]*3/4,)
    else:
        print('Action failed!')
        return(0,)
def behead(status):
    if status[3]>=14:
        status[3]-=14
        target=main_character_status if status == enemy_status else enemy_status
        if target==main_character_status:
            return(status[1]*(2.5 if target[0]<=main_character['hp']/2 else 1),)
        else:
            return(status[1]*(2.5 if target[0]<=enemy[current_enemy]['hp']/2 else 1),)
    else:
        print('Action failed!')
        return(0,)
    
#death knight skillset
def dark_slash(status):
    if status[3]>=3:
        status[3]-=3
        return(status[1]*1.1,)
    else:
        print('Action failed!')
        return(0,)
def soul_drain(status):
    if status[3]>=9:
        status[3]-=9
        status[0]+=17
        return(status[1],)
    else:
        print('Action failed!')
        return(0,)
def dread_aura(status):
    if status[3]>=12:
        status[3]-=12
        status[1]*=1.69
        status[2]*=1.3
    else:
        print('Action failed!')
    return(0,)
def doom(status):
    if status[3]>=23:
        status[3]-=23
        return(status[1]*2.2,)
    else:
        print('Action failed!')
        return(0,)

#??? skillset
def unknown(status):
    return(status[1],)


def sun_spear(status):
    global turn
    coefficient=[1,2.2,1,0.5]
    if status[3]>=10:
        status[3]-=10
        return(status[1]*coefficient[turn_count%4-1],)
    else:
        print('Action failed!')
        return(0,)


skill_name=['Double Shot','Focus','Reload','Execute']
skillset=[double_shot,focus,reload,execute]
enemy_skill_name_dic={'Goblin':['Stab','Swift Attack','Herb','Headbutt'],'Goblin Warrior':['Strike','Double Kick','War Cry','Desperate Blow'],'Orc':['Smash','Rage','Life Shift','Mana Smash'],'Goblin Champion':['Jab','Finisher','Laurel Blessing','Rush'],'Ghoul':['Claw','Life Bite','Frenzy','Devour'],'Skeleton':['Bone Throw','Bone Spear','Sharpen','Reassemble'],'Dullahan':['Cleave','Gallop','Soul Absorbing','Behead'],'Death Knight':['Dark Slash','Soul Drain','Dread Aura','Doom'],'Unknown':['Unknown','Unknown','Unknown','Unknown']}
enemy_skillset_dic={'Goblin':[stab,swift_attack,herb,headbutt],'Goblin Warrior':[strike,double_kick,war_cry,desperate_blow],'Orc':[smash,rage,life_shift,mana_smash],'Goblin Champion':[jab,finisher,laurel_blessing,rush],'Ghoul':[claw,life_bite,frenzy,devour],'Skeleton':[bone_throw,bone_spear,sharpen,reassemble],'Dullahan':[cleave,gallop,soul_absorbing,behead],'Death Knight':[dark_slash,soul_drain,dread_aura,doom],'Unknown':[unknown,unknown,unknown,unknown]}
enemy_skill_info={'Goblin':{'Stab':[3,1,0,0,0],'Swift Attack':[7,0.5,0,1,0],'Herb':[10,0,10,0,0],'Headbutt':[10,'average of attack and speed',0,0,0]}
,'Goblin Warrior':{'Strike':[2,1,0,0,0],'Double Kick':[7,1.2,0,0,0],'War Cry':[9,0,0,2,0],'Desperate Blow':[13,2,0,0,1]},
'Orc':{'Smash':[0,0.8,0,0,0],'Rage':[0,0,0,1,0],'Life Shift':[0,0,12,0,1],'Mana Smash':[30,2,0,0,0]},
'Goblin Champion':{'Jab':[1,0.9,0,0,0],'Finisher':[6,1.4,0,0,0],'Laurel Blessing':[15,0,0,4,0],'Rush':[10,1.2,0,1,0]},
'Ghoul':{'Claw':[2,1,1,0,0],'Life Bite':[7,1.2,8,0,0],'Frenzy':[10,1.5,3.5,0,0],'Devour':[12,0,17,0,0]},
'Skeleton':{'Bone Throw':[2,1.1,-1,0,0],'Bone Spear':[8,1.6,-3,0,0],'Sharpen':[6,0,0,2,0],'Reassemble':[7,'half hp',17,0,0]},
'Dullahan':{'Cleave':[3,1.1,0,0,0],'Gallop':[8,'average of attack and speed',0,0,0],'Soul Absorbing':[5,0.75,11,0,0],'Behead':[14,1.75,0,0,0]},
'Death Knight':{'Dark Slash':[3,1.1,0,0,0],'Soul Drain':[9,1,17,0,0],'Dread Aura':[12,0,0,3,0],'Doom':[23,2.2,0,0,0]},
'Unknown':{'Unknown':[0,1,0,0,0]}}
#[stamina,damage multiplier,heal,buff,debuff](expected value)
enemy_skill_name=[]
enemy_skillset=[]
def battle(enemy_name):
    global bullet,stage,battle_continue
    global turn_count,current_enemy
    current_enemy=enemy_name
    for v in main_character:
        main_character_status.append(main_character[v])
    for v in enemy[enemy_name]:
        enemy_status.append((1+0.05*(stage%10-1))*enemy[enemy_name][v])
    print(f'Stage {stage}')
    print(f'You encountered {enemy_name}!')
    if enemy_name=='Goblin Champion':
        print(f'{enemy_name} has the Laurel Blessing. All of its stats increased!')
        enemy_status[0]*=1.3
        enemy_status[1]*=1.3
        enemy_status[2]*=1.3
        enemy_status[3]*=1.3
    elif enemy_name=='Death Knight':
        print(f'{enemy_name} is trying to materialize. It gets stronger every turn!')
    elif enemy_name=='Unknown':
        print(f'???: You are not allowed to go further.')
    while True:
        print()
        print(f'Turn {turn_count}')
        turn(enemy_name)
        main_character_status[3]+=5
        enemy_status[3]+=5
        if enemy_name=='Death Knight':
            enemy_status[1]*=1.1
            enemy_status[2]*=1.1
        if main_character_status[0]<=0:
            print('You died.')
            main_character_status.clear()
            enemy_status.clear()
            turn_count=1
            battle_continue=False
            break
        elif enemy_status[0]<=0 and enemy_status[0]!=-3.141592:
            print('Victory!')
            main_character_status.clear()
            enemy_status.clear()
            turn_count=1
            victory(enemy_name)
            stage+=1
            break
        elif enemy_status[0]<=0 and enemy_status[0]==-3.141592:
            main_character_status.clear()
            enemy_status.clear()
            turn_count=1
            stage+=1
            break
def event():
    global stage,battle_continue
    print(f'Stage {stage}')
    chance=random.randrange(1,100)
    if chance<=15:
        print('You arrive at a strange place.\nmysterious power fills your body.')
        main_character['hp']+=2
        print('Your HP increased.')
    elif chance<=30:
        print('You arrive at a strange place.\nmysterious power fills your body.')
        main_character['attack']+=2
        print('Your attack increased.')
    elif chance<=45:
        print('You arrive at a strange place.\nmysterious power fills your body.')
        main_character['speed']+=2
        print('Your speed increased.')
    elif chance<=60:
        print('You arrive at a strange place.\nmysterious power fills your body.')
        main_character['stamina']+=2
        print('Your stamina increased.')
    elif chance<=80:
        print('You arrive at a strange place. You see a suspicious stone.')
        response = input('Touch the stone?(y/n)')
        if response =='y':
            main_character['hp']-=random.randint(1,6)
            main_character['attack']+=random.randint(1,6)
            if main_character['hp']<=0:
                print('You died.')
                battle_continue=False
    else:
        print('A mysterious voice echoes.')
        response=input('???:Will you try my quiz?(y/n)')
        if response=='y':
            response = input('???:Who is the lord of the noon sun that battles a giant serpent every day?')
            if response=='Ra':
                print('???:Correct! I shall reward you.')
                main_character['hp']+=2
                main_character['attack']+=2
                main_character['speed']+=2
                main_character['stamina']+=2
                response=input('Learn the Sun Spear?(y/n)')
                if response=='y':
                    choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                    if choice in ('1','2','3','4'):
                        skill_name[int(choice)-1]='Sun Spear'
                        skillset[int(choice)-1]=sun_spear
            else:
                print('???:What a pity. I will wait until we meet again.')
        elif response=='n':
            print('???:Very well. I look forward to your journey.')
            main_character['hp']+=1
            main_character['attack']+=1
            main_character['speed']+=1
            main_character['stamina']+=1
    stage+=1

def turn(enemy_name):
    global turn_count
    if main_character_status[2]>=enemy_status[2]:
        my_turn(enemy_name)
        if main_character_status[0]>0 and enemy_status[0]>0:
            enemy_turn(enemy_name)
    else:
        enemy_turn(enemy_name)
        if main_character_status[0]>0 and enemy_status[0]>0:
            my_turn(enemy_name)
    turn_count+=1

def my_turn(enemy_name):
    print(f'My status: {[round(v,2) for v in main_character_status]} Bullets: {bullet}')
    skill=input(f'Choose an attack skill.\n{skill_name}(1/2/3/4)')
    if skill=='1':
        damage = skillset[0](main_character_status)
        for v in damage:
            enemy_status[0]-= float(v)
            print(f'Enemy HP left : {round(enemy_status[0]/(enemy[enemy_name]["hp"]*(1+0.05*(stage%10-1)))*100,4)}%')
    if skill=='2':
        damage = skillset[1](main_character_status)
        for v in damage:
            enemy_status[0]-= float(v)
            print(f'Enemy HP left : {round(enemy_status[0]/(enemy[enemy_name]["hp"]*(1+0.05*(stage%10-1)))*100,4)}%')
    if skill=='3':
        damage = skillset[2](main_character_status)
        for v in damage:
            enemy_status[0]-= float(v)
            print(f'Enemy HP left : {round(enemy_status[0]/(enemy[enemy_name]["hp"]*(1+0.05*(stage%10-1)))*100,4)}%')
    if skill=='4':
        damage = skillset[3](main_character_status)
        for v in damage:
            enemy_status[0]-= float(v)
            print(f'Enemy HP left : {round(enemy_status[0]/(enemy[enemy_name]["hp"]*(1+0.05*(stage%10-1)))*100,4)}%')
    print(f'My status: {[round(v,2) for v in main_character_status]} Bullets : {bullet}')

def enemy_turn(enemy_name):
    skill_point=[random.randrange(-25,25),random.randrange(-25,25),random.randrange(-25,25),random.randrange(-25,25)] 
    # -1000 if not enough stamina, +70 if it can kill, otherwise add damage; add 50 for healing if HP is 50% or less; for stat moves, add attack*1.5 if HP is 50% or more
    if enemy_name=='Goblin':
        enemy_skill_name=enemy_skill_name_dic['Goblin']
        enemy_skillset=enemy_skillset_dic['Goblin']
    elif enemy_name=='Goblin Warrior':
        enemy_skill_name=enemy_skill_name_dic['Goblin Warrior']
        enemy_skillset=enemy_skillset_dic['Goblin Warrior']
    elif enemy_name=='Orc':
        enemy_skill_name=enemy_skill_name_dic['Orc']
        enemy_skillset=enemy_skillset_dic['Orc']
    elif enemy_name=='Goblin Champion':
        enemy_skill_name=enemy_skill_name_dic['Goblin Champion']
        enemy_skillset=enemy_skillset_dic['Goblin Champion']
    elif enemy_name=='Ghoul':
        enemy_skill_name=enemy_skill_name_dic['Ghoul']
        enemy_skillset=enemy_skillset_dic['Ghoul']
    elif enemy_name=='Skeleton':
        enemy_skill_name=enemy_skill_name_dic['Skeleton']
        enemy_skillset=enemy_skillset_dic['Skeleton']
    elif enemy_name=='Dullahan':
        enemy_skill_name=enemy_skill_name_dic['Dullahan']
        enemy_skillset=enemy_skillset_dic['Dullahan']
    elif enemy_name=='Death Knight':
        enemy_skill_name=enemy_skill_name_dic['Death Knight']
        enemy_skillset=enemy_skillset_dic['Death Knight']
    elif enemy_name=='Unknown':
        enemy_skill_name=enemy_skill_name_dic['Unknown']
        enemy_skillset=enemy_skillset_dic['Unknown']
    if enemy_name!='Golden Goblin':
        for i,v in enumerate(enemy_skill_name):
                if enemy_skill_info[enemy_name][v][0]>enemy_status[3]:
                    skill_point[i]-=1000
                if type(enemy_skill_info[enemy_name][v][1])!=str:
                    if enemy_skill_info[enemy_name][v][1]*enemy_status[1]>=main_character_status[0]:
                        skill_point[i]+=70
                    else:
                        skill_point[i]+=enemy_skill_info[enemy_name][v][1]*enemy_status[1]
                elif enemy_skill_info[enemy_name][v][1]=='average of attack and speed':
                    if (enemy_status[1]+enemy_status[2])/2>=main_character_status[0]:
                        skill_point[i]+=70
                    else:
                        skill_point[i]+=(enemy_status[1]+enemy_status[2])/2
                elif enemy_skill_info[enemy_name][v][1]=='half hp':
                    if enemy_status[0]>enemy[enemy_name]['hp']/2:
                        skill_point[i]-=1000
                if enemy_skill_info[enemy_name][v][2]!=0:
                    if enemy_status[0]<=enemy[enemy_name]['hp']/2 and enemy_skill_info[enemy_name][v][2]>main_character_status[1]:
                        skill_point[i]+=2*enemy_skill_info[enemy_name][v][2]
                if enemy_skill_info[enemy_name][v][3]!=0:
                    if enemy_status[0]>=enemy[enemy_name]['hp']/2:
                        skill_point[i]+=enemy_status[1]*1.5*enemy_skill_info[enemy_name][v][3]
                if enemy_skill_info[enemy_name][v][4]!=0:
                    skill_point[i]-=enemy_status[1]*0.8*enemy_skill_info[enemy_name][v][4]    
        print(f'{enemy_name} used \'{enemy_skill_name[skill_point.index(max(skill_point))]}\'.')
    elif enemy_name=='Golden Goblin':
        if random.randrange(1,100)<=20:
            enemy_status[0]=-3.141592
            print('The Golden Goblin ran away!')
        else:
            print('The Golden Goblin is trying to run away!')
    if enemy_name !='Golden Goblin':
        damage=enemy_skillset[skill_point.index(max(skill_point))](enemy_status)
        for v in damage:
            main_character_status[0]-= float(v)
        print(f'My status : {[round(v,2) for v in main_character_status]} Bullets : {bullet}')
        print(f'Enemy HP left : {round(enemy_status[0]/(enemy[enemy_name]["hp"]*(1+0.05*(stage%10-1)))*100,4)}%')

    
def victory(enemy_name):
    global level,experience
    if enemy_name=='Goblin':
        experience+=5
    elif enemy_name=='Golden Goblin':
        experience+=20
    elif enemy_name=='Orc':
        experience+=10
    elif enemy_name=='Goblin Warrior':
        experience+=8
    elif enemy_name=='Goblin Champion':
        experience+=30
    elif enemy_name=='Ghoul':
        experience+=10
    elif enemy_name=='Skeleton':
        experience+=10
    elif enemy_name=='Dullahan':
        experience+=17
    elif enemy_name=='Death Knight':
        experience+=50
        print('You defeated the Death Knight!')
    elif enemy_name=='Unknown':
        experience+=1000
    if experience >= level*10:
        experience-=level*10
        level+=1
        main_character['hp']*=1.05
        main_character['attack']*=1.05
        main_character['speed']*=1.05
        main_character['stamina']*=1.05
        print(f'Level up! Level {level}')
    print(f'Level {level}, {experience}xp')
    if enemy_name !='Golden Goblin':
        if random.randint(1,100)!=1:
            option=random.sample(range(0,4),2)
            for v in option:
                print(enemy_skill_name_dic[enemy_name][v])
            choice = input('Which skill will you take? (1/2)')
            if choice == '1':
                choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                if choice in ('1','2','3','4'):
                    skill_name[int(choice)-1]=enemy_skill_name_dic[enemy_name][option[0]]
                    skillset[int(choice)-1]=enemy_skillset_dic[enemy_name][option[0]]
            elif choice =='2':
                choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                if choice in ('1','2','3','4'):
                    skill_name[int(choice)-1]=enemy_skill_name_dic[enemy_name][option[1]]
                    skillset[int(choice)-1]=enemy_skillset_dic[enemy_name][option[1]]
        else:
            option=[0,1,2,3]
            for v in ['hp','attack','speed','stamina']:
                main_character[v]+=5
            for v in [0,1,2,3]:
                print(enemy_skill_name_dic[enemy_name][v])
            choice = input('Which skill will you take? (1/2/3/4)')
            if choice == '1':
                choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                if choice in ('1','2','3','4'):
                    skill_name[int(choice)-1]=enemy_skill_name_dic[enemy_name][option[0]]
                    skillset[int(choice)-1]=enemy_skillset_dic[enemy_name][option[0]]
            elif choice =='2':
                choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                if choice in ('1','2','3','4'):
                    skill_name[int(choice)-1]=enemy_skill_name_dic[enemy_name][option[1]]
                    skillset[int(choice)-1]=enemy_skillset_dic[enemy_name][option[1]]
            elif choice =='3':
                choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                if choice in ('1','2','3','4'):
                    skill_name[int(choice)-1]=enemy_skill_name_dic[enemy_name][option[2]]
                    skillset[int(choice)-1]=enemy_skillset_dic[enemy_name][option[2]]
            elif choice =='4':
                choice = input(f'Which skill will you replace?(1/2/3/4)\n{skill_name}')
                if choice in ('1','2','3','4'):
                    skill_name[int(choice)-1]=enemy_skill_name_dic[enemy_name][option[3]]
                    skillset[int(choice)-1]=enemy_skillset_dic[enemy_name][option[3]]
    else:
        for v in ['hp','attack','speed','stamina']:
            main_character[v]+=5
        print('All stats increased by 5.')
    print(skill_name)

battle_continue=True
while battle_continue:
    if stage==1:
        print('You enter the Goblin Forest.')
    if stage==11:
        print('You enter the Tomb of the Dead. ')
    if stage==10:
        battle('Goblin Champion')
    elif stage==20:
        battle('Death Knight')
    elif stage>=21:
        battle('Unknown')
    elif random.randint(1,100)>=10:
        spawn=random.randint(1,100)
        if stage<=9:
            if spawn<=40:
                battle('Goblin')
            elif 40<spawn<=50:
                battle('Golden Goblin')
            elif 50<spawn<=80:
                battle('Goblin Warrior')
            elif spawn>80:
                battle('Orc')
        elif stage<=19:
            if spawn<=40:
                battle('Ghoul')
            elif spawn<=80:
                battle('Skeleton')
            else:
                battle('Dullahan')
    else:
        event()