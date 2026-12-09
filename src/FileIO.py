import pickle;
import classes;
from String import String, Style;
from truths import Moves, Pokemon, PokemonTypes;

def __clean_file_path(FilePath: str = None):
    if(FilePath is None):
        raise ValueError("Failure to resolve filepath");
    buffer = "";
    i: int = 0;
    for i in range(len(FilePath)):
        if(FilePath[i] != "\"" and FilePath[i] != "\'"):
            buffer += FilePath[i]
            i += 1;

    return buffer;

def load_pickle(FilePath):
    return pickle.load(open(FilePath, "rb"));

def resolve_pokemon(Name, **kwargs):
    BaseStats = Pokemon[Name] if Name in Pokemon else None;
    if(BaseStats is None):
        raise ValueError("Invalid pokemon.");
    MoveNames = kwargs.get("MoveNames");
    MoveTable = [];
    for MoveName in MoveNames:
        if MoveName not in Moves:
            print(MoveName);
            raise ValueError("Invalid move.");
        MoveTable.append(Moves.get(MoveName));
    return classes.Pokemon(Name, PokemonTypes.get(Name),
    classes.Stats(Name, tuple(int(a) for a in kwargs.get("EVs"))),
    MoveTable
    );

def load_csv(FilePath):
    Team = []
    with open(FilePath, "r", encoding="utf-8") as f:
        for line in f.readlines():
            line = line.rstrip("\r\n");
            tokens = line.split(",");
            name = tokens[0];
            movenames = tokens[7:];
            Team.append(resolve_pokemon(name, MoveNames=movenames, EVs=tokens[1:7]));
    return Team;

           
def load_file(FilePath: str = None):
    try:
        FilePath = __clean_file_path(FilePath);
        ext = FilePath[-3:];
        match(ext):
            case "pkl":
                return load_pickle(FilePath);
            case "csv":
                return load_csv(FilePath);
            case _:
                raise OSError("Unsupported file type");
    except Exception as e:
        print(f"Failed to load file: \r\n\t{
            String.new(str(e), 
                Style.COLORED | Style.BOLD | Style.UNDERLINE,
                (230, 0, 0)).value
            }");
        return;

load_file("\"./data/teamA.csv\"");