import pickle;
import classes;

moves = {
    "Vine Whip": classes.Move("Vine Whip", classes.Type.GRASS, 60, classes.Category.PHYSICAL),
    "Solarbeam": classes.Move("Solarbeam", classes.Type.GRASS, 90, classes.Category.SPECIAL),
    "Flamethrower": classes.Move("Flamethrower", classes.Type.FIRE, 90, classes.Category.SPECIAL),
    "Fire Punch": classes.Move("Fire Punch", classes.Type.FIRE, 75, classes.Category.PHYSICAL),
    "Hydro Pump": classes.Move("Hydro Pump", classes.Type.WATER, 90, classes.Category.SPECIAL),
    "Waterfall": classes.Move("Waterfall", classes.Type.WATER, 80, classes.Category.PHYSICAL),
    "Thunderbolt": classes.Move("Thunderbolt", classes.Type.ELECTRIC, 90, classes.Category.SPECIAL),
    "ThunderPunch": classes.Move("ThunderPunch", classes.Type.ELECTRIC, 75, classes.Category.PHYSICAL),
    "Earthquake": classes.Move("Earthquake", classes.Type.GROUND, 95, classes.Category.PHYSICAL),
    "Earth Power": classes.Move("Earth Power", classes.Type.GROUND, 80, classes.Category.SPECIAL),
    "Close Combat": classes.Move("Close Combat", classes.Type.FIGHTING, 95, classes.Category.PHYSICAL),
    "Aura Sphere": classes.Move("Aura Sphere", classes.Type.FIGHTING, 80, classes.Category.SPECIAL),
    "Shadow Ball": classes.Move("Shadow Ball", classes.Type.GHOST, 80, classes.Category.SPECIAL),
    "Shadow Claw": classes.Move("Shadow Claw", classes.Type.GHOST, 75, classes.Category.PHYSICAL),
    "Body Slam": classes.Move("Body Slam", classes.Type.NORMAL, 80, classes.Category.PHYSICAL),
    "Hyper Beam": classes.Move("Hyper Beam", classes.Type.NORMAL, 90, classes.Category.SPECIAL),
    "Psychic": classes.Move("Psychic", classes.Type.PSYCHIC, 90, classes.Category.SPECIAL),
    "Psycho Cut": classes.Move("Psycho Cut", classes.Type.PSYCHIC, 80, classes.Category.PHYSICAL),
}

stats = {
    "Venusaur": (80, 82, 83, 100, 100, 80),
    "Charizard": (78, 84, 78, 109, 85, 100),
    "Blastoise": (79, 83, 100, 85, 105, 78),
    "Pikachu": (70, 90, 65, 95, 68, 98),
    "Nidoking": (81, 92, 77, 85, 75, 85),
    "Machamp": (90, 130, 80, 65, 85, 55),
    "Gengar": (60, 65, 60, 130, 75, 110),
    "Snorlax": (160, 110, 65, 65, 110, 30),
    "Mewtwo": (84, 88, 72, 118, 72, 104),
}

Charizard = classes.Pokemon("Charizard", 
classes.Type.FIRE, classes.Stats("Charizard", (0, 0, 0, 20, 0, 0)),
[
    moves["Flamethrower"],
    moves["Fire Punch"],
    moves["Solarbeam"],
    moves["Body Slam"]
]);

Venusaur = classes.Pokemon("Venusaur",
classes.Type.GRASS, classes.Stats("Venusaur", (0, 0, 0, 0, 0, 0)),
[
    moves["Vine Whip"],
    moves["Waterfall"],
    moves["Earth Power"],
    moves["Aura Sphere"]
]);

data = {
    "charizard": Charizard,
    "venusaur": Venusaur
};

with open("./data/pokemon.pkl", "wb") as f:
    pickle.dump(data, f);

TeamA = [Charizard, Charizard, Charizard, Charizard];
TeamB = [Venusaur, Venusaur, Venusaur, Venusaur];

with open("./data/teamA.pkl", "wb") as f:
    pickle.dump(TeamA, f);
with open("./data/teamB.pkl", "wb") as f:
    pickle.dump(TeamB, f);