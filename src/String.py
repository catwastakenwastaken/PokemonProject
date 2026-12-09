from enum import IntFlag, auto;

class Style(IntFlag):
    NULL = 0;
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
};

ANSI = {
    "Stub1": "\033[",
    "Stub2": "\033[0m"
};

def format_ansi(*args):
    return "".join(str(a) for a in args) + ANSI["Stub2"];

class String:
    def __init__(self):
        raise TypeError("Cannot instantiate directly; use factory .new() or .from_string() method(s)");
    
    @staticmethod
    def closure():
        lsColor = None;
        lsStyle = None;

        def __style_constructor(New, *args, **kwargs,):
            nonlocal lsColor, lsStyle;
            clflag = True;
            if(New is None and lsStyle is None):
                raise ValueError("__style_constructor: no provided style");
            elif(not isinstance(New, Style) and not isinstance(lsStyle, Style)
                and type(New) is not int):
                raise TypeError("__style_constructor: incorrect style format");
            
            _Style = New if New is not None else lsStyle;
            
            if(kwargs.get("Color") is not None or (len(args) > 0 and args[0] is not None)):
                r, g, b = kwargs.get("Color") if len(kwargs) > 0 else args[0];
            elif(lsColor is not None):
                r, g, b = lsColor;
            else:
                clflag = False;
            
            FlagTree = Style(_Style);
            Proto = ";".join([lookup[s] for s in Style if s in FlagTree]);

            lsColor = (r, g, b);
            lsStyle = _Style;

            if(clflag):
                return ANSI["Stub1"] + f"{Proto};{r};{g};{b}m";
            else:
                return ANSI["Stub1"] + f"{Proto}m";
        
        return __style_constructor;

    _style_constructor = None;
    
    @classmethod
    def from_string(cls, _val: str = ""):
        if not isinstance(_val, str):
            raise TypeError(f"Expected a string, got {type(_val).__name__}");
        cls = object.__new__(cls);
        cls.val = _val;
        cls._style_constructor = cls.closure();
        return cls;

    def set_property(cls, property: Style = None, value: any = None):
        if(property == None or value == None):
            raise TypeError("Failed to set property; property or value is invalid");
        
        pass;

    @classmethod
    def new(cls, _val: str = "", style: int | IntFlag = None, color: (int, int, int) | None = None):
        cls = object.__new__(cls);
        cls._style_constructor = cls.closure();
        if not isinstance(_val, str):
            raise TypeError(f"Expected a string, got {type(_val).__name__}");
        style = style if style is not None else Style.NULL
        if(color and not style & Style.COLORED):
            print("Color specified, but property COLOR is not defined in Style; instantiating with color (255, 255, 255) by default");
            color = (255, 255, 255);
        cls.__val = _val;
        cls.style = cls._style_constructor(style, color);
        cls.__style = style;
        cls.value = format_ansi(
            cls.style,
            cls.__val
        );
        return cls;

    def to_color(cls, color: (int, int, int) = (255, 255, 255)):
        cls.style = cls._style_constructor(cls.__style | Style.COLORED, color);
        cls.__style = cls.__style | Style.COLORED;
        cls.value = format_ansi(
            cls.style,
            cls.__val
        );
        return cls;

    def bold(cls):
        cls.__style = cls.__style | Style.BOLD;
        cls.style = cls._style_constructor(cls.__style);
        cls.value = format_ansi(
            cls.style,
            cls.__val
        );
        return cls;

    def italicize(cls):
        cls.__style = cls.__style | Style.ITALIC;
        cls.style = cls._style_constructor(cls.__style);
        cls.value = format_ansi(
            cls.style,
            cls.__val
        );
        return cls;

print(
String.new("Hello, world!", 
None, 
None
).to_color(
    (255, 255, 150)
).bold().italicize().value
);

print(
    String.new("Goodbye, world!",
    Style.ITALIC | Style.BOLD,
    None
    ).to_color(
        (255, 0, 0)
    ).italicize().value
)