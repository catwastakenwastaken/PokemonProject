import struct;
from types import SimpleNamespace;
import classes
import pickle
import moves;
import Terminal;
import time;

with open("./data/pokemon.pkl", "rb") as f:
    data = pickle.load(f);

char = data["charizard"];
venu = data["venusaur"];

#moves.turn(char, venu, 1);
TeamA, TeamB = None, None;
while(1):
    Terminal.clear();
    Terminal.prompt_options(4, ["Load Team A", "Load Team B", "Start Battle", "Exit"]);
    val = input();
    try:
        match(val):
            case "1":
                print("Load Team A");
                val = input("Please put the file path of the team A file to load: ");

                with open(val, "rb") as f:
                    TeamA = pickle.load(f);
                Terminal.clear();
            case "2":
                print("Load Team B");
                val = input("Please put the file path of the team B file to load: ");

                with open(val, "rb") as f:
                    TeamB = pickle.load(f);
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