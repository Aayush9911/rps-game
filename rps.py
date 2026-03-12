import random
l=["rock","scissor","paper"]
'''
rock vs paper-> paper
rock vs scissor-> rock
paper vs scissor-> scisoor 
'''
while True:
    ccount=0
    ucount=0
    uc=int(input('''
Game Start------
1 yes
2 No | Exit
          '''))
    if uc==1:
        for a in range(1,6):
            userinput=int(input('''
1 rock
2 scissor           
3 paper
    '''))
            if userinput==1:
                uchoice="rock"
            elif userinput==2:
                uchoice="scissor" 
            elif userinput==3:
                uchoice="paper"  
            else:
                print("Invalid....") 

                
            Cchoice=random.choice(l)
            if Cchoice==uchoice:
                print("Computer choice:",Cchoice)
                print("User value:",uchoice)
                print("Game draw")
                ccount=ccount+1
                ucount=ucount+1
            elif(uchoice=="rock" and Cchoice=="scissor") or (uchoice==
                "paper" and Cchoice=="rock") or (uchoice=="scissor" and
                Cchoice=="paper"):
                print("Computer choice:",Cchoice)
                print("User value:",uchoice)
                print("You win")
                ucount=ucount+1
            else:
                print("Computer choice:",Cchoice)
                print("User value:",uchoice)
                print("Computer win")
                ccount=ccount+1
        if ucount==ccount:
            print("Final Game Draw....")
            print("User Score",ucount)
            print("Computer Score",ccount) 
        elif ucount>ccount: 
            print("Final You win the Game....")
            print("User Score",ucount)
            print("Computer Score",ccount) 
        else:
            print("Final Computer win the Game....")
            print("User Score",ucount)
            print("Computer Score",ccount)                                                            
    else:
        break;