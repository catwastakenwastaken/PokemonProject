from enum import IntFlag, auto;

class Style(IntFlag):
    NONE = 0;
    BOLD = auto();
    ITALIC = auto();
    UNDERLINE = auto();
    STRIKETHROUGH = auto();
    COLORED = auto(); # rgb only

lookup = {
    Style.BOLD: "1",
    Style.ITALIC: "3",
    Style.UNDERLINE: "4",
    Style.STRIKETHROUGH: "9",
    Style.COLORED: "38;2"
}

def class_helper(style: int = None, color: (int, int, int) = None):
    if(style is None or (color is None and style & Style.COLORED)):
        return;
    r, g, b = color if color is not None else (255, 255, 255);
    if(not isinstance(style, Style) or not isinstance(style, int)):
        raise TypeError(f"Expected an integer, got {type(style).__name__}");

    composite = Style(style);
    stylestr = ";".join([lookup[s] for s in Style if s in composite]);
    return f"\033[{stylestr}{f";{r};{g};{b}" if composite & Style.COLORED else ""}m";

class String:
    def __init__(self):
        raise TypeError("Cannot instantiate directly; use factory .new() or .from_string() method(s)");
    
    #classmethod
    def from_string(cls, _val: str = ""):
        if not isinstance(_val, str):
            raise TypeError(f"Expected a string, got {type(_val).__name__}");
        instance = object.__new__(cls);
        instance.val = _val;
        return instance;

    @classmethod
    def new(cls, _val: str = "", style: int | IntFlag = None, color: (int, int, int) | None = (255, 255, 255)):
        if not isinstance(_val, str):
            raise TypeError(f"Expected a string, got {type(_val).__name__}");
        if(color and not style & Style.COLORED):
            print("Color specified, but Style does not include COLORED; instantiating with (255, 255, 255)");
        instance = object.__new__(cls);
        instance.__val = _val;
        instance.style = class_helper(style, color);
        instance.value = f"{instance.style}{instance.__val}\033[0m" if instance.style is not None else instance.__val;
        return instance;
    def to_color(cls, color: (int, int, int) = (255, 255, 255)):
        r, g, b = color;
        cls.style = cls.style.split("m", 1)[0] + f";{lookup[Style.COLORED]};{r};{g};{b}m" if "38;2" not in cls.style else f"{cls.style.split("38;2;", 1)[0]}38;2;{r};{g};{b}m";
        cls.value = f"{cls.style}{cls.__val}\033[m";
        return cls;

print(String.new("Hello, world!", Style.BOLD | Style.ITALIC, (255, 0, 0)).to_color((255, 255, 0)).value);