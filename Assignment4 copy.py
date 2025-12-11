#Python code made by (FSJ)

#import everything we need 
from psychopy import visual, core, gui #gui = interface
from psychopy.hardware import keyboard #need the keyboard for the experiment
import os, csv, random #packages we use.
from datetime import datetime #we want to save it

#dialog
info = {"Participant ID": "", "Condition": ["0", "1", "2"]}
if not gui.DlgFromDict(info, title="Self-Paced Reading").OK:
    core.quit()
#this is the little window that appears when you run the program, where you can fill in you pid (personal ID) 

pid = "P000"
if info ["Participant ID"]:
    pid = info["Participant ID"] 
condition = info ["Condition"]
#pid=personal ID... this section means that, if you dont fill in your own PID then it will per default be P000. But if you put something in it, that will be the PID 

#window and textbox 
win = visual.Window(size=[1000, 700], units="pix", color="black", fullscr=False) 
#descriping the window
txt = visual.TextBox2(win, text="+", font="Times new roman", letterHeight=100, color="white", size=(900, 200), alignment="center") #settings for the textbox
kb = keyboard.Keyboard() 

# Create the consent message stimulus
consent_msg = visual.TextStim(
    win,
    text=(
        """Welcome to the experiment!

This study investigates reading behavior. You will be asked to read a short story word by word. 

Participation is voluntary. You can withdraw at any time without penalty by closing the window. There are no known risks associated with this study. 

Your responses will be kept confidential. Your data will be stored securely and will be used only for research purposes. 

By pressing the SPACE key, you indicate that you understand the instructions and agree to participate in this study.
"""
    )
)

consent_msg.draw()
win.flip()
kb.waitKeys(keyList=["space"])

instructions = (
    "Thank you for providing consent!\n\n"
    "In this task, you will read a story word by word.\n"
    "Press the SPACE key to see each word and continue.\n\n"
    "Read the text carefully, after reading the text,\n\n" 
    "you will be examined in comprehension questions .\n\n"
    "Press SPACE to start the experiment."
)

instructions_msg = visual.TextStim(
    win,
    text=instructions,
    color="white",
    height=30,          # font size (adjust if needed)
    wrapWidth=win.size[0] - 100,  # wrap text just inside window edges
    alignText='center'
)

instructions_msg.draw()
win.flip()
kb.waitKeys(keyList=["space"])

def show(t):
    txt.text = t
    txt.draw() #makes the text visible (draws the words)
    win.flip() #allow us to flip between the different words

def wait_for_space():
    """Wait until SPACE is pressed (no RT recording)."""
    kb.clearEvents()
    while True:
        keys = kb.getKeys(keyList=["space", "escape"], waitRelease=False)
        for k in keys:
            if k.name == "escape":
                win.close()
                core.quit()
            if k.name == "space":
                return
        core.wait(0.001)

#content
story = "The human brain has features strongly associated with language. In about 96% of humans, language is strongly lateralized in the left hemisphere, this includes almost all of the 92% of people who are right-handed and about half of the 8% of people who are left-handed. Findings from studies with split-brain patients, have indicated that the right hemisphere is involved in only the most rudimentary aspects of language processing. It was once thought that the left hemisphere was larger, particularly in areas taking part in language processing, and that this greater size accounted for the more complex linguistic processing associated with the left hemisphere. However, while there are physical differences between the left and right hemispheres, these differences have not been reliably localized in language processing regions. It remains largely a mystery what differences between the left and the right hemispheres could account for why language is so strongly left lateralized."

tokens = story.split() #split the story into list of words (tokens)

#Run
show("+") #show the "+" in the center of the screen 
core.wait(0.6)

timer = core.Clock()
timer.reset()

for tok in (tokens):
    show(tok)
    wait_for_space()

total_time_sec = round (timer.getTime(), 3)

show(
    "You have finished reading the story.\n\n"
    "Press SPACE to continue to the next part."
)
kb.waitKeys(keyList=["space"])


#save and exit
ts = datetime.now().strftime("%Y%m%d-%H%M%S") #save date and time. %Y%m%d-%H%M%S y= year, m= month, d=day - h=hour, m=minute, s=seconds
os.makedirs("data", exist_ok=True)  
out = f"data/SPR_{pid}_{condition}_{ts}.csv" #naming of file and saving as csv file
with open(out, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["participant", "condition", "total_time_sec"]
    )
    writer.writeheader()
    writer.writerow({
        "participant": pid,
        "condition": condition,
        "total_time_sec": total_time_sec
    })

#end screen 
show(f"Done!\nCondition: {condition}\nData saved as:\n{out}\nPress any key to exit.") #show end screen 
kb.waitKeys() #wait for participant to press any key
win.close() #close the window
core.quit() #quit  