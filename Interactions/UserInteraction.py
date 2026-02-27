def message_user(msg):
    print(msg)


def text_user(msg):
    # Do some checks to see if this passes a twilo filter
    if True:
        print("#### Imagine this was a text message ####")
        print(msg)


def get_user_input(msg):
    user_input = input(msg)
    return user_input
