import classes;
import struct
import pickle # placeholder
from enum import Enum, auto;
#temp

class Type(Enum):
    @staticmethod
    def _generate_next_value_(name, start, count, last):
        return count;
    GRASS = auto();
    FIRE = auto();
    WATER = auto();
    ELECTRIC = auto();
    GROUND = auto();
    FIGHTING = auto();
    GHOST = auto();
    NORMAL = auto();
    PSYCHIC = auto();

class Category(Enum):
    @staticmethod
    def _generate_next_value_(name, start, count, last):
        return count + 1;
    PHYSICAL = auto();
    SPECIAL = auto();

class Stats:
    HP: int = None;
    CURRHP: int = None;
    ATK: int = None;
    DEF: int = None;
    SPATK: int = None;
    SPDEF: int = None;
    SPD: int = None;
    def __init__(self, name, tup):
        base = stats[name];
        self.HP = base[0] * 4 + tup[0];
        self.CURRHP = self.HP;
        self.ATK = base[1] + tup[1];
        self.DEF = base[2] + tup[2];
        self.SPATK = base[3] + tup[3];
        self.SPDEF = base[4] + tup[4];
        self.SPD = base[5] + tup[5];

class Move:
    name: str = None;
    type: Type = None;
    power: int = None;
    cat: Category = None;

    def __init__(self, name: str, _type: Type, power: int, cat: str):
        if(not name or not _type or not power or not cat):
            raise ValueError("failed to initialize Move class; values not properly passed to __init__");
        self.name = name;
        self.type = _type;
        self.power = power;
        self.cat = cat;

from truths import Pokemon as stats;

class Pokemon:
    name: str = None;
    type: Type = None;
    stats: Stats = None;
    moves: list[Move] = None;
   
    def __init__(self, name: str, _t: str, stats: Stats, moves: list):
        if(not name or not _t or not stats or not moves or len(moves) != 4):
            raise ValueError("did not initialize Pokemon class; values not properly passed to __init__");
        self.name = name;
        self.type = _t;
        self.stats = stats;
        self.moves = moves;