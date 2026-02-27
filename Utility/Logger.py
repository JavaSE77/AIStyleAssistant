# Yes, I know python has a built-in logger. No I'm not using it. Sorry
DEBUG = True
LOG_AI_RESPONSES = True
DEBUG_HEADER = "DEBUG "
ERROR = True
ERROR_HEADER = "ERROR "


def log(msg):
    if DEBUG:
        print(DEBUG_HEADER + msg)


def log_error(msg):
    if ERROR:
        print(ERROR_HEADER + msg)


def log_responses(msg):
    if LOG_AI_RESPONSES:
        print(msg)
