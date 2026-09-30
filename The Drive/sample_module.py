import random

feet_in_mile = 5280
miles_in_kilometers = 0.621371

kicks = ["Front Kick", "Back Kick", "Tornado Kick", "Round Kick", "Ax Kick", "Spinning Heel Kick"]


def get_file_ext(filename):
    return filename[filename.index(".") + 1:]


def roll_dice(num):
    return random.randint(1, num)
