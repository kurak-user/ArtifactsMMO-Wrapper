from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Dict, Any
from .log import logger

# --- Dataclasses ---
# --- Utility ---
@dataclass
class Position:
    """Represents a position on a 2D grid."""
    x: int
    y: int

    def __repr__(self) -> str:
        return f"({self.x}, {self.y})"

    def dist(self, other: 'Position') -> int:
        """
        Calculate the Manhattan distance to another position.
        
        Args:
            other (Position): The other position to calculate distance to.
        
        Returns:
            int: Manhattan distance to the other position.
        """
        return abs(self.x - other.x) + abs(self.y - other.y)

    def __iter__(self):
        yield self.x
        yield self.y

@dataclass
class Drop:
    code: str
    rate: int
    min_quantity: int
    max_quantity: int

@dataclass
class Content:
    type: str
    code: str

@dataclass
class TaskReward:
    items: List[Dict[str, Any]]
    gold: int

@dataclass
class EffectData:
    """Represents an effect definition (from /effects endpoint)."""
    code: str
    name: str
    description: str
    effect_type: str
    effect_subtype: str

@dataclass
class StorageEffect:
    """Represents an active effect on a character (from CharacterSchema.effects)."""
    code: str
    value: int

@dataclass
class SimpleEffect:
    """Represents an item/monster effect with a value."""
    code: str
    value: int
    description: str

@dataclass
class CraftingRecipe:
    skill: Optional[str]
    level: Optional[int]
    items: Optional[List[dict]]
    quantity: Optional[int]

@dataclass
class AchievementReward:
    gold: int

# --- subclass related ---
@dataclass
class Item:
    name: str
    code: str
    level: Optional[int]
    type: str
    subtype: Optional[str]
    description: Optional[str]
    effects: Optional[List[SimpleEffect]]
    craft: Optional[Dict[str, Any]]
    tradeable: bool = False

@dataclass
class Map:
    pos: Position
    content_code: Optional[str]
    content_type: Optional[str]

@dataclass
class Monster:
    code: str
    name: str
    level: int
    hp: int
    attack_fire: int
    attack_earth: int
    attack_water: int
    attack_air: int
    res_fire: int
    res_earth: int
    res_water: int
    res_air: int
    min_gold: int
    max_gold: int
    drops: List[Drop]

@dataclass
class Resource:
    code: str
    name: str
    skill: Optional[str]
    level: int
    drops: List[Drop]

@dataclass
class Task:
    code: str
    level: int
    type: Optional[str]
    min_quantity: int
    max_quantity: int
    skill: Optional[str]
    rewards: Optional[TaskReward]

@dataclass
class Reward:
    code: str
    rate: int
    min_quantity: int
    max_quantity: int

@dataclass
class Achievement:
    code: str
    name: str
    description: str
    points: int
    type: str
    target: int
    total: int
    rewards_gold: int

@dataclass
class NPC:
    name: str
    code: str
    description: Optional[str] = None
    type: Optional[str] = None

    def __repr__(self) -> str:
        return f"({self.code}) {self.name} ({self.type})\n  {self.description if self.description else 'No description available.'}"

@dataclass
class NPC_Item:
    code: str
    currency: str
    npc: str

@dataclass
class Basic_Item:
    code: str
    quantity: int

# --- Other ---
@dataclass
class InventoryItem:
    """Represents an item in the player's inventory."""
    slot: int
    code: str
    quantity: int

    def __repr__(self) -> str:
        return f"({self.slot}) {self.quantity}x {self.code}"


@dataclass
class PlayerData:
    """
    Represents all data and stats related to a player.
    """
    name: str
    account: str
    skin: str
    level: int
    xp: int
    max_xp: int
    gold: int
    speed: int

    # Skill levels and XP
    mining_level: int
    mining_xp: int
    mining_max_xp: int
    woodcutting_level: int
    woodcutting_xp: int
    woodcutting_max_xp: int
    fishing_level: int
    fishing_xp: int
    fishing_max_xp: int
    weaponcrafting_level: int
    weaponcrafting_xp: int
    weaponcrafting_max_xp: int
    gearcrafting_level: int
    gearcrafting_xp: int
    gearcrafting_max_xp: int
    jewelrycrafting_level: int
    jewelrycrafting_xp: int
    jewelrycrafting_max_xp: int
    cooking_level: int
    cooking_xp: int
    cooking_max_xp: int
    alchemy_level: int
    alchemy_xp: int
    alchemy_max_xp: int

    # Stats
    hp: int
    max_hp: int
    haste: int
    critical_strike: int
    initiative: int
    threat: int

    # Elemental attributes
    attack_fire: int
    attack_earth: int
    attack_water: int
    attack_air: int
    dmg: int
    dmg_fire: int
    dmg_earth: int
    dmg_water: int
    dmg_air: int
    res_fire: int
    res_earth: int
    res_water: int
    res_air: int

    # Active effects on character
    effects: List[Dict[str, Any]]

    # Position and state
    pos: Position
    layer: str
    map_id: int
    cooldown: int
    cooldown_expiration: str

    # Equipment slots
    weapon_slot: str
    shield_slot: str
    helmet_slot: str
    body_armor_slot: str
    leg_armor_slot: str
    boots_slot: str
    ring1_slot: str
    ring2_slot: str
    amulet_slot: str
    artifact1_slot: str
    artifact2_slot: str
    artifact3_slot: str
    utility1_slot: str
    utility1_slot_quantity: int
    utility2_slot: str
    utility2_slot_quantity: int
    rune_slot: str
    bag_slot: str

    # Modifiers
    wisdom: int
    prospecting: int

    # Task information
    task: str
    task_type: str
    task_progress: int
    task_total: int

    # Inventory
    inventory_max_items: int
    inventory: List[InventoryItem]

    def get_skill_progress(self, skill: str) -> Tuple[int, float]:
        level = getattr(self, f"{skill}_level")
        xp = getattr(self, f"{skill}_xp")
        max_xp = getattr(self, f"{skill}_max_xp")
        progress = (xp / max_xp) * 100 if max_xp > 0 else 0
        return level, progress

    def get_equipment_slots(self) -> Dict[str, str]:
        return {
            "weapon": self.weapon_slot,
            "shield": self.shield_slot,
            "helmet": self.helmet_slot,
            "body": self.body_armor_slot,
            "legs": self.leg_armor_slot,
            "boots": self.boots_slot,
            "ring1": self.ring1_slot,
            "ring2": self.ring2_slot,
            "amulet": self.amulet_slot,
            "artifact1": self.artifact1_slot,
            "artifact2": self.artifact2_slot,
            "artifact3": self.artifact3_slot,
            "utility1": self.utility1_slot,
            "utility2": self.utility2_slot,
            "rune": self.rune_slot,
            "bag": self.bag_slot,
        }

    def get_inventory_space(self) -> int:
        items = 0
        for item in self.inventory:
            items += item.quantity
        return self.inventory_max_items - items

    def has_item(self, item_code: str) -> Tuple[bool, int]:
        for item in self.inventory:
            if item.code == item_code:
                return True, item.quantity
        return False, 0

    def get_task_progress_percentage(self) -> float:
        return (self.task_progress / self.task_total) * 100 if self.task_total > 0 else 0

    def __repr__(self) -> str:
        return (
            f"{self.name}\n"
            f"  Combat Level {self.level} ({self.xp}/{self.max_xp} XP)\n"
            f"  Mining Level {self.mining_level} ({self.mining_xp}/{self.mining_max_xp} XP)\n"
            f"  Woodcutting Level {self.woodcutting_level} ({self.woodcutting_xp}/{self.woodcutting_max_xp} XP)\n"
            f"  Fishing Level {self.fishing_level} ({self.fishing_xp}/{self.fishing_max_xp} XP)\n"
            f"  Weaponcrafting Level {self.weaponcrafting_level} ({self.weaponcrafting_xp}/{self.weaponcrafting_max_xp} XP)\n"
            f"  Gearcrafting Level {self.gearcrafting_level} ({self.gearcrafting_xp}/{self.gearcrafting_max_xp} XP)\n"
            f"  Jewelrycrafting Level {self.jewelrycrafting_level} ({self.jewelrycrafting_xp}/{self.jewelrycrafting_max_xp} XP)\n"
            f"  Cooking Level {self.cooking_level} ({self.cooking_xp}/{self.cooking_max_xp} XP)\n"
            f"  Alchemy Level {self.alchemy_level} ({self.alchemy_xp}/{self.alchemy_max_xp} XP)"
        )
# --- End Dataclasses ---