import pygame


def bilt_text(surface, text, x, y, font, a,b,c):
    words = text.split(";")
    for line in words:
        word_surface = font.render(line, True, (a, b, c))
        surface.blit(word_surface, (x, y))
        word_width, word_height = word_surface.get_size()
        y += word_height
