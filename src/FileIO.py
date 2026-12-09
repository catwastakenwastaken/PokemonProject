import pickle;

def __clean_file_path(FilePath: str = None):
    if(FilePath is None):
        raise ValueError("Invalid filepath to clean.");
    buffer = "";
    i: int = 0;
    for i in range(len(FilePath)):
        if(FilePath[i] != "\"" and FilePath[i] != "\'"):
            buffer += FilePath[i];
        i += 1;
    return buffer;

def load_file(FilePath: str = None):
    try:
        FilePath = __clean_file_path(FilePath);
                    ext = FilePath[-3:];
            print(ext)
        with open(FilePath, "r") as f:
            match(ext):
                case "pkl":
                    print("Pickle")
                case "csv":
                    print("Comma separated values");
                case _:
                    print("Unsupported file type");
    except:
        pass;

load_file("\"./data/teamA.csv\"");