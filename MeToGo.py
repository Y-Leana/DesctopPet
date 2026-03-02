import os
import random
import sys
import tkinter as tk
import time
#from itertools import cycle

#import frame

x = 500
cycle = 0
check = 0
direction = 1
scale = 4
last_move_time = 0
min_run_duration = 3000

idle_num = [1,2,3,4]
sleep_num = [10,11,12,13,15]
walk_left = [6,7]
walk_right = [8,9]
event_number = random.randrange(1,16,1)

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.abspath(".")
impath = os.path.join(base_path, 'sprite/')

window = tk.Tk()

idle = [tk.PhotoImage(file=impath+'MeIdle.gif', format='gif -index %i' % i).zoom(scale, scale) for i in range(25)]
idle_to_sleep = [tk.PhotoImage(file=impath+'meToSleep.gif', format='gif -index %i' % i).zoom(scale, scale) for i in range(9)]
sleep = [tk.PhotoImage(file=impath+'meSleep.gif', format='gif -index %i' % i).zoom(scale, scale) for i in range(3)]
sleep_to_idle = [tk.PhotoImage(file=impath+'meWakeUp.gif', format='gif -index %i' % i).zoom(scale, scale) for i in range(5)]
walk_to_left = [tk.PhotoImage(file=impath+'meLeft.gif', format='gif -index %i' % i).zoom(scale, scale) for i in range(4)]
walk_to_right = [tk.PhotoImage(file=impath+'MeRight.gif', format='gif -index %i' % i).zoom(scale, scale) for i in range(4)]

window.config(bg='green')
window.overrideredirect(True)
window.wm_attributes('-transparentcolor', 'green')

label = tk.Label(window, bd=0, bg='green')
label.pack()

def gif_work(cycle,frames,event_number,first_num,last_num):
 if cycle < len(frames) -1:
  cycle+=1
 else:
  cycle = 0
  event_number = random.randrange(first_num,last_num+1,1)
 return cycle,event_number

def update(cycle, check, event_number, x, direction):
    global last_move_time
    walk_speed = 10
    frame_interval = 200

    if check == 0:
        frame = idle[cycle]
        cycle, event_number = gif_work(cycle,idle,event_number,1,9)

    elif check == 1:
        frame = idle_to_sleep[cycle]
        cycle, event_number = gif_work(cycle,idle_to_sleep,event_number,10,10)

    elif check == 2:
        frame = sleep[cycle]
        cycle, event_number = gif_work(cycle,sleep,event_number,10,15)

    elif check == 3:
        frame = sleep_to_idle[cycle]
        cycle, event_number = gif_work(cycle,sleep_to_idle,event_number,1,1)

    elif check == 4:
        frame = walk_to_left[cycle]
        cycle, event_number = gif_work(cycle,walk_to_left,event_number,1,9)
        x -= walk_speed

    elif check == 5:
        frame = walk_to_right[cycle]
        cycle, event_number = gif_work(cycle,walk_to_right,event_number,1,9)
        x += walk_speed

    screen_height = window.winfo_screenheight()
    y = screen_height - frame.height() - 50

    screen_width = window.winfo_screenwidth()
    if x > screen_width - frame.width():
        x = screen_width - frame.width()
        direction = -1
        event_number = random.choice(walk_left + idle_num)
    elif x < 0:
        x = 0
        direction = 1
        event_number = random.choice(walk_right + idle_num)

    label.configure(image=frame)
    window.geometry(f'{frame.width()}x{frame.height()}+{x}+{y}')
    window.update_idletasks()

    if check in [4,5]:
        current_time = int(time.time()*1000)
        if current_time - last_move_time < min_run_duration:
            window.after(frame_interval, update, cycle, check, event_number, x, direction)
            return

    window.after(frame_interval, event, cycle, check, event_number, x, direction)

def event(cycle, check, event_number, x, direction):

    global last_move_time
    current_time = int(time.time() * 1000)

    #if (check in [4,5]) and (current_time - last_move_time < min_run_duration):
     #   window.after(100, event, cycle, check, event_number, x, direction)
      #  return

    #else:
    if event_number in idle_num:
        check = 0
        print('idle')
        window.after(200, update, cycle, check, event_number, x, direction)

    elif event_number == 5:
        check = 1
        print('to sleep')
        window.after(100, update, cycle, check, event_number, x, direction)

    elif event_number in walk_left:
        check = 4
        last_move_time = current_time
        print('walk left')
        window.after(1000, update, cycle, check, event_number, x, direction)

    elif event_number in walk_right:
        check = 5
        last_move_time = current_time
        print('walk right')
        window.after(1000, update, cycle, check, event_number, x, direction)

    elif event_number in sleep_num:
        check = 2
        print('sleep')
        window.after(1000, update, cycle, check, event_number, x, direction)

    elif event_number == 14:
        check = 3
        print('from sleep to idle')
        window.after(100, update, cycle, check, event_number, x, direction)

    else:
        if direction == 1:
            event_number = random.choice(walk_right + idle_num)
        else:
            event_number = random.choice(walk_left + idle_num)
        window.after(100, update, cycle, check, event_number, x, direction)


def quit_program(event=None):
    window.destroy()
window.bind('<Escape>', quit_program)
window.bind('q', quit_program)

event(cycle, check, event_number, x, direction)
window.mainloop()