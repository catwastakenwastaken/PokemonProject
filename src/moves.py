from types import SimpleNamespace;
import classes;

truth = [
    [0.5, 0.5, 2, 1, 2, 1, 1, 1, 1],
    [2, 0.5, 0.5, 1, 1, 1, 1, 1, 1],
    [0.5, 2, 0.5, 1, 2, 1, 1, 1, 1],
    [0.5, 1, 2, 0.5, 0, 1, 1, 1, 1],
    [0.5, 2, 1, 2, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 1, 1, 0, 2, 0.5],
    [1, 1, 1, 1, 1, 1, 2, 0, 2],
    [1, 1, 1, 1, 1, 1, 0, 1, 1],
    [1, 1, 1, 1, 1, 2, 1, 1, 0.5]
    ];

# in progress
def validate(Pok1, Pok2, MoveNumber):
    if(not Pok1 or not Pok2 or not isinstance(Pok1, classes.Pokemon) or not isinstance(Pok2, classes.Pokemon)):
        raise ValueError("Invalid Pokemon parameter passed");
    if(MoveNumber is None or type(MoveNumber) != int or not 1 <= MoveNumber <= 4):
        raise ValueError("Invalid MoveNumber parameter passed");
    if(Pok1.type.value >= len(truth) or Pok2.type.value >= len(truth)):
        raise ValueError("Invalid Pokemon type passed");
    if(Pok1.moves[MoveNumber - 1].type.value >= len(truth)):
        raise ValueError("Invalid move type passed");


MoveBuffer = SimpleNamespace(
    Attacker: classes.Pokemon = None,
    Defender: classes.Pokemon = None,
    Move: classes.Move = None,
    HitDmg: int = 0,
    Effectiveness: float = 0
);
#pass (for now)
def log_move(Attacking, Defending, Move):
    pass;

def process_move(Pok1, Pok2, MoveNumber):
    try:
        validate(Pok1, Pok2, MoveNumber);
    except ValueError as e:
        print(f"Failed to validate: \033[1;38;2;235;50;50m{e}\033[0m");
        return None;

    Move = Pok1.moves[MoveNumber - 1];

    DamageMultiplier = 1;
    DamageMultiplier *= truth[Move.type.value][Pok2.type.value];
    DamageMultiplier *= (
        Pok1.stats.ATK / Pok2.stats.DEF if Move.cat == classes.Category.PHYSICAL else
        Pok1.stats.SPATK / Pok2.stats.SPDEF if Move.cat == classes.Category.SPECIAL else
        0
        );
    DamageMultiplier *= 1 + 0.5 * (Pok1.type == Move.type);


    return (int(DamageMultiplier * Move.power));

def turn(Pok1, Pok2, MoveNumber):
    Damage = process_move(Pok1, Pok2, MoveNumber);
    if(Damage is None):
        return None;
    
    Pok2.stats.CURRHP = max(Pok2.stats.CURRHP - Damage, 0);
    log_move(Pok1, Pok2, Pok1.moves[MoveNumber - 1]);
    print(f"{Pok1.name} attacked {Pok2.name} for {Damage} HP!");
    print(f"{Pok2.name} has {Pok2.stats.CURRHP} HP left!");
