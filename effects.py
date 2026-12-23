# ------------------
"""총알이 닿은 지점의 불꽃과 적이 파괴된 자리의 폭발."""
from math import hypot

import pygame

from entities import load_animation, load_frame


HIT_DURATION = 10  # 타격 효과를 표시할 게임 프레임 수
EXPLOSION_DURATION = 24  # 폭발 효과를 표시할 게임 프레임 수
EXPLOSION_DELAY = 4  # 총알 명중 후 폭발까지 기다리는 프레임 수


def _load_frames(name, size):
    # 가로 한 줄에서 완전한 정사각형 프레임의 좌표만 만든다.
    width, side = load_frame(name).get_size()
    areas = tuple((i * side, 0, side, side) for i in range(width // side))
    if not areas:
        return ()
    return load_animation(name, areas, size / side)


class Effect(pygame.sprite.Sprite):
    """그림을 한 번 재생하고 그룹에서 제거한다."""

    _blank = pygame.Surface((1, 1), pygame.SRCALPHA)

    def __init__(self, center, frames, duration, delay=0):
        super().__init__()
        frames = frames or (self._blank,)  # 완전한 프레임이 없으면 투명하게 처리한다.
        self.frames = frames
        self.duration = duration
        self.age = -delay
        self.rect = frames[0].get_rect(center=center)
        self.image = self._blank if delay else frames[0]

    def update(self):
        self.age += 1
        if self.age < 0:
            return
        if self.age >= self.duration:
            self.kill()
            return
        # 시트의 그림 수가 달라도 전체 재생 시간은 일정하게 유지한다.
        index = self.age * len(self.frames) // self.duration
        self.image = self.frames[index]


class HitEffect(Effect):
    def __init__(self, center):
        super().__init__(center, _load_frames("hit_effects.png", 50), HIT_DURATION)


class Explosion(Effect):
    def __init__(self, enemy_rect, delay=0):
        size = round(hypot(*enemy_rect.size) * 1.5)
        frames = _load_frames("explosion_effects.png", size)
        super().__init__(enemy_rect.center, frames, EXPLOSION_DURATION, delay)
# ------------------
