from enum import Enum, auto;

class ObjectType(Enum):
    def _generate_next_value(_0, _1, count, _2):
        return count;
    
    Pokemon = auto();
    Move = auto();
    GameState = auto();
    ## ideally i don't want to pickle GameState,
    ## but for current convenience i'll bother with pickles
    ## because it's easiest right now
    ## ideally i would create a unique pseudo-random UUID for each pokemon instance
    ## and then pick the objects out of the pickles
    ## along with their moves
    ## to save space, and because game states are not easily
    ## representable with objects
    ## but it's fine for now because it's convenient



def cacheObject_t(obj_t: ObjectType, obj, compress):
    ## compress passthru for now, but going to be used to determine just how much
    ## i'm going to bitpack,
    ## or if i should bitpack,
    ## obviously with a header to define how to read bytes
    ## but again, for now
    ## it is not worth the thought
    match(obj_t):
        case ObjectType.Pokemon:
            print("Pokemon");
        case ObjectType.Move:
            print("Move")
        case ObjectType.GameState:
            print("GameState");
        case _:
            print("oops u done messed up kiddo")