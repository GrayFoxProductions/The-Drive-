import time
import random
from datetime import datetime, date
import os
import sys


#Be sure to install
# 1) pip install datetime
# 2) pip install pygame


# Modern, reliable audio library
import pygame

# Initialize audio engine
pygame.mixer.init()


def play_sound(filename, wait=False):
    """
    Plays audio files using pygame.

    :param filename: Path to the mp3/wav sound file.
    :param wait: Set to True if you want execution to pause until the sound finishes.
    """
    try:
        sound = pygame.mixer.Sound(filename)
        channel = sound.play()
        if wait and channel:
            while channel.get_busy():
                time.sleep(0.1)
    except pygame.error as e:
        print(f"[Audio Error: Could not play {filename} - {e}]")


today = date.today().strftime("%B %d, %Y")
now = datetime.now()
current_time = now.strftime("%I:%M%p")

weatherlist = ["rainy", "clear"]
weatheroutcome = random.choice(weatherlist)


def finalcanada():
    time.sleep(2)
    print("You pull away after filling up your gas at Chevron and get back on I-5 North.")
    time.sleep(3)
    print("After about 3 hours, you reach the Canadian border. \nYou hand them your passport and enter the border.")
    time.sleep(2)
    print("Enjoy a fun day " + name + " in Canada filled with shopping and going out to restaurants.")
    time.sleep(2)
    print("You've successfully reached Canada and completed The Drive!")
    time.sleep(5)
    exit()


def fourgascanada():
    while True:
        try:
            answer = input(
                "You noticed several gas stations available up ahead: AMPM, Chevron, or Safeway. \nWhich station will you stop at? ").lower().strip()
            if answer == "chevron":
                print(
                    "Good choice, they are listed as one of the Top Tier gas approved for an advance sports car like your M4.")
                finalcanada()
                break
            elif answer == "ampm" or answer == "safeway":
                print("You pull up at that station.")
                time.sleep(2)
                print("After filling up the car, you notice the engine is not running as smoothly.")
                time.sleep(2)
                print("The gas station you chose was not a Top Tier gas approved for your M4.")
                time.sleep(2)
                print(
                    "Unfortunately, this is not good for your M4's engine and you will need to turn around.\nAs you need to have the shop take a look at it.")
                time.sleep(3)
                print("Sorry " + name + ". The Drive has ended without reaching your destination.")
                exit()
            else:
                print("That's not one of the gas stations you currently see. Please type again.")
        except ValueError:
            continue


south = {'left', 'l', 'i-5 south', 'south', 'i5 south', 'i5s', 'i5 s'}
north = {'right', 'r', 'north', 'i-5 north', 'i5 north', 'i5n', 'i5 n'}


def threeroutecanada():
    print("You put the car into Drive, accelerate and head out.")
    time.sleep(3)
    print("The firm suspension of your car feels sporty yet comfortable.")
    time.sleep(3)
    print("As you drive, you reach the main roads and the entrances to the freeway.")
    time.sleep(3)
    print("The left lane is for I-5 South bound, and the right lane is indicating I-5 North.")
    time.sleep(3)
    while True:
        try:
            answer = input("Which direction would you like to go? Left or Right? ").lower().strip()

            if answer in south:
                play_sound('blinker.mp3', wait=True)
                print("You enter the left lane, and take a curve on ramp onto I-5 southbound.")
                time.sleep(3)
                print(name + ", your Drive is over and did not reach your target destination of Canada.")
                time.sleep(3)
                print("You have ended up in Portland.")
                play_sound('portland.mp3', wait=True)
                print("Game Over " + name)
                exit()

            elif answer in north:
                play_sound('blinker.mp3', wait=True)
                print("You change lanes and see a curvy on ramp with no cars in sight.")
                time.sleep(2)
                print("You accelerate and take the turn with commanding performance as your engine roars.")
                play_sound('accelerate.mp3', wait=True)
                print("The on ramp leads you to an open freeway showing I-5 North to the Canadian border.")
                time.sleep(3)
                print(
                    "You steadily cruise on the freeway enjoying the smooth ride and the pleasant view of the open road.")
                time.sleep(5)
                print("While driving, you noticed you need gas to make it all the way to Canada.")
                time.sleep(2)
                fourgascanada()
                break
            else:
                print("That is not a valid direction. Please try again.")
        except ValueError:
            continue


openchoice = ['open', 'opened', 'o']
closechoice = ['close', 'closed', 'c']


def twoprep():
    while True:
        try:
            print("You look outside and the weather is " + weatheroutcome + ".")
            if weatheroutcome == "clear":
                play_sound('sunny.mp3', wait=True)
            else:
                play_sound('rain.mp3', wait=True)

            answer = input("Would you like to keep the convertible top open or closed? ").lower().strip()

            if weatheroutcome == "clear" and answer in openchoice:
                print("Great, its clear, perfect to drive with the top down!")
                time.sleep(3)
                threeroutecanada()
                break
            elif weatheroutcome == "rainy" and answer in openchoice:
                print("You're cabin is wet and flooded. Cannot continue to drive, Game Over.")
                exit()
            elif weatheroutcome == "rainy" and answer in closechoice:
                print("Smart choice, its rainy so better drive with the top closed.")
                time.sleep(3)
                threeroutecanada()
                break
            elif weatheroutcome == "clear" and answer in closechoice:
                print(
                    "Ok, I see, its a good day to drive the convertible with the top down but with it closed you get some privacy.")
                time.sleep(3)
                threeroutecanada()
                break
            else:
                print("Please try again.")
        except ValueError:
            continue


bellevuechoice = {'i-5 south', 'i5 s', 'i5s', 'i5 south', 'i-5 s', 'i-5s', 'i-5', 'i5'}
bellevuechoice2 = {'hwy 9 south', 'hwy9s', 'hwy9 s', 'hwy9 south', 'hwy 9', 'hwy 9 s', 'highway 9', 'highway 9 south',
                   'highway9', 'highway9 s', 'highway 9s', 'h9', 'h9s', 'hwy9', 'high 9'}


def routebellevue():
    print("You pull out of the driveway and drive forward.")
    time.sleep(2)
    print(
        "As you grip the steering wheel and drive onto the road, \nthe suspension of your M4 feels sporty yet comfortable.")
    time.sleep(4)
    print("You reach the main roads and the entrances to various routes you can take.")
    time.sleep(3)
    print("You see the route to I-5 as well as Hwy 9 South bound.")
    time.sleep(2)
    print("The radio mentions briefly construction is wrapping up for the I-405 South ramp from I-5 South.")
    time.sleep(4)
    print("Going the I-5 & I-405 South route will be quicker. \nBut the construction may not be done yet.")

    while True:
        try:
            answer = input("What route will you take: I-5 South or Hwy 9 South? ").lower().strip()
            if answer in bellevuechoice:
                play_sound('blinker.mp3', wait=True)
                print(
                    "You take the on ramp onto I-5 South and accelerate with\nplanted cornering & handling of your M4.")
                play_sound('accelerate.mp3', wait=True)
                print("You cruise and enjoy the scenic freeway drive as your M4 cruises.")
                time.sleep(2)
                print("As you approach the upcoming exit to I-405 South on ramp, you notice yellow blinking lights.")
                time.sleep(2)
                print("There are construction vehicles and workers there.")
                time.sleep(2)
                print("The ramp to I-405 South is closed due to construction unfortunately.")
                time.sleep(4)
                print("Since you are not able to reach your destination, you stay on I-5 South.")
                time.sleep(3)
                print("You stay on I-5 South and before you know it, you end up at.....")
                time.sleep(3)
                print("JollieBee")
                play_sound('jolliebee.mp3', wait=True)
                print("You end up eating there.")
                time.sleep(2)
                print("You have not reached your target destination but\nenjoy delicious JollieBee!")
                time.sleep(2)
                print("Game Over " + name + ".")
                exit()

            elif answer in bellevuechoice2:
                play_sound('blinker.mp3', wait=True)
                print("Great alternative route to take as its not as busy as I-5/I-405.")
                time.sleep(2)
                print("You accelerate onto the open road.")
                play_sound('accelerate.mp3', wait=True)
                print("There is beautiful scenery of trees, clouds and an open field as you pass\nMcCauliffe Nursery.")
                time.sleep(4)
                print("Before you know it you reach downtown Bellevue and park in the Bellevue Square\nparking garage.")
                time.sleep(3)
                print("You shop and browse many stores and its close to dinner time.")
                play_sound('mall.mp3', wait=True)
                print(
                    "Since the weather is crisp and the Fall coolness in the air, you decide to\ngo to Boiling Point.")
                print("You enter the restaurant and it is active but not too busy with an open table ready.")
                play_sound('bp.mp3', wait=True)
                print("The waiter greets you.")
                play_sound('boilingpoint.mp3', wait=True)
                print("You enjoy a hot and delicious hot pot after a fun day of shopping.")
                time.sleep(3)
                print("You have successfully completed The Drive!")
                exit()
            else:
                print("That is not a valid route, please try again.")
        except ValueError:
            continue


def bellevueprep():
    print("You grabbed your keys & wallet and entered your garage.")
    time.sleep(2)
    print("You see your BMW M4 Convertible, open the door and get in.")
    play_sound('cardoor.mp3', wait=True)
    print("You turn on the car and it rumbles to life.")
    play_sound('M4.mp3', wait=True)
    print("You put the car in reverse and pull out into the driveway.")
    while True:
        try:
            print("You look outside and the weather is " + weatheroutcome + ".")
            if weatheroutcome == "clear":
                play_sound('sunny.mp3', wait=True)
            else:
                play_sound('rain.mp3', wait=True)

            answer = input("Would you like to keep the convertible top open or closed? ").lower().strip()

            if weatheroutcome == "clear" and answer in openchoice:
                print("Great, its clear, perfect to drive with the top down!")
                time.sleep(3)
                routebellevue()
                break
            elif weatheroutcome == "rainy" and answer in openchoice:
                print("You're cabin is wet and flooded. Cannot continue to drive, Game Over.")
                exit()
            elif weatheroutcome == "rainy" and answer in closechoice:
                print("Smart choice, its rainy so better drive with the top closed.")
                time.sleep(3)
                routebellevue()
                break
            elif weatheroutcome == "clear" and answer in closechoice:
                print(
                    "Ok, I see, its a good day to drive the convertible with the top down but with it closed you get some privacy.")
                time.sleep(3)
                routebellevue()
                break
            else:
                print("Please try again.")
        except ValueError:
            continue


def onegettingstarted():
    while True:
        try:
            answer = input("Where would you like to drive? Bellevue or Canada? ").lower().strip()
            if answer == "canada":
                print("Great, this should be a fun drive but it will take about 3 hours.")
                time.sleep(2)
                answer = input(
                    "What item would you like to bring in addition to your keys and wallet? ").lower().strip()
                if answer == "passport":
                    print("Great, you will need this for sure at the border.")
                    time.sleep(2)
                    print("You grabbed your keys, wallet & passport and entered your garage.")
                    time.sleep(2)
                    print("You see your BMW M4 Convertible, open the door and get in.")
                    play_sound('cardoor.mp3', wait=True)
                    print("You turn on the car and it rumbles to life.")
                    play_sound('M4.mp3', wait=True)
                    print("You put the car in reverse and pull out into the driveway.")
                    twoprep()
                    break
                else:
                    print(
                        "Sorry, but your drive has ended, as you do not have the necessary item for your drive to Canada.")
                    exit()

            elif answer == "bellevue":
                print("A fun day of classy shopping at Bellevue Square. Great choice!")
                time.sleep(2)
                bellevueprep()
            else:
                print("That destination is not available today, please try again.")
        except ValueError:
            continue


# Beginning of Program
intro = "                  GrayFox Productions presents\n"

for char in intro:
    sys.stdout.write(char)
    sys.stdout.flush()
    time.sleep(.12)

time.sleep(1)

print("                     ▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒")
print("                     ▒▒▄▄▄▒▒▒█▒▒▒▒▄▒▒▒▒▒▒▒▒")
print("                     ▒█▀█▀█▒█▀█▒▒█▀█▒▄███▄▒")
print("                     ░█▀█▀█░█▀██░█▀█░█▄█▄█░")
print("                     ░█▀█▀█░█▀████▀█░█▄█▄█░")
print("                     ████████▀█████████████")

print("                           The Drive")
time.sleep(2)

while True:
    try:
        answer = input("            Type Start to continue or type End to exit. ").lower().strip()
        if answer == "start":
            play_sound('startup.mp3', wait=True)
            name = input("Please enter your name: ").strip()
            while not name.strip():
                print("Name cannot be blank.")
                name = input("Please enter your name: ").strip()
            else:
                print(name + ", its " + current_time + " on " + today + ".")
                time.sleep(2)
                onegettingstarted()

        elif answer == "end":
            print("You have exited The Drive.")
            break
        else:
            print("Please try again.")
    except ValueError:
        continuer