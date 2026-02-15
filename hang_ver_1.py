import os, winsound, random, time, csv
import datafile_ver_1 as dat

def cls():
    os.system('cls')

def Hints1():
    if word=='NYANCAT':
        P=print("The video merged a Japanese pop song with an animated cartoon cat with a Pop-Tart for a torso, flying through space, and leaving a rainbow trail behind it.")
    elif word=='MINIONS':
        P=print("They are small, yellow henchmen shaped like pill capsules.")
    elif word=="THANOS":
        P=print("You should have gone for the head.")
    elif word=='SPIDERMAN':
        P=print("Mr Stark, I don't feel so good.")
    elif word=='HANGMAN':
        P=print("Its present in this game! :)")
    #show edition
    elif word=='THE-OFFICE':
        P=print("It is an American mockumentary sitcom television series that depicts the everyday work lives of employees in the Scranton, Pennsylvania branch of the fictional Dunder Mifflin Paper Company.")
    elif word=='GAME-OF-THRONES':
        P=print("It is an American fantasy drama television series produced by the HBO cable network. It is based on the novel series A Song of Ice and Fire, written by George R.R. Martin, who serves as a producer, creative consultant and scriptwriter on the television series.")
    elif word=='FRIENDS':
        P=print("It is a 90's Comedy TV show, based in Manhattan, about 6 people who go through just about every life experience imaginable together; love, marriage, divorce, children, heartbreaks, fights, new jobs and job losses and all sorts of drama.")
    elif word=='BIGG-BOSS':
        P=print("Moving at a fast pace, the housemates must make the right connections and compete in challenges to face the finale in the fourth week before entering the second phase and surviving until the end.")
    elif word=='TMKOC':
        P=print("SHORT FORM! The series revolves around the lives of the residents of Gokuldham Co-operative Housing Society in Goregaon, Mumbai, and in particular the family of Jethalal Gada. Taarak Mehta is his friend, philosopher and guide. Although primarily a family comedy, the episodes are often centered on socially relevant issues.")
    elif word=='MAHABHARAT':
        P=print("It  is an ancient Indian epic where the main story revolves around two branches of a family - the Pandavas and Kauravas - who, in the Kurukshetra War, battle for the throne of Hastinapura.")
    elif word=='THE-KAPIL-SHARMA-SHOW':
        P=print("It is an Indian Hindi stand-up comedy and talk show broadcast by Sony Entertainment Television.")
    elif word=='KAUN-BANEGA-CROREPATI':
        P=print("An Indian version of a popular quiz show hosted Amitabh Bachchan. Contestants start off with easy questions, but as they move forward the questions get more and more challenging.")
    elif word=='INDIAN-IDOL':
        P=print("It is one of the most successful entertainment and reality TV show ever launched in India. The show involves a nationwide search for the country’s best singers, with a judging panel of experts helping to whittle down the hopefuls before getting to the audience voting stages.")
    elif word=='CRIME-PATROL':
        P=print("The host of this show narrates dramatized real-life crime cases along with certain re-enactments.")
    elif word=='BOOGIE-WOOGIE':
        P=print("Dance based reality show. The versatile Javed Jaffrey, his brother Naved and their friend Ravi Behl are the judges of the show.")
    elif word=='BHARAT-EK-KHOJ':
        P=print("This is a 53-episode Indian historical drama based on the book The Discovery of India(1946) by Jawaharlal Nehru that covers a 5,000-year old history of India from its beginnings to independence from the British in 1947.")
    elif word=='HUM-PAANCH':
        P=print("A popular Indian Sitcomm that focuses on the life of a medical representative living with his second wife and 5 children. The hilarious interceptions and sarcastic comments of the 1st wife from her memorial photo frame are one of the reasons for the show having a lasting impact.")
    return (P)

counter=0
L1=['NYANCAT','MINIONS','THANOS','SPIDERMAN','HANGMAN']
L2=['THE-OFFICE','GAME-OF-THRONES','FRIENDS','BIGG-BOSS',
    'TMKOC','MAHABHARAT','THE-KAPIL-SHARMA-SHOW',
    'KAUN-BANEGA-CROREPATI','INDIAN-IDOL','CRIME-PATROL',
    'BOOGIE-WOOGIE','BHARAT-EK-KHOJ','HUM-PAANCH']

def main():
    global word #Word to guess
    global L
    word =random.choice(L)
    K = 6
    H = 0
    time.sleep(2)
    start_time = time.time()       #Timer starts
    print()
    J = list(word)                 #OG LIST
    F = ['__']*len(word)           #BLNK LIST
    F1 = list(word)                #CVT LIST
    for i in range(len(word)):
        if word[i]=='-':
            F[F1.index(word[i])]='-'
            F1[F1.index(word[i])] = '0'
    for item in F:
        print (str(item), end = ' ')
    print (dat.HANG[H])
    while True:
        W = input ("Enter Alphabet: ")
        if len(W) > 0:
            W = W[0].upper()
        else:
           W = ' '
        if W.isspace():
            pass
        elif W[0] in word and K>-1:
            cls()
            M = ["music_1/jpclick1.wav","music_1/jpclick2.wav"]
            winsound.PlaySound(random.choice(M), winsound.SND_ASYNC)
            print (W[0], "is present!")
            for j in range (len(F1)):
                if W in F1:
                    F[F1.index(W[0])] = W
                    F1[F1.index(W[0])] = '0'
                continue
            for item in F:
                print (str(item),end = ' ')
            print (dat.HANG[H])
            if F==J:
                end_time = time.time() #Time ends
                time_lapsed = end_time - start_time #Timer subtracts
                X=time_lapsed
                X=str(X)
                print ("YOU WON THE GAME!!!")
                print ("\nTime Highscore:", X[0:6])
                time.sleep(1)
                name = input("\nEnter your name: ")
                print(name,":",X[0:6])
                with open('leaderboards.csv','a+',newline='') as scores:
                    score_write=csv.writer(scores,delimiter=',')
                    score_write.writerow([name,X[0:6]])
                time.sleep(4)
                if word == 'NYANCAT':
                    dat.nyan()
                    returnBack()
                elif word == 'THANOS':
                    dat.SNAP()
                    returnBack()
                else:
                    x = random.randint(0,1)
                    if x == 0:
                        dat.dance()
                        returnBack()
                    else:
                        dat.Ricardo()
                        returnBack()
        elif W not in word and K>1:
            cls()
            print ("Try again, you have", K-1, "chance(s)!")
            winsound.PlaySound("music_1/wrong.wav",winsound.SND_ASYNC)
            Hints1()
            print()
            for item in F:
                print (str(item),end = ' ')
            H = H+1
            print (dat.HANG[H])
            K = K-1
        elif K <= 1:
            cls()
            winsound.PlaySound("music_1/sad.wav",winsound.SND_ASYNC)
            print ("Game Over")
            print (dat.HANG[-1])
            print ("The word was >" + word + "<")
            time.sleep(4)
            dat.SNAP()
            returnBack()

def returnBack():
    while True:
        cls()
        print("Do you want to play again?")
        choice=input("Enter Y/N: ")
        if choice.lower()=='y':
            play()
            break
        elif choice.lower()=='n':
            print("Program will quit in 3 seconds!")
            time.sleep(3)
            quit()
    
def play():
    global L
    global counter
    while True:
        cls()
        print("WELCOME TO HANGMAN!")
        if counter==0:
            L=random.choice([L1,L2])
            counter+=1
        else:pass
        if L==L1:
            print('Currently on: MEME EDITION')
        elif L==L2:
            print('Currently on: SHOW EDITION')
        winsound.PlaySound("music_1/CubicNinja.wav", winsound.SND_ASYNC)
        print("1. Play Game")
        print("2. Change Category")
        print("3. Leaderboards")
        print("4. End Game")
        menu=input("Choose Wisely: ")
        if menu=='1':
            cls()
            main()
        if menu=='2':
            cls()
            while True:
                gmode=input("1: MEME EDITION\n2: SHOW EDITION\nEnter: ")
                if gmode=='1':
                    L=L1
                    print("Program is now on MEME EDITION")
                    time.sleep(2)
                    break
                elif gmode=='2':
                    L=L2
                    print("Program is now on SHOW EDITION")
                    time.sleep(2)
                    break
                cls()
            time.sleep(2)
        elif menu=='3':
            cls()
            winsound.PlaySound(None, winsound.SND_ASYNC)
            slist=[]
            try:
                with open('leaderboards.csv','r+',newline='') as userFile:
                    userFileReader = csv.reader(userFile)
                    for row in userFileReader:
                        slist.append([row[0],float(row[1])])
                        slist.sort(key=lambda row:row[1])
                with open('leaderboards2.csv','w+',newline='') as userFile:
                    userFileReader = csv.reader(userFile)
                    for row in range(len(slist)):
                        score_write_sort=csv.writer(userFile,delimiter=',')
                        score_write_sort.writerows([slist[row]])
                if os.path.isfile('leaderboards2.csv'):
                    try:os.remove('leaderboards.csv')
                    except:pass
                    os.rename('leaderboards2.csv','leaderboards.csv')
                with open('leaderboards.csv') as board:
                    read=csv.reader(board,delimiter=',')
                    print("|==============================|")
                    print('|',"%8s"%"Name","%15s"%"Time","%5s"%"|")
                    print("|==============================|")
                    i=0
                    for row in read:
                        print('|',"%8s"%row[0],"%16s"%row[1],"%4s"%'|') #16 for last column looks okayish with |
                        i=i+1
                    if i!=0:
                        print("|==============================|")
                    pause=input("\n\nPress enter to go back\nType R to reset leaderboards!\nEnter: ")
                    if pause.upper()=='R':
                        open('leaderboards.csv','w+').close()
                        print("Leaderboards Reset!")
            except: print("Warning, leaderboards.csv not detected!")
            time.sleep(2)
            cls()
        elif menu=='4':
            quit()
play()
