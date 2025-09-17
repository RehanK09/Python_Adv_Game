#Its like Chooses game where your chooses runs the game
name=input("Type Your Name: ").lower()
print("Welcome noob",name,"to this adventure")

answer = input("You are on a dirt road, it has come to an end, which way you are going 1: 'left' or 2: 'right' : ").lower()

if answer == "a" :
    answer=input("You come to a river, Now what? 1: Swim Or b: FInd a boat : ").lower()

    if answer=="a":
        answer=input("Shit! Corcodile, 1: still swim or 2: take a step back?:" ).lower()

    elif answer=="b":
        print("bro you thought life is that perfectt?")

    else:
        print("I guess i was wrong you are pro after al!!")

        if answer=="a":
            print("You are cooked Lil Bro! <Bad Luck I Guess>")



        elif answer=="b":
            answer=input("Good choice Unlike swiming, anyways so now you have a gap in the bridge! 1: Jump or 2: find something?: ").lower()

            if answer=="a":
                print("Life is a game Br..?")

            elif answer=="b":
                answer=input("Good!, as you gotta find something to cross the Bridge(which has Hole in it), so what you are looking? 1: snake or 2: rope? 3: A plank : ").lower()

                if answer=="a":
                    print("Really N, Snake?")

            elif answer=="b":
                print("Naa bro how will the rope help you the Bridge has a hole in it what you doin with rope?")

            elif answer=="c":
                answer=input("ok, You have crossed the Bridge, Now you see a stranger (you have made Eye Contact with them) , 1: Talk to them or 2: Ignore them : ").lower()

                if answer=="b":
                    print("AS you have made a eye contact you have to talk, Dont be stupic Chigma!")

                elif answer=="a":
                    answer=input("Stranger: Hii, whats your name? (lil bro) 'type your name' or 2: Hii, how are you? : ").lower()
                
                    if answer== name:
                        print("Hahaha!, Sike if a stranger ask Your name You really saying real name?, naa")
                
                    elif answer=="b":
                        print("What?, He asked your name Shut Up and tell your name.")

                    else:
                        print("Finally you know the trick!!, You Won Your Not a Noob Now!")


                else:
                    print("Please Enter A valid Input (nooB!)")

            else:
                print("Please Enter A valid Input (nooB!)")

        
        else:
            print("Please Enter A valid Input (nooB!)")

elif answer == "b":
    print("hh")
else:
    print("Please Enter A valid Input (nooB!)")


print("Thx for tryinh pro",name)