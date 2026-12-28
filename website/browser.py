"""Runs a project inside a web page. play.html loads this file, not you.

A web page can only redraw while Python is paused, so a normal `while` loop
would freeze it. Here the pygame functions that end a frame or wait are swapped
for ones that pause Python, so projects need no changes to run online.
"""

import asyncio
import os
import runpy
import time
import traceback

os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"

import pygame
from js import requestAnimationFrame
from pyodide.ffi import create_once_callable, run_sync


def wait_for_next_frame():
    frame = asyncio.get_running_loop().create_future()
    requestAnimationFrame(create_once_callable(lambda _: frame.set_result(None)))
    run_sync(frame)


def wait(milliseconds):
    run_sync(asyncio.sleep(milliseconds / 1000))
    return milliseconds


class Clock:
    """Does the same as pygame.time.Clock."""

    def __init__(self):
        self._last = time.perf_counter()
        self._time = 0
        self._raw_time = 0

    def tick(self, framerate=0):
        self._raw_time = (time.perf_counter() - self._last) * 1000
        if framerate:
            left = 1000 / framerate - self._raw_time
            # Browsers can't wait for just a millisecond or two
            if left > 2:
                wait(left)
        now = time.perf_counter()
        self._time = (now - self._last) * 1000
        self._last = now
        return round(self._time)

    tick_busy_loop = tick

    def get_time(self):
        return round(self._time)

    def get_rawtime(self):
        return round(self._raw_time)

    def get_fps(self):
        return 1000 / self._time if self._time else 0.0


def then_wait(draw):
    def draw_and_wait(*args, **kwargs):
        draw(*args, **kwargs)
        wait_for_next_frame()

    return draw_and_wait


pygame.display.flip = then_wait(pygame.display.flip)
pygame.display.update = then_wait(pygame.display.update)
pygame.time.Clock = Clock
pygame.time.wait = wait
pygame.time.delay = wait


def run(module):
    """Run a project. Returns False if it stopped with an error."""
    try:
        runpy.run_module(module, run_name="__main__")
    except SystemExit:
        pass
    except BaseException as error:
        # Leave out the lines about this file, so the error starts in the project
        ours = (__file__, "<frozen runpy>")
        where = error.__traceback__
        while where and where.tb_frame.f_code.co_filename in ours:
            where = where.tb_next
        traceback.print_exception(error.with_traceback(where))
        return False
    return True
