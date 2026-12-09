import classes
from String import String;
import Battle;
import FileIO;
#moves.turn(char, venu, 1);
## just commmented out some dead code here because i forgot to delete it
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
