from datetime import datetime, date, timedelta
import tkinter as tk
from tkinter import messagebox
import os, re, sys, webbrowser

user = os.path.expanduser("~")      #grab the current user: c:/users/(name)/
startup = "Appdata\\Roaming\\Microsoft\\Windows\\Start Menu\\Programs\\Startup"        #defining the path to the startup folder
fullpath = os.path.join(user, startup)      #joining the user and the startup path to form a full absolute path

if getattr(sys, 'frozen', False):
    cwd = os.path.dirname(sys.executable)

else:
    cwd = os.path.dirname(os.path.abspath(__file__))        #searching for the absolute path the python script is currently running from

def resource_path(relative_path):

    if getattr(sys, 'frozen', False):
        base_path = getattr(sys, "_MEIPASS", os.path.dirname(sys.executable))

    else:

        base_path = cwd

    return os.path.abspath(os.path.join(base_path, relative_path))

def dateget(ldfile_contents):
    finder = re.search(r'\d{2}-\d{2}-\d{4}', ldfile_contents)
    actdate = datetime.strptime(finder.group(), '%d-%m-%Y').date()
    return actdate


#   ------VBS file handling------
try: 
    taigavbs = open(f"{fullpath}\\taiga.vbs", "r+")     #joining the absolute path to startup with the name of the vbs script file to see if it exists
    taigavbs.close()        

except FileNotFoundError:
    taigavbs = open(f'{fullpath}\\taiga.vbs', 'w')      #creating the taiga.vbs file if it doesn't exist
    taigavbs.write(f'Set WshShell = CreateObject("WScript.Shell")\nWshShell.Run """{cwd}\\taigabomb.exe""", 0, False')      #writing instructions for vbs to execute
    taigavbs.close()     


#   ------initial launch date file handling------
try:
    ldfile = open("c:/users/public/ldfile.txt", "r")    #trying to open ldfile.txt to make sure it exists
    contents = ldfile.read()        #read the contents of ldfile and store it in a variable as a string
    actdate = dateget(contents)     #call the function to take the date from the contents variable and store it as the activation date
    paydate = actdate + timedelta(days=5)       #make the payload date 5 days after the initial activation date of the program
    ldfile.close()

    if date.today() >= paydate:
        root = tk.Tk()      #create a window to hold the messagebox in so it doesn't disappear
        root.withdraw()
        root.attributes("-topmost", True)
        root.iconbitmap(resource_path("taigachan.ico"))
        tk.messagebox.showwarning(title="Palmtop Tiger", message="Taiga got you!")     #if it's been 5 or more days after activation, display payload
        root.destroy()      #wait until the user presses OK before getting rid of the window

        webbrowser.open("https://youtu.be/LVh_hUxm-0A")     #open Youtube after messagebox is closed


#   ------clean up files after payload to avoid triggering itself again, then exit safely------
        try:
            os.remove(f"{fullpath}\\taiga.vbs")

        except FileNotFoundError:
            sys.exit()
        
        try:
            os.remove("c:/users/public/ldfile.txt")
        
        except FileNotFoundError:
            sys.exit()

        finally:
            sys.exit()

    else:
        sys.exit()      #kill the process and wait for activation day

except FileNotFoundError:
    ldfile = open("c:/users/public/ldfile.txt", "w+")       #if file doesn't exist, create it
    ldfile.write(date.today().strftime("%d-%m-%Y"))     #write down the date in the file as a string
    ldfile.close()
    sys.exit()      #kill the process since the activation date is now recorded, and we are waiting for that day