import struct;
from types import SimpleNamespace;
import classes
import pickle

#i read your comment on 23.py, you're right
#it was just the fastest way to reason about it
#after thinking I realized I could just
#enum it and then index a 2d based on enums
#i'm going to pickle this away later on to save lines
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

#i would have done this with a class or a table
#but a namespace did it just fine
#i wanted to treat it as a C struct
#(found through a little bit of google)

PreviousMoveLog = SimpleNamespace();
PreviousMoveLog.Effective = None;
PreviousMoveLog.Defender = None;
PreviousMoveLog.Attacker = None;

def Validate(Pok1, Pok2, MoveNumber):
    if(not Pok1 or not Pok2 or not isinstance(Pok1, classes.Pokemon) or not isinstance(Pok2, classes.Pokemon)):
        raise ValueError("Invalid Pokemon parameter passed");
    if(MoveNumber is None or type(MoveNumber) != int or not 1 <= MoveNumber <= 4):
        raise ValueError("Invalid MoveNumber parameter passed");
    if(Pok1.type.value >= len(truth) or Pok2.type.value >= len(truth)):
        raise ValueError("Invalid Pokemon type passed");
    if(Pok1.moves[MoveNumber - 1].type.value >= len(truth)):
        raise ValueError("Invalid move type passed");


   
def ProcessPrototype(Pok1, Pok2, MoveNumber):
    try:
        Validate(Pok1, Pok2, MoveNumber);
    except ValueError as e:
        print(f"Failed to validate: \033[1;38;2;235;50;50m{e}\033[0m");
        return None;

    ## added the move log as a prototype thing for the project,
    ## though what i'm likely to do is to make a class specifically for logging
    ## just to keep this nice and clean - for now, this will do
    ## just some foresight
    PreviousMoveLog.Attacker = Pok1.name;
    PreviousMoveLog.Defender = Pok2.name;

    Move = Pok1.moves[MoveNumber - 1];

    PreviousMoveLog.Effective = truth[Move.type.value][Pok2.type.value] > 1;
    DamageMultiplier = 1;
    DamageMultiplier *= truth[Move.type.value][Pok2.type.value];
    DamageMultiplier *= (
        Pok1.stats.ATK / Pok2.stats.DEF if Move.cat == classes.Category.PHYSICAL else
        Pok1.stats.SPATK / Pok2.stats.SPDEF if Move.cat == classes.Category.SPECIAL else
        0
        );
    DamageMultiplier *= 1 + 0.5 * (Pok1.type == Move.type);


    return (int(DamageMultiplier * Move.power))


structfmt = '@HBBBBBx';
Charizard = classes.Pokemon("Charizard",
classes.Type.FIRE, classes.Stats("Charizard", (
150, 50,
50, 129,
100, 100)), # im gonna fix stats, i wanted to pass a struct for config
            #but realized its probably not worth it
            #the idea was to send a struct and unpack so that it isn't a bunch of ints i pass,
            # but maybe it doesn't really matter so oh well
            # sunk cost theorem right here
[
    classes.Move("Flamethrower", classes.Type.FIRE, 90, classes.Category.SPECIAL),
    classes.Move("Fire Fang", classes.Type.FIRE, 65, classes.Category.PHYSICAL),
    classes.Move("Hyper Beam", classes.Type.NORMAL, 150, classes.Category.SPECIAL),
    classes.Move("Slash", classes.Type.NORMAL, 70, classes.Category.PHYSICAL)
]);

Venusaur = classes.Pokemon("Venusaur",
classes.Type.GRASS, classes.Stats("Venusaur", (273, 75,68, 129,63, 52)),
[
    classes.Move("Vine Whip", classes.Type.GRASS, 45, classes.Category.PHYSICAL),
    classes.Move("Razor Leaf", classes.Type.GRASS, 55, classes.Category.PHYSICAL),
    classes.Move("Solar Beam", classes.Type.GRASS, 120, classes.Category.SPECIAL),
    classes.Move("Tackle", classes.Type.NORMAL, 40, classes.Category.PHYSICAL)
]);

   
#damage = ProcessPrototype(Charizard, Venusaur, 1);
#if(not damage is None):
##    print(f"{PreviousMoveLog.Attacker} attacked {PreviousMoveLog.Defender} for {damage} HP!");
 #   if(PreviousMoveLog.Effective):
 #       print("It was super effective!");

with open("./data/pokemon.pkl", "rb") as f:
    data = pickle.load(f);

char = data["charizard"];
venu = data["venusaur"];

damage = ProcessPrototype(char, venu, 1);
if(not damage is None):
    print(f"{PreviousMoveLog.Attacker} attacked {PreviousMoveLog.Defender} for {damage} HP!");
    if(PreviousMoveLog.Effective):
        print("It was super effective!");