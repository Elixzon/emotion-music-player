import pygame
import time

pygame.mixer.init()

pygame.mixer.music.load("music/happy/happy.mp3")
pygame.mixer.music.play()

print("Playing audio...")

time.sleep(10)
