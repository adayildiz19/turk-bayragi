from turtle import *
import pygame
import threading

title("Türk Bayrağı")
setup(width=600,height=400)
bgcolor("red")

def renkKonum(renk,x,y):
    penup()
    goto(x,y)
    pendown()
    color(renk)
    begin_fill()

def yildiz():
    renkKonum("white",80,25)
    for i in range(5):
            forward(50)
            right(144)
            forward(50)
            right(-72)
    end_fill()

def hilal(cap):
    circle(cap)
    end_fill()

def muzikCal():
    pygame.mixer.init()
    pygame.mixer.music.load("Mars.mp3")  # dosya aynı klasörde olmalı
    pygame.mixer.music.play()

# ayrı bir thread ile çalıştır (turtle donmasın)
threading.Thread(target=muzikCal, daemon=True).start()

renkKonum("white", -110,-120)
hilal(130)
renkKonum("red",-70,-90)
hilal(100)

yildiz()
mainloop()

