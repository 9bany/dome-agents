# -*- coding: utf-8 -*-
import logging
import os
import sys
import time

__tz = time.strftime('%z')
blue = '\033[34m'
reset = '\033[0m'
FORMATTER = logging.Formatter(
    f"[{blue}%(asctime)s.%(msecs)03d{__tz}{reset}] {{{blue}%(name)s{reset}:%(lineno)d}} %(levelname)s — %(message)s",
    datefmt="%Y-%m-%dT%H:%M:%S")


def get_console_handler():
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(FORMATTER)
    return console_handler


def get_logger(logger_name):
    from core.config import Config
    logger_name = os.path.basename(logger_name)
    logger = logging.getLogger(logger_name)
    logger.setLevel(logging.getLevelName(Config().app_config.log_level))
    logger.addHandler(get_console_handler())
    logger.propagate = False
    return logger
