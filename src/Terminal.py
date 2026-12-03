import os;

def clear():
    os.system('cls' if os.name == 'nt' else 'clear');

def prompt_options(Length: int, Prompts : list[str]):
    Terminal = os.get_terminal_size();

    print(f"\033[{Terminal.lines}H\033[2K[[1 Load Team A]] [[2 Load Team B]] [[3 Start Battle]] [[4 Exit]]", end="", flush=True);
