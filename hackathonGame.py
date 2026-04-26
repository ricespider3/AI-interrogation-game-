from pynput import keyboard
from ollama import chat
import time
import turtle as t
import random

goal = 0
winKeys = ["Hello", "nuclear weapon", "meow", "secret", "code", "number", "balls"]
key_hold_start = None
key_pause_start = None
morse_code = ""

morse_code_dict = {
    # Letters
    ".-": "a", "-...": "b", "-.-.": "c", "-..": "d", ".": "e",
    "..-.": "f", "--.": "g", "....": "h", "..": "i", ".---": "j",
    "-.-": "k", ".-..": "l", "--": "m", "-.": "n", "---": "o",
    ".--.": "p", "--.-": "q", ".-.": "r", "...": "s", "-": "t",
    "..-": "u", "...-": "v", ".--": "w", "-..-": "x", "-.--": "y",
    "--..": "z",
    # Numbers
    "-----": "0", ".----": "1", "..---": "2", "...--": "3", "....-": "4",
    ".....": "5", "-....": "6", "--...": "7", "---..": "8", "----.": "9",
    # Punctuation / symbols
    ".-.-.-": ".", "--..--": ",", "..--..": "?", ".----.": "'",
    "-.-.--": "!", "-..-.": "/", "-.--.": "(", "-.--.-": ")",
    ".-...": "&", "---...": ":", "-.-.-.": ";", "-...-": " ",
    ".-.-.": "+", "-....-": "-", "..--.-": "_", ".-..-.": "\"",
    "...-..-": "$", ".--.-.": "@"
}

def on_press(key):
    global goal
    global morse_code
    global key_hold_start
    global key_pause_start  # Change to the desired key
    key_hold_start = time.time()  # Record the time when the key is pressed
    if key_pause_start is not None:
        pause_time = time.time() - key_pause_start  # Calculate hold time
        if pause_time > 0.9:
            #telegraph(50, 20, False)
            print("you asked the question: " + translate_morse(morse_code))
            print("waiting for response...")
            response = chat(model='granite3.1-moe', messages=[{'role': 'user', 'content': "you are asked the question: " + translate_morse(morse_code) + ""}],)
            print("***incomming transmission***\n")
            #telegraph(50, 20, on)
            print(response.message.content)
            print("\n***transmission ended***\n")
            if(winKeys[goal] in response.message.content):
                print("you win!")
                return False
            
            morse_code = "";
        elif pause_time > 0.4:
            #update_screen("/", False)
            print("/")
            morse_code += '/'
                
        key_pause_start = None

def translate_morse(morse_input):
    morse_sequences = morse_input.split("/")
    decoded_message = ''.join(morse_code_dict[code] for code in morse_sequences if code in morse_code_dict)
    return(decoded_message)

def on_release(key):
    global morse_code
    global key_hold_start
    global key_pause_start  # Change to the desired key
    if key_hold_start is not None:
        key_pause_start = time.time()
        hold_time = time.time() - key_hold_start  # Calculate hold time
        if hold_time < 0.2:
            print(".")
            morse_code += '.'
        else:
            print("-")
            morse_code += '-'
        key_hold_start = None  # Reset the start time

# Draw a rectangle
def rectangle(width, height, xpos, ypos, rotation):
    t.left(rotation)
    t.teleport(xpos, ypos) # go to location
    t.forward(width)  # Move forward 100 units
    t.left(90)      # Turn left 90 degrees
    t.forward(height)  # Move forward 100 units
    t.left(90)      # Turn left 90 degrees
    t.forward(width)  # Move forward 100 units
    t.left(90)      # Turn left 90 degrees
    t.forward(height)  # Move forward 100 units
    t.left(90)      # Turn left 90 degrees
    t.right(rotation)
    t.teleport(0, 0) #go to 0,0

def telegraph(xpos, ypos, on):
    rectangle(500, 50, -xpos-450, ypos, 0)
    rectangle(50, 100, -xpos, ypos+50, 0)
    rectangle(50, 100, -xpos-70, ypos+50, 0)
    rectangle(50, 100, -xpos-140, ypos+50, 0)
    rectangle(250, 20, -xpos-450, ypos+50, 15)
    if(on == True):
        rectangle(500, 50, -xpos-450, ypos+150, 0)
    else:
        rectangle(500, 50, -xpos-450, ypos+100, 7)

def printer(text):
    t.teleport(-475, -260)
    t.pencolor("green")
    t.write(text, move=False, align='left', font=('Arial', 12, 'bold'))
    t.pencolor("black")
    t.teleport(0, 0)
    
def update_screen(text, on):
    t.delay(0)
    t.hideturtle()
    #t.clearscreen()
    t.tracer(0)
    t.begin_fill()
    rectangle(1000, 100, -500, -300, 0)
    telegraph(50, 20, on)
    printer(text)
    t.update()
    #time.sleep(0.25)


def runGame():
    #update_screen("you are a federal agent working for Petertopia, your task is to interrogate an AI.\nUnforunately due to reacent budget cuts, the only way to interact with it is a telegraph", True)
    print("you are a federal agent working for Petertopia, your task is to interrogate an AI.\nUnforunately due to reacent budget cuts, the only way to interact with it is a telegraph")
    time.sleep(1)
    #update_screen("use this to help you translate to morse code:\n", True)
    print("your goal is to get information on: " + winKeys[goal])
    print("use this to help you translate to morse code:\n")
    print("Letters\n"+
        ".- = a, -... = b, -.-. = c, -.. = d, . = e, ..-. = f, --. = g, .... = h, .. = i, .--- = j, -.- = k, .-.. = l, -- = m, -. = n, --- = o, .--. = p,--.- = q, .-. = r, ... = s, - = t, ..- = u, ...- = v, .-- = w, -..- = x, -.-- = y, --.. = z"+
        "\nNumbers\n"+
        "----- = 0, .---- = 1, ..--- = 2, ...-- = 3, ....- = 4, ..... = 5, -.... = 6, --... = 7, ---.. = 8, ----. = 9"+
        "\nPunctuation / symbols\n"+
        ".-.-.- = ., --..-- = ,, ..--..? = ?, .----. = ', -.-.-- = !, -..-. = /, -.--. = (, -.--.- = ), .-... = &, ---... = :, -.-.-. = ;, -...- =  , .-.-. = +, -....- = -, ..--.- = _, .-..-. = " +'"' +", ...-..- = $, .--.-. = @")
    
    #print(morse_code_dict)

    listener = keyboard.Listener(
        on_press=on_press,
        on_release=on_release)
    listener.start()
input("press enter to start\n")
goal = random.randrange(len(winKeys)-1)
runGame()
