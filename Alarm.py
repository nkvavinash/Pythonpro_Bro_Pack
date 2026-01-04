import time 
import datetime

import pygame

def set_alarm(alarm_time):
    print(f"Alarm is set for {alarm_time}")
    is_running = True
    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        print(f"Current time: {current_time}")
        if current_time == alarm_time:
            print("Wake up! Alarm ringing!")
            sound_file= "Morning.mp3"
            pygame.mixer.init()
            pygame.mixer.music.load("Morning.mp3")  # Ensure you have an alarm_sound.mp3 file
            pygame.mixer.music.play(-1)  # Play the alarm sound in a loop

            while pygame.mixer.music.get_busy():  # Wait until the music finishes playing   
                time.sleep(1)   
            is_running = False
        time.sleep(2)  # Check every 30 seconds

if __name__ == "__main__":
    alarm_time = input("Enter alarm time in HH:MM format (24-hour): ")
    set_alarm(alarm_time)   
