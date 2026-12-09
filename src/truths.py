import classes;

DamageModifier = [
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

Pokemon = {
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

PokemonTypes = {
    "Venusaur": classes.Type.GRASS,
    "Charizard": classes.Type.FIRE,
    "Blastoise": classes.Type.WATER,
    "Pikachu": classes.Type.ELECTRIC,
    "Nidoking": classes.Type.GROUND,
    "Machamp": classes.Type.FIGHTING,
    "Gengar": classes.Type.GHOST,
    "Snorlax": classes.Type.NORMAL,
    "Mewtwo": classes.Type.PSYCHIC,
}

Moves = {
    "VINE_WHIP": classes.Move("Vine Whip", classes.Type.GRASS, 60, classes.Category.PHYSICAL),
    "SOLAR_BEAM": classes.Move("Solarbeam", classes.Type.GRASS, 90, classes.Category.SPECIAL),
    "FLAMETHROWER": classes.Move("Flamethrower", classes.Type.FIRE, 90, classes.Category.SPECIAL),
    "FIRE_PUNCH": classes.Move("Fire Punch", classes.Type.FIRE, 75, classes.Category.PHYSICAL),
    "HYDRO_PUMP": classes.Move("Hydro Pump", classes.Type.WATER, 90, classes.Category.SPECIAL),
    "WATERFALL": classes.Move("Waterfall", classes.Type.WATER, 80, classes.Category.PHYSICAL),
    "THUNDERBOLT": classes.Move("Thunderbolt", classes.Type.ELECTRIC, 90, classes.Category.SPECIAL),
    "THUNDER_PUNCH": classes.Move("ThunderPunch", classes.Type.ELECTRIC, 75, classes.Category.PHYSICAL),
    "EARTHQUAKE": classes.Move("Earthquake", classes.Type.GROUND, 95, classes.Category.PHYSICAL),
    "EARTH_POWER": classes.Move("Earth Power", classes.Type.GROUND, 80, classes.Category.SPECIAL),
    "CLOSE_COMBAT": classes.Move("Close Combat", classes.Type.FIGHTING, 95, classes.Category.PHYSICAL),
    "AURA_SPHERE": classes.Move("Aura Sphere", classes.Type.FIGHTING, 80, classes.Category.SPECIAL),
    "SHADOW_BALL": classes.Move("Shadow Ball", classes.Type.GHOST, 80, classes.Category.SPECIAL),
    "SHADOW_CLAW": classes.Move("Shadow Claw", classes.Type.GHOST, 75, classes.Category.PHYSICAL),
    "BODY_SLAM": classes.Move("Body Slam", classes.Type.NORMAL, 80, classes.Category.PHYSICAL),
    "HYPER_BEAM": classes.Move("Hyper Beam", classes.Type.NORMAL, 90, classes.Category.SPECIAL),
    "PSYCHIC": classes.Move("Psychic", classes.Type.PSYCHIC, 90, classes.Category.SPECIAL),
    "PSYCHO_CUT": classes.Move("Psycho Cut", classes.Type.PSYCHIC, 80, classes.Category.PHYSICAL),
}