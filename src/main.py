import classes
from String import String;
import Battle;
import FileIO;
#moves.turn(char, venu, 1);
TeamA, TeamB = None, None;
LastAPath, LastBPath = None, None;
while(1):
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

BattleOver: bool = False;

TeamA = None;
TeamACurrPok = 0;
TeamB = None;
TeamBCurrPok = 0;

while(1):
    print("""Please select an option from the below options:
    [1] Load Team A
    [2] Load Team B
    [3] Start Battle
    [4] Exit""");
    Answer = input("\r\n>>");
    match(Answer):
        case "1":
            if(TeamA is not None):
                print(f"Team A is already loaded into memory. Update? (y/{String.from_string("n").to_color((0,175,0)).bold()})");
                match(input("\r\n").lower()):
                    case 'y':
                        print("Reloading team A...");
                    case _:
                        continue;
            FileData = None;
            while(FileData is None):
                print("Please input the filepath you wish to load from:");
                FileData = FileIO.load_file(input(" "));
            print("Loaded Team A");
            TeamA = FileData;
        case "2":
            if TeamB is not None:
                print(
                    f"Team B is already loaded into memory. Update? (y/{String.from_string("n").to_color((0, 175, 0)).bold()})");
                match input("\r\n").strip().lower():
                    case "y":
                        print("Reloading team B...")
                    case _:
                        continue
            FileData = None
            while FileData is None:
                print("Please input the filepath you wish to load from:")
                FileData = FileIO.load_file(input(" ").strip())
            TeamB = FileData
            print("Loaded Team B")
        case "3":
            CurrTeam = False;
            while(not BattleOver):
                Team = TeamA if not CurrTeam else TeamB;
                OtherTeam = TeamA if CurrTeam else TeamB;
                print(f"Player {"A" if not CurrTeam else "B"}");
                CurrPok = Team[TeamACurrPok if not CurrTeam else TeamBCurrPok];
                OtherPok = OtherTeam[TeamACurrPok if CurrTeam else TeamBCurrPok];
                _t = max(0, min(1, 1 - CurrPok.stats.CURRHP / CurrPok.stats.HP));
                print(f"""Your current pokemon is {CurrPok.name} [{CurrPok.type.name}]
                The pokemon currently has {String.from_string(f"[{CurrPok.stats.CURRHP} / {CurrPok.stats.HP}]").to_color((round(_t) * 255, round(1 - _t) * 255, 0)).value} HP.
                You are currently fighting {OtherPok.name} {[OtherPok.type.name]} who has {OtherPok.stats.CURRHP} / {OtherPok.stats.HP} HP""");
                DefenderHP = Battle.turn(CurrPok, OtherPok, int(input(f"""Please select a move:
                1: {CurrPok.moves[0].name}
                2: {CurrPok.moves[1].name}
                3: {CurrPok.moves[2].name}
                4: {CurrPok.moves[3].name}
                """)))
                if(DefenderHP < 1): 
                    TeamACurrPok += 1 if CurrTeam else 0
                    TeamBCurrPok += 1 if not CurrTeam else 0;
                if(TeamACurrPok > 3 or TeamBCurrPok > 3):
                    BattleOver = True;
                CurrTeam = not CurrTeam;
            print("Battle is over.");
            print(f"Team {"B" if not CurrTeam else "A"} won.");
        case "4":
            break;
        case _:
            print("Unrecognized input");