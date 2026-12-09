import struct;
from types import SimpleNamespace;
import classes
import pickle
import moves;
import Terminal;
from Terminal import pline, cline;
import time;

with open("./data/pokemon.pkl", "rb") as f:
    data = pickle.load(f);

char = data["charizard"];
venu = data["venusaur"];

#moves.turn(char, venu, 1);
TeamA, TeamB = None, None;
LastAPath, LastBPath = None, None;
MenuBuffer = "";
while(1):
    print(Terminal.size());
    Terminal.clear();
    print(MenuBuffer);
    Terminal.prompt_options(4, ["Load Team A", "Load Team B", "Start Battle", "Exit"]);
    val = None;
    while(1):
        val = Terminal.interact("Please select an option (# or type \"exit\" to exit):", lambda input: None);
        print(val);
        if(val is not None):
            break;
        else:
            pline(-2, ">>! Invalid input")
            pline(-1, ">>  ");
            cline(-1);
            cline(-2);
    try:
        match(val):
            case "1":
                if(TeamA is not None):
                    print("Team A already loaded into memory; update? (y/\033[1;3;4;38;2;0;175;0mn\033[0m)");
                    dec = input("\r\n>> ").lower();
                    match(dec):
                        case "y":
                            print("Reloading Team A");
                        case "n":
                            continue;
                        case _:
                            continue;
                print("Load Team A");
                val = input(f"Please put the file path of the team A file to load {f'(\"{LastAPath}\")' if LastAPath is not None else ''}: ");
                MenuBuffer += "Menu >> Loaded team A\n";
                with open(val if val else LastAPath, "rb") as f:
                    TeamA = pickle.load(f);
                LastAPath = val if val else LastAPath;
                Terminal.clear();
            case "2":
                if(TeamB is not None):
                    print("Team B already loaded into memory; update? (y/\033[1;3;4;38;2;0;175;0mn\033[0m)");
                    dec = input("\r\n>> ").lower();
                    match(dec):
                        case "y":
                            print("Reloading Team B");
                        case "n":
                            continue;
                        case _:
                            continue;
                print("Load Team B");
                val = input(f"Please put the file path of the team B file to load {f'(\"{LastBPath}\")' if LastBPath is not None else ''}: ");
                MenuBuffer += "Menu >> Loaded team B\n";

                with open(val if val else LastBPath , "rb") as f:
                    TeamB = pickle.load(f);
                LastBPath = val if val else LastBPath;
                Terminal.clear();
            case "3":
                print("Start Battle");
                if(TeamA is None or TeamB is None):
                    print("load teams before continuing thanks");
                    continue;
                for _, Pokemon in enumerate(TeamA):
                    print(f"Team A Pokemon: {Pokemon.name} | HP: {Pokemon.stats.CURRHP}/{Pokemon.stats.HP}");
                for _, Pokemon in enumerate(TeamB):
                    print(f"Team B Pokemon: {Pokemon.name} | HP: {Pokemon.stats.CURRHP}/{Pokemon.stats.HP}");
                i = 5;
                while(i > 0):
                    print(f"\rGoing back to main menu in {i} seconds...", end="", flush=True);
                    time.sleep(1);
                    print(".", end="", flush=True);
                    i -= 1;
                Terminal.clear();
            case "4":
                print("Exit");
                Terminal.clear();
                break;
            case _:
                print(f"Invalid input: {val}");
    except Exception as e:
        print(f"Error: {e}");
        break;