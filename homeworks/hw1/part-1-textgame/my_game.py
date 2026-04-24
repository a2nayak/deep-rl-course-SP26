#!/usr/bin/env python
# coding: utf-8

# ### Imports

# In[560]:


from text_adventure_games import (
    games, actions, things, blocks
)


# ### Initialization

# In[561]:


player = things.Character(
    name="The player",
    description="You are a hitman assigned to assassinate a high-profile target.",
    persona="I will complete my mission.",
)

characters = []
custom_actions = []


# ### Locations

# In[ ]:


hotel_room = things.Location(
    "Hotel Room",
'''
You are standing in a small hotel room.
It looks a little drab, but it is clean and well-maintained. 
''',
)

hotel_corridor = things.Location(
    "Hotel Corridor",
'''
You are standing in your floor's hotel corridor. There are some paintings on the walls.
''',
)

elevator_f1 = things.Location(
    "Elevator (Floor 1)",
'''
The elevator is on floor 1. The elevator can go either up or down.
''',
)

elevator_f2 = things.Location(
    "Elevator (Floor 2)",
'''
The elevator is on floor 2. The elevator can go either up or down.
''',
)

elevator_fvip = things.Location(
    "Elevator (VIP Floor)",
'''
The elevator is on the VIP floor. The elevator can go either up or down.
''',
)

lobby = things.Location(
    "Lobby",
'''
You are standing in the lobby of the hotel. There is a reception desk here.
''',
)

VIP_floor = things.Location(
    "Hotel Corridor (VIP Floor)",
'''
You are standing on the VIP floor of the hotel. There are some fancy decorations here.
'''
)

frost_hall = things.Location(
    "Frost Hall",
'''
You are standing in the hall for the gala. There are some tables and chairs here. Many people are talking to each other.
''',
)

kitchen = things.Location(
    "Kitchen",
'''
You are standing in the kitchen. This is where the food for the gala was 
prepared. The chefs must be on a break right now, because nobody is here.
''',
)

outside = things.Location(
    "Outside", '''You are outside the hotel. There's really not much to see here.'''
)

cupboard_loc = things.Location(
    "Cupboard",
'''
The shelves are stocked with the following items:
- Bread crumbs
- Soy sauce
- Ground peanuts
- Vegetable oil
- Flour
''',
)


# ### Routes

# In[563]:


# note: adding connections also adds reverse connections
hotel_room.add_connection("out", hotel_corridor) 
hotel_corridor.add_connection("south", elevator_f2) 
lobby.add_connection("south", elevator_f1)
VIP_floor.add_connection("south", elevator_fvip)

elevator_f2.add_connection("down", elevator_f1)
elevator_f2.add_connection("up", elevator_fvip)

lobby.add_connection("north", frost_hall)
lobby.add_connection("east", kitchen)
lobby.add_connection("west", outside)


# ### Obtainable Items

# In[ ]:


tabletInfo = '''
The target is Mr. Mark Hess, a member of Axion Corporation's board of directors. 
Mr. Hess is expected to attend the gala hosted today at the Glacier Hotel. 
You should already have a standard admission ticket that will allow you to attend the gala, but you may need to find additional items or information
to successfully carry out the assassination. 
'''
tablet = things.Item(
    "tablet",
    "a small electronic tablet on the nightstand",
f'''
A memo is on the tablet that reads:
{tabletInfo}
'''
)

class ReadTablet(actions.Action):
    ACTION_NAME = "read tablet"
    ACTION_DESCRIPTION = ""
    ACTION_ALIASES = ["read memo"]

    def __init__(self, game, command):
        super().__init__(game)
        self.command = command

    def check_preconditions(self) -> bool:
        if("tablet" in player.location.items or "tablet" in player.inventory):
            return True
        self.parser.fail(f"No action found for {self.command}\nI'm not sure what you want to do.")
        return False

    def apply_effects(self) -> None:
        self.parser.ok(f"You read the memo on the tablet. The memo reads:\n {tabletInfo}")

custom_actions.append(ReadTablet)
hotel_room.add_item(tablet)


knife = things.Item(
    "knife",
    "a sharp kitchen knife",
'''
This knife is pretty sharp; it could be useful for your mission.
'''
)
kitchen.add_item(knife)

food_restriction_log = things.Item(
    "log",
    "a log containing guests' food restrictions",
'''
The food restriction log lists the dietary restrictions of all the guests attending the gala.
Here is the entry for today evening:
Ms. Alicia Keys: Soy allergy
Mr. Mark Hess: Peanut allergy
Mr. Quincy Smith: Gluten allergy
Ms. Emily Davis: Vegetarian
'''
)
food_restriction_log.set_property("gettable", False)
kitchen.add_item(food_restriction_log)

cupboard = things.Item(
    "cupboard",
    "a large wooden cupboard",
'''
The cupboard seems like it would hold ingredients. It's currently closed.
'''
)
cupboard.set_property("gettable", False)
kitchen.add_item(cupboard)

# Things in the cupboard
bread_crumbs = things.Item(
    "bread crumbs",
    "a box of bread crumbs",
    '''
It's a box of bread crumbs. 
    '''
)

soy_sauce = things.Item(
    "soy sauce",
    "a bottle of soy sauce on the shelf",
    '''
It's a bottle of soy sauce.
    '''
)

ground_peanuts = things.Item(
    "ground peanuts",
    "a jar of ground peanuts on the shelf",
    '''
It's a small jar of ground peanuts.
    '''
)

vegetable_oil = things.Item(
    "vegetable oil",
    "a bottle of vegetable oil on the shelf",
    '''
It's a bottle of vegetable oil.
    '''
)

flour = things.Item(
    "flour",
    "a bag of flour",
    '''
It's a bag of all-purpose flour. 
    '''
)
cupboard_loc.add_item(bread_crumbs)
cupboard_loc.add_item(soy_sauce)
cupboard_loc.add_item(ground_peanuts)
cupboard_loc.add_item(vegetable_oil)
cupboard_loc.add_item(flour)

class OpenCupboard(actions.Action):
    ACTION_NAME = "open cupboard"
    ACTION_DESCRIPTION = ""
    ACTION_ALIASES = ["open the cupboard", "open cupboard in kitchen"]

    def __init__(self, game, command):
        super().__init__(game)
        self.command = command

    def check_preconditions(self) -> bool:
        if("cupboard" in player.location.items):
            return True
        self.parser.fail(f"No action found for {self.command}\nI'm not sure what you want to do.")
        return False

    def apply_effects(self) -> None:
        player.location = cupboard_loc
        self.parser.parse_command("look")

custom_actions.append(OpenCupboard)


# ### Characters 

# ### NPCs

# In[565]:


# A Troll at the drawbridge
troll = things.Character(
    name="troll",
    description="A mean troll",
    persona="I am hungry. The guard promised to feed me if I guard the drawbridge and keep people out of the castle.",
)
troll.set_property("is_hungry", True)
troll.set_property("character_type", "troll")

characters.append(troll)


# ### Actions

# In[566]:


class OverrideFish(actions.Action):
    ACTION_NAME = "catch fish"
    ACTION_DESCRIPTION = ""
    ACTION_ALIASES = ["go fishing"]

    def __init__(self, game, command):
        super().__init__(game)
        self.command = command

    def check_preconditions(self) -> bool:
        self.parser.fail(f"No action found for {self.command}\nI'm not sure what you want to do.")
        return False
custom_actions.append(OverrideFish)

class OverrideRose(actions.Action):
    ACTION_NAME = "pick rose"
    ACTION_DESCRIPTION = ""
    ACTION_ALIASES = []

    def __init__(self, game, command):
        super().__init__(game)
        self.command = command

    def check_preconditions(self) -> bool:
        self.parser.fail(f"No action found for {self.command}\nI'm not sure what you want to do.")
        return False
custom_actions.append(OverrideRose)    

class Unlock_Door(actions.Action):
    ACTION_NAME = "unlock door"
    ACTION_DESCRIPTION = "Unlock a door with a key"
    ACTION_ALIASES = []

    def __init__(self, game, command):
        super().__init__(game)

    def check_preconditions(self) -> bool:
        if not self.was_matched(self.door, "There's no door here."):
            return False
        if not self.was_matched(self.key, "You don't have a key."):
            return False
        if not self.door.location.here(self.character):
            return False
        if not self.door.get_property("is_locked"):
            self.parser.fail("The door is already unlocked.")
            return False
        if not self.character.is_in_inventory(self.key):
             return False
        return True

    def apply_effects(self):

        self.door.set_property("is_locked", False)
        self.parser.ok("You unlock the door.")
custom_actions.append(Unlock_Door)


# ### Blocks

# In[ ]:


# Sample Block

class Troll_Block(blocks.Block):
    """
    Blocks progress in this direction until the troll is no longer hungry, or
    leaves, or is unconscious, or dead.
    """

    def __init__(self, location: things.Location, troll: things.Character):
        super().__init__(
            "A troll blocks your way", "A hungry troll blocks your way"
        )
        self.location = location
        self.troll = troll

    def is_blocked(self) -> bool:
        # Conditions of block:
        # * There is a troll here
        # * The troll is alive and conscious
        # * The troll is still hungry
        if self.troll:
            if not self.location.here(self.troll):
                return False
            if self.troll.get_property("is_dead"):
                return False
            if self.troll.get_property("is_unconscious"):
                return False
            if self.troll.get_property("is_hungry"):
                return True
        return False

class OutsideBlock(blocks.Block):
    """
    Blocks the player from going outside.
    """

    def __init__(self):
        super().__init__(
            "Outside Block", "You should only go outside if you have completed your mission."
        )

    def is_blocked(self) -> bool:
        return True

lobby.add_block("west", OutsideBlock())


# ### Game

# In[568]:


class ActionCastle(games.Game):
    def __init__(
        self, start_at: things.Location, player: things.Character, characters=None,
        custom_actions=None
    ):
        super().__init__(start_at, player, characters=characters, custom_actions=custom_actions)

    def is_won(self) -> bool:
        """ 
        Checks whether the game has been won. For Action Castle, the game is won
        once any character is sitting on the throne (has the property is_reigning).
        """
        for name, character in self.characters.items():
            if character.get_property("is_reigning"):
                msg = "{name} is now reigns in ACTION CASTLE! {name} has won the game!"
                self.parser.ok(msg.format(name=character.name.title()))
                return True
        return False

    def is_game_over(self) -> bool:
        """ 
        Checks whether the game is over. For Action Castle, the game is over if the player is dead.
        """
        if self.player.get_property("is_dead"):
            self.parser.fail("You have died. Game over.")
            return True
        return False


# In[569]:


# The Game
game = ActionCastle(hotel_room, player, characters=characters, custom_actions=custom_actions)


# ### Helper Functions
# Here are some helper functions to make building my game slightly more intuitive.

# In[570]:


# add if necessary


# ### Start

# In[571]:


game.game_loop()

