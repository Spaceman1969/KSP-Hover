def cursor_move(n, direction):
    if direction == 'up': 
        print(f"\033[{n}F \033[?25l")
    elif direction == 'down':
        print(f"\033[{n}B \033[?25h")
