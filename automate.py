import schedule
import time
import subprocess

def open_notepad():
    print("Opening Notepad...")
    subprocess.Popen("notepad.exe")  # Capitalized Popen

schedule.every().day.at("14.00").do(open_notepad)

