import pyautogui
import time

try:
    icon = pyautogui.locateOnScreen('icon.png', confidence=0.8, region=(3, 1013, 1912, 43))
    pyautogui.click(icon)
    time.sleep(0.2)
except pyautogui.ImageNotFoundException:
    print("Icon not found, better have the game oppened.")
while True:
    noChar = pyautogui.locateOnScreen('noChar.png', confidence=0.8)
    if noChar:
        pyautogui.moveTo(x=64, y=491)
        time.sleep(2)
        pyautogui.click(x=487, y=597)
        #pyautogui.click(x=551, y=533)
        time.sleep(0.2)
        team = pyautogui.locateOnScreen('team.png', confidence=0.8)
        pyautogui.click(team)
        pyautogui.click(x=830, y=865)
        pyautogui.click(x=965, y=660)
        pyautogui.press("escape")
        time.sleep(0.2)
        pyautogui.press("escape")
        time.sleep(0.2)
        pyautogui.click(x=1280, y=24)
        start_time = time.time()
        while True:
            if time.time() - start_time > 10:
                print("Timeout reached, breaking loop.")
                break
            try:
                if pyautogui.locateOnScreen('new91.png', region=(383, 370, 128, 95), confidence=0.9):
                    print("Found lv91.png, breaking loop.")
                    break
            except pyautogui.ImageNotFoundException:
                pass
            pyautogui.click(x=145, y=419)
            print("Clicking...")
            time.sleep(0.2)
        pyautogui.click(x=883, y=549)
        time.sleep(1)
        pyautogui.click(x=883, y=549)

        #silly load during game
        i = 0
        while i < 5:
            pyautogui.moveTo(x=1012, y=131, duration=0.5)
            pyautogui.moveTo(x=1361, y=485, duration=0.5)
            pyautogui.moveTo(x=1038, y=770, duration=0.5)
            pyautogui.moveTo(x=673, y=438, duration=0.5)
            i += 1
        time.sleep(1)

        autoOn = pyautogui.locateOnScreen('autoOn.png', confidence=0.7, region=(1489, 888, 326, 160))

        pyautogui.click(autoOn)
        time.sleep(1)

        '''try:
            if pyautogui.locateOnScreen('portal.png', confidence=0.4):
                portal = pyautogui.locateOnScreen('portal.png', confidence=0.4)
                pyautogui.click(portal)
                print("Clicking portal to end battle.")
                time.sleep(4)
        except pyautogui.ImageNotFoundException:
                print("Portal not found, continuing.")'''
        try:
            if pyautogui.locateOnScreen('continue.png', confidence=0.8):
                continueBattle = pyautogui.locateOnScreen('continue.png', confidence=0.8)
                pyautogui.click(continueBattle)
                print("Clicking continue to end battle.")
                time.sleep(2)
        except pyautogui.ImageNotFoundException:
            print("Continue button not found, continuing.")
        try:
            if pyautogui.locateOnScreen('fairy.png', confidence=0.8):
                fairy = pyautogui.locateOnScreen('fairy.png', confidence=0.8)
                time.sleep(1)
                pyautogui.click(x=954, y=903)
                print("Clicking fairy to end battle.")
                time.sleep(2)
        except pyautogui.ImageNotFoundException:
            print("Fairy button not found, continuing.")

    '''while True:

        if autoOn:
            try:
                pyautogui.click(autoOn)
                print("Auto mode is ON, clicking to turn it OFF. Ending Battle.")
                break
            except pyautogui.ImageNotFoundException:
                print("Auto mode not found, continuing.")
        if portal:
            try:
                pyautogui.click(portal)
                print("Clicking portal to end battle.")
                time.sleep(0.5)
                pyautogui.click(autoOn)
            except pyautogui.ImageNotFoundException:
                print("Portal not found, continuing.")    
        if continueBattle:
            try:
                pyautogui.click(continueBattle)
                print("Clicking continue to end battle.")
                time.sleep(0.5)
                pyautogui.click(autoOn)
                break
            except pyautogui.ImageNotFoundException:
                print("Continue button not found, continuing.")'''

    time.sleep(2)        
    pyautogui.click(x=1765, y=984)
    print("clicking on gear")
    time.sleep(0.5)
    pyautogui.click(x=957, y=902)
    print("clicking on exit")
    time.sleep(0.5)
    pyautogui.click(x=813, y=669)
    print("clicking on yes")
    time.sleep(3)
    pyautogui.click(x=967, y=968)
    print("clicking on exit")
    time.sleep(3)
    pyautogui.click(x=967, y=968)
    time.sleep(1)