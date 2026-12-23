#!/usr/bin/python3
# matchingshapes.py - Tetris like matching schapes
# © Przemysław R. Pietraszczyk
# licence: MIT
# 30-10-2026

import os
if os.name == 'nt':
	os.environ["PYSDL2_DLL_PATH"] = r"lib"
import sys
from sdl2 import *
from sdl2.sdlimage import *
from sdl2.sdlttf import *
import sdl2.ext
import ctypes
import random
import math
import numpy as np

BLOCK_SIZE=40
MAXRAND=4
FIG=3
SCREEN_WIDTH = 15*BLOCK_SIZE
SCREEN_HEIGHT = 15*BLOCK_SIZE
FPS = 60
FRAME_DELAY = int(1000 / FPS)
X = 1
Y = 2
OX = 3
OY = 4
all = np.zeros((15, 15))


figure=[[[[0,0,0,0],
		[0,0,1,0],
		[0,1,1,0],
		[0,0,1,0]],

		[[0,0,0,0],
		[0,0,1,0],
		[0,1,1,1],
		[0,0,0,0]],

		[[0,0,0,0],
		[0,0,1,0],
		[0,0,1,1],
		[0,0,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[0,1,1,1],
		[0,0,1,0]]],



		[[[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[1,1,1,1],
		[0,0,0,0]],

		[[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[1,1,1,1],
		[0,0,0,0]]],



		[[[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0],
		[0,0,1,1]],

		[[0,0,0,0],
		[0,0,0,0],
		[1,1,1,1],
		[1,0,0,0]],

		[[0,1,1,0],
		[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0]],

		[[0,0,0,0],
		[0,0,0,1],
		[1,1,1,1],
		[0,0,0,0]]],



		[[[0,0,0,0],
		[0,0,0,0],
		[0,1,1,0],
		[0,1,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[0,1,1,0],
		[0,1,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[0,1,1,0],
		[0,1,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[0,1,1,0],
		[0,1,1,0]]],



		[[[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0],
		[0,1,1,0]],

		[[0,0,0,0],
		[1,0,0,0],
		[1,1,1,1],
		[0,0,0,0]],

		[[0,0,1,1],
		[0,0,1,0],
		[0,0,1,0],
		[0,0,1,0]],

		[[0,0,0,0],
		[0,0,0,0],
		[1,1,1,1],
		[0,0,0,1]]]]

class Sprite():
	def __init__(self):
		self.cell=[]
		self.x=0
		self.y=0
		#self.bottom=False
		#self.cx=0
		#self.cy=0
		#self.f=0

	def add(self, c):
		global X, Y
		if c != None:
			self.cell.append(c)
			self.x = c[X]
			self.y = c[Y]

	def del_sprite(self):
		if self.cell != None:
			self.cell = []
			self.x = 0
			self.y = 0

	def set_pos(self, x, y, c):
		global X, Y
		#print("self.cell")
		#print(self.cell)
		#print("c")
		#print(c)
		if c != None:
			c[X] = x
			c[Y] = y

	def get_pos(self, c):
		global X, Y
		if c != None:
			return c[X], c[Y]
		else:
			return None, None

	def set_offset(self, x, y, c):
		global OX, OY
		if c != None:
			c[OX] = x
			c[OY] = y

	def get_offset(self, c):
		global OX, OY
		if c != None:
			#print ("_x: %d" % c[OX])
			#print ("_y: %d" % c[OY])
			return c[OX], c[OY]

	def draw(self, renderer, highlight=False):
		# Rysowanie każdego bloku klocka
		for c in self.cell:
			rect = SDL_Rect(c[1], c[2], BLOCK_SIZE, BLOCK_SIZE)
			#rect = SDL_Rect(0,0, BLOCK_SIZE, BLOCK_SIZE)
			#print ("DRAW")
			#print ("c[1]: %d" % c[1])
			#print ("c[2]: %d" % c[2])
			#print(c[0])
			if c[0] == 1:
				#if highlight:
				SDL_SetRenderDrawColor(renderer, 255, 255, 0, 255)  # Żółty klocek
				#else:
				#   SDL_SetRenderDrawColor(renderer, 255, 255, 255, 255)  # Biały klocek
				SDL_RenderFillRect(renderer, ctypes.byref(rect))
				SDL_SetRenderDrawColor(renderer, 0, 0, 0, 255)  # Czarny kontur
				SDL_RenderDrawRect(renderer, ctypes.byref(rect))

		for y in range(15):
			for x in range(15):
				if all[y, x] == 1:
					rect = SDL_Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
					SDL_SetRenderDrawColor(renderer, 255, 255, 0, 255)  # Żółty klocek
					SDL_RenderFillRect(renderer, ctypes.byref(rect))
					SDL_SetRenderDrawColor(renderer, 0, 0, 0, 255)  # Czarny kontur
					SDL_RenderDrawRect(renderer, ctypes.byref(rect))


	def get_world_blocks(self):
		"""Zwraca pozycje bloków w świecie (z uwagi na x,y)"""
		block = []
		for c, x, y, ox, oy in self.cell:
			block.append((x, y))
		return block

	def add_to_all(self):
		global all
		for c in self.cell:
			mvx = c[1] % BLOCK_SIZE
			mvy = c[2] % BLOCK_SIZE
			if mvx < BLOCK_SIZE / 2:
				vx = (c[1]-mvx) / BLOCK_SIZE
			else:
				vx = (c[1]+mvx) / BLOCK_SIZE

			if mvy < BLOCK_SIZE / 2:
				vy = (c[2]-mvy) / BLOCK_SIZE
			else:
				vy = (c[2]+mvy) / BLOCK_SIZE
			tab_x = np.array([vx])
			tab_y = np.array([vy])
			tab_x = tab_x.astype(int)
			tab_y = tab_y.astype(int)
			if c[0] == 1 and vy >= 0 and vx >= 0:
				all[tab_y, tab_x] = 1
'''
def can_move_sprite(sprite, mouse_x, mouse_y):
	"""Sprawdza, czy wszystkie aktywne bloki figury zmieszczą się w oknie."""
	for c in sprite.cell:
		if c[0] == 1:  # Sprawdzamy tylko wypełnione części klocka
			offset_x, offset_y = sprite.get_offset(c)
			new_x = mouse_x - offset_x
			new_y = mouse_y - offset_y

			if (new_x < 0 or
				new_x + BLOCK_SIZE > SCREEN_WIDTH or
				new_y < 0 or
				new_y + BLOCK_SIZE > SCREEN_HEIGHT):
				return False
	return True
'''



def check_adjacency(block1, block2):
	"""Sprawdza czy dwa bloki są przylegające (dotykają się bokami lub rogami)"""
	blocks1 = block1.get_world_blocks()
	for x1, y1 in blocks1:
		for y2 in range(15):
			for x2 in range(15):
				mvx = x1 % BLOCK_SIZE
				mvy = y1 % BLOCK_SIZE
				if mvx < BLOCK_SIZE / 2:
					vx = int((x1-mvx) / BLOCK_SIZE)
				else:
					vx = int((x1+mvx) / BLOCK_SIZE)

				if mvy < BLOCK_SIZE / 2:
					vy = int((y1-mvy) / BLOCK_SIZE)
				else:
					vy = int((y1+mvy) / BLOCK_SIZE)

				# Sprawdzamy czy bloki są przylegające (różnica nie większa niż rozmiar bloku)
				if block2[y2, x2] == 1:
					dx = abs(x1 - x2 * BLOCK_SIZE)
					dy = abs(y1 - y2 * BLOCK_SIZE)

					# Bloki są przylegające jeśli mają wspólny bok lub róg
					if (dx <= BLOCK_SIZE and  dy <= BLOCK_SIZE) and not (dx == 0 and dy == 0):
						if vx != x2 and vy != y2:
							print(f"vx: {vx}  vy: {vy}")
							print(f"x2: {x2}  y2: {y2}")
							print ("CCCCCCCCCCCCC")
							return True
						elif vx == x2 and vy == y2:
							print(f"2-vx: {vx}  2-vy: {vy}")
							print(f"2-x2: {x2}  2-y2: {y2}")
							continue
	return False

def is_block_adjacent_to_others(block, other_blocks):
	"""Sprawdza czy blok jest przylegający do któregoś z innych bloków"""
	if check_adjacency(block, other_blocks):
		return True
	return False


def main():
	# Inicjalizacja SDL
	if SDL_Init(SDL_INIT_VIDEO) < 0:
		print("1Nie można zainicjalizować SDL:", SDL_GetError())
		return -1

	# Tworzenie okna
	window = SDL_CreateWindow(b"Block Game",
							 SDL_WINDOWPOS_UNDEFINED,
							 SDL_WINDOWPOS_UNDEFINED,
							 SCREEN_WIDTH, SCREEN_HEIGHT,
							 SDL_WINDOW_SHOWN)
	if not window:
		print("2Nie można utworzyć okna:", SDL_GetError())
		SDL_Quit()
		return -1

	# Tworzenie renderera
	renderer = SDL_CreateRenderer(window, -1, SDL_RENDERER_ACCELERATED)
	if not renderer:
		print("3Nie można utworzyć renderera:", SDL_GetError())
		SDL_DestroyWindow(window)
		SDL_Quit()
		return -1

	#sdl2.ext.init()
	try:
		icon = sdl2.ext.load_image("/opt/pietraszczyk/matchingshapes/matchingshapes.png")
		sdl2.SDL_SetWindowIcon(window, icon)
		sdl2.SDL_FreeSurface(icon)
	except FileNotFoundError:
		try:
			icon = sdl2.ext.load_image("./matchingshapes.png")
			sdl2.SDL_SetWindowIcon(window, icon)
			sdl2.SDL_FreeSurface(icon)
		except FileNotFoundError:
			print("Błąd: Nie znaleziono pliku ikony.")
	except Exception as e:
		# sdl2.ext.load_image rzuca SDLError lub inny wyjątek w przypadku uszkodzonego pliku
		print(f"Nie udało się wczytać ikony: {e}")

	sprite = Sprite()
	v=random.randint(0,FIG)
	n=random.randint(0,MAXRAND)
	xx = int((SCREEN_WIDTH / 2) - (2 * BLOCK_SIZE))
	yy = int(SCREEN_HEIGHT  - (4 * BLOCK_SIZE))
	for y in range(4):
		for x in range(4):
			sprite.add([np.array(figure[n][v][y][x]),  xx + (x * BLOCK_SIZE), yy + (y * BLOCK_SIZE), 0, 0])

	xx = int((SCREEN_WIDTH / 2) + (3 * BLOCK_SIZE))
	yy = int(SCREEN_HEIGHT  - (13 * BLOCK_SIZE))
	wall = Sprite()
	for y in range(4):
		for x in range(4):
			wall.add([np.array(figure[3][0][y][x]),  xx + (y * BLOCK_SIZE), yy + (x * BLOCK_SIZE), 0, 0])
	wall.add_to_all()

	is_selected = False
	selected_block = None
	offset_x = 0
	offset_y = 0
	running = True
	clock = SDL_GetTicks()
	accept = True

	while running:
		current_time = SDL_GetTicks()

		event = SDL_Event()
		while SDL_PollEvent(ctypes.byref(event)):
			offset = []
			if event.type == SDL_QUIT:
				running = False

			elif event.type == SDL_MOUSEBUTTONDOWN:
				if event.button.button == SDL_BUTTON_LEFT:
					mouse_x, mouse_y = event.button.x, event.button.y
					blocks = sprite.get_world_blocks()

					for x, y in blocks:
						if (x <= mouse_x <= x + BLOCK_SIZE and
							y <= mouse_y <= y + BLOCK_SIZE):
							is_selected = True
							selected_block = sprite

							# Poprawne obliczanie offsetu dla każdego segmentu z osobna
							for c in selected_block.cell:
								cx, cy = selected_block.get_pos(c)
								offset_x = mouse_x - cx
								offset_y = mouse_y - cy
								selected_block.set_offset(offset_x, offset_y, c)
							break

			elif event.type == SDL_MOUSEBUTTONUP:
				if event.button.button == SDL_BUTTON_LEFT and is_selected:
					# Sprawdzamy czy blok jest przylegający do któregoś z innych bloków
					#if selected_block.is_block_adjacent_to_others(all):
					if is_block_adjacent_to_others(selected_block, all):
						# Dodajemy blok do listy wszystkich bloków
						selected_block.add_to_all()
						# tylko gdy zaparkowano prawidlowo element
						v=random.randint(0,FIG)
						n=random.randint(0,MAXRAND)
					'''
					ret_block = clear_full_rows(all_blocks, SCREEN_WIDTH, SCREEN_HEIGHT)
						if ret_block != None:
							# Sprawdzamy i usuwamy pełne wiersze
							all_blocks = clear_full_rows(all_blocks, SCREEN_WIDTH, SCREEN_HEIGHT)

						# Tworzymy nowy blok na dole
						bottom_block = create_random_block(
							SCREEN_WIDTH // 2 - BLOCK_SIZE // 2,
							SCREEN_HEIGHT - BLOCK_SIZE * 3
						)
						#print("all_blocks:", all_blocks)
						#print("type(all_blocks):", type(all_blocks))
						# Sprawdzamy kolizje z istniejącymi blokami
						if check_block_collision(bottom_block, all_blocks):
							print("KONIEC GRY")
							exit (1)
                        '
                        while check_block_collision(bottom_block, all_blocks):
                            x = random.randint(0, SCREEN_WIDTH - BLOCK_SIZE)
                            y = random.randint(0, SCREEN_HEIGHT - BLOCK_SIZE)
                            bottom_block = create_random_block(x, y)

					else:
						# Jeśli nie są przylegające, nie dodajemy bloku
						pass
					'''

					sprite.del_sprite()
					xx = int((SCREEN_WIDTH / 2) - (2 * BLOCK_SIZE))
					yy = int(SCREEN_HEIGHT  - (4 * BLOCK_SIZE))
					for y in range(4):
						for x in range(4):
							sprite.add([np.array(figure[n][v][y][x]),  xx + (x * BLOCK_SIZE), yy + (y * BLOCK_SIZE), 0, 0])

					is_selected = False
					selected_block = None


			elif event.type == SDL_MOUSEMOTION and is_selected:
				if selected_block:
					mouse_x, mouse_y = event.motion.x, event.motion.y

					# Sprawdzenie możliwości ruchu w poziomie (oś X)
					can_move_x = True
					for c in selected_block.cell:
						if c[0] == 1:
							ox, _ = selected_block.get_offset(c)
							if not (0 <= mouse_x - ox <= SCREEN_WIDTH - BLOCK_SIZE):
								can_move_x = False
								break

					# Sprawdzenie możliwości ruchu w pionie (oś Y)
					can_move_y = True
					for c in selected_block.cell:
						if c[0] == 1:
							_, oy = selected_block.get_offset(c)
							if not (0 <= mouse_y - oy <= SCREEN_HEIGHT - BLOCK_SIZE):
								can_move_y = False
								break

					# Aktualizacja pozycji osobno dla każdej dozwolonej osi
					for c in selected_block.cell:
						cx, cy = selected_block.get_pos(c)
						ox, oy = selected_block.get_offset(c)
						new_x = (mouse_x - ox) if can_move_x else cx
						new_y = (mouse_y - oy) if can_move_y else cy
						selected_block.set_pos(new_x, new_y, c)
			'''
			elif event.type == SDL_MOUSEMOTION and is_selected:
				if selected_block:
					mouse_x, mouse_y = event.motion.x, event.motion.y
					# Przesuwamy cały klocek tylko wtedy, gdy WSZYSTKIE jego części mieszczą się w ekranie
					if can_move_sprite(selected_block, mouse_x, mouse_y):
						for c in selected_block.cell:
							offset_x, offset_y = selected_block.get_offset(c)
							selected_block.set_pos(mouse_x - offset_x, mouse_y - offset_y, c)

			'''
		if current_time - clock > 16:
			clock = current_time

			# Wyczyszczenie ekranu
			SDL_SetRenderDrawColor(renderer, 50, 50, 50, 255)
			SDL_RenderClear(renderer)


			#for l in range(len(sprite.cell)):
				#gameDisplay.blit(sprite.cell[l].getSurface(), (sprite.cell[l].getX(), sprite.cell[l].getY()))
			#print(sprite.cell)
			sprite.draw(renderer, highlight=True)

			SDL_RenderPresent(renderer)

if __name__ == "__main__":
	sys.exit(main())
