# PgZero game with explicit builtins import to satisfy linters (Pylance)
from pgzero.builtins import Actor, keyboard, mouse, sounds, music, keys
# screen is provided automatically by PgZero at runtime
from pygame import Rect
import math
import random

TITLE = "Sprite Quest"
WIDTH = 900
HEIGHT = 520

STATE_MENU = "menu"
STATE_GAME = "game"
STATE_GAME_OVER = "game_over"

state = STATE_MENU
audio_enabled = True

BTN_START = Rect((WIDTH // 2 - 110, 190), (220, 55))
BTN_AUDIO = Rect((WIDTH // 2 - 110, 260), (220, 55))
BTN_EXIT = Rect((WIDTH // 2 - 110, 330), (220, 55))


def clamp(v, a, b):
    return max(a, min(b, v))


def play_sound(name):
    if audio_enabled:
        getattr(sounds, name).play()


def start_music():
    if audio_enabled:
        # Mantido do seu jeito (você disse que só assim abriu o jogo)
        music.play("bgm.wav")
        music.set_volume(0.6)


def stop_music():
    music.stop()


class SpriteAnimator:
    def __init__(self, idle_frames, walk_frames, fps=8):
        self.idle_frames = idle_frames
        self.walk_frames = walk_frames
        self.fps = fps
        self.timer = 0.0
        self.frame = 0
        self.walking = False

    def set_walking(self, w):
        if w != self.walking:
            self.walking = w
            self.timer = 0.0
            self.frame = 0

    def update(self, dt):
        frames = self.walk_frames if self.walking else self.idle_frames
        self.timer += dt
        step = 1 / self.fps
        if self.timer >= step:
            self.timer -= step
            self.frame = (self.frame + 1) % len(frames)
        return frames[self.frame]


class Hero:
    def __init__(self, pos):
        self.actor = Actor("hero_idle_0", pos=pos)
        self.speed = 220
        self.target = None
        self.hp = 3
        self.anim = SpriteAnimator(
            [f"hero_idle_{i}" for i in range(4)],
            [f"hero_walk_{i}" for i in range(6)],
            10,
        )

    def set_target(self, pos):
        self.target = pos
        play_sound("click")

    def hit(self):
        self.hp -= 1
        play_sound("hit")

    def update(self, dt):
        if not self.target:
            self.anim.set_walking(False)
            self.actor.image = self.anim.update(dt)
            return

        dx = self.target[0] - self.actor.x
        dy = self.target[1] - self.actor.y
        dist = math.hypot(dx, dy)
        if dist < 5:
            self.target = None
            self.anim.set_walking(False)
        else:
            self.anim.set_walking(True)
            self.actor.x += (dx / dist) * self.speed * dt
            self.actor.y += (dy / dist) * self.speed * dt

        self.actor.x = clamp(self.actor.x, 35, WIDTH - 35)
        self.actor.y = clamp(self.actor.y, 45, HEIGHT - 35)
        self.actor.image = self.anim.update(dt)


class Enemy:
    def __init__(self, zone):
        self.zone = zone
        self.actor = Actor(
            "enemy_idle_0",
            pos=(
                random.randint(zone.left + 40, zone.right - 40),
                random.randint(zone.top + 40, zone.bottom - 40),
            ),
        )
        ang = random.random() * math.tau
        self.vx = math.cos(ang)
        self.vy = math.sin(ang)
        self.speed = random.randint(90, 140)
        self.anim = SpriteAnimator(
            [f"enemy_idle_{i}" for i in range(4)],
            [f"enemy_walk_{i}" for i in range(6)],
            9,
        )

    def update(self, dt):
        self.anim.set_walking(True)
        self.actor.x += self.vx * self.speed * dt
        self.actor.y += self.vy * self.speed * dt

        if self.actor.x < self.zone.left or self.actor.x > self.zone.right:
            self.vx *= -1
        if self.actor.y < self.zone.top or self.actor.y > self.zone.bottom:
            self.vy *= -1

        self.actor.image = self.anim.update(dt)

    def touches(self, other):
        return self.actor.colliderect(other)


play_area = Rect((20, 20), (WIDTH - 40, HEIGHT - 40))
zones = [
    Rect((70, 70), (250, 170)),
    Rect((580, 80), (260, 180)),
    Rect((300, 290), (300, 160)),
]

hero = None
enemies = []
invuln = 0.0


def reset_game():
    global hero, enemies, invuln, state
    hero = Hero((WIDTH // 2, HEIGHT // 2))
    enemies = []
    for z in zones:
        enemies.append(Enemy(z))
        enemies.append(Enemy(z))
    invuln = 0.0
    state = STATE_GAME
    start_music()


def draw():
    screen.clear()
    screen.draw.filled_rect(play_area, (18, 18, 22))
    screen.draw.rect(play_area, (60, 60, 70))

    if state == STATE_MENU:
        screen.draw.text("SPRITE QUEST", center=(WIDTH // 2, 110), fontsize=64)
        draw_button(BTN_START, "Start")
        draw_button(BTN_AUDIO, "Music: ON" if audio_enabled else "Music: OFF")
        draw_button(BTN_EXIT, "Exit")
        return

    if state == STATE_GAME:
        for e in enemies:
            e.actor.draw()
        if invuln <= 0 or int(invuln * 10) % 2 == 0:
            hero.actor.draw()
        screen.draw.text(f"HP: {hero.hp}", topleft=(30, 25))
        return

    if state == STATE_GAME_OVER:
        screen.draw.text("GAME OVER", center=(WIDTH // 2, HEIGHT // 2 - 30), fontsize=72)
        screen.draw.text(
            "Click to restart  |  Press R",
            center=(WIDTH // 2, HEIGHT // 2 + 30),
            fontsize=36,
        )


def draw_button(rect, text):
    screen.draw.filled_rect(rect, (50, 50, 70))
    screen.draw.rect(rect, (150, 150, 180))
    screen.draw.text(text, center=rect.center, fontsize=28)


def update(dt):
    global invuln, state
    if state != STATE_GAME:
        return

    hero.update(dt)
    for e in enemies:
        e.update(dt)

    if invuln > 0:
        invuln -= dt
        return

    for e in enemies:
        if e.touches(hero.actor):
            hero.hit()
            invuln = 1.0
            if hero.hp <= 0:
                state = STATE_GAME_OVER
                stop_music()


def on_mouse_down(pos):
    global audio_enabled, state

    # ✅ Reiniciar no clique quando estiver no GAME OVER
    if state == STATE_GAME_OVER:
        reset_game()
        return

    if state == STATE_MENU:
        if BTN_START.collidepoint(pos):
            reset_game()
        elif BTN_AUDIO.collidepoint(pos):
            audio_enabled = not audio_enabled
            if audio_enabled:
                start_music()
            else:
                stop_music()
        elif BTN_EXIT.collidepoint(pos):
            raise SystemExit
    elif state == STATE_GAME and play_area.collidepoint(pos):
        hero.set_target(pos)


def on_key_down(key):
    # ✅ Reiniciar no R quando estiver no GAME OVER
    if state == STATE_GAME_OVER and key == keys.R:
        reset_game()