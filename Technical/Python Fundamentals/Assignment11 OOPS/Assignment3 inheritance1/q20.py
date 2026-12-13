'''
20. Gaming Characters
Character
Warrior
SuperWarrior

Add special powers.
'''
class Character:
    def __init__(self, character_name, health, level):
        self._character_name = character_name
        self._health = health
        self._level = level

    def display_character_details(self):
        print(
            f"Name: {self._character_name}\n"
            f"Health: {self._health}\n"
            f"Level: {self._level}"
        )

    def attack(self):
        print(f"{self._character_name} performs a basic attack...")

    def take_damage(self, damage):
        if damage < 0:
            print("Damage cannot be negative.")
            return

        self._health = max(0, self._health - damage)

    def is_alive(self):
        return self._health > 0


class Warrior(Character):
    def __init__(self, character_name, health, level,
                 weapon, attack_power, armor):

        super().__init__(character_name, health, level)

        self._weapon = weapon
        self._attack_power = attack_power
        self._armor = armor

    def display_warrior_details(self):
        super().display_character_details()
        print(
            f"Weapon: {self._weapon}\n"
            f"Attack Power: {self._attack_power}\n"
            f"Armor: {self._armor}"
        )

    def attack(self):
        print(
            f"{self._character_name} attacks using "
            f"{self._weapon} with {self._attack_power} attack power!"
        )

    def defend(self, damage):
        if damage < 0:
            print("Damage cannot be negative.")
            return

        actual_damage = max(0, damage - self._armor)
        self.take_damage(actual_damage)

        print(f"{self._character_name} received {actual_damage} damage.")


class SuperWarrior(Warrior):
    def __init__(self, character_name, health, level,
                 weapon, attack_power, armor,
                 special_power, energy, max_energy):

        super().__init__(
            character_name, health, level,
            weapon, attack_power, armor
        )

        self._special_power = special_power
        self._energy = energy
        self._max_energy = max_energy

    def use_special_power(self, enemy):
        if self._energy >= 30:
            if not enemy.is_alive():
                print("Enemy is already defeated.")
                return

            self._energy -= 30

            print(
                f"{self._character_name} uses "
                f"{self._special_power}!"
            )

            enemy.take_damage(self._attack_power * 2)

        else:
            print("Not enough energy to use special power.")

    def regenerate_energy(self, amount):
        if amount < 0:
            print("Energy amount cannot be negative.")
            return

        self._energy = min(
            self._max_energy,
            self._energy + amount
        )

        print(f"Current Energy: {self._energy}")

    def heal(self, amount):
        if amount < 0:
            print("Healing amount cannot be negative.")
            return

        self._health = min(100, self._health + amount)

        print(f"Current Health: {self._health}")

    def display_superwarrior_details(self):
        super().display_warrior_details()
        print(
            f"Special Power: {self._special_power}\n"
            f"Energy: {self._energy}\n"
            f"Max Energy: {self._max_energy}"
        )


# Creating objects

w1 = Warrior(
    "Thor", 100, 5,
    "Hammer", 40, 15
)

sw1 = SuperWarrior(
    "Super Thor", 100, 10,
    "Mjolnir", 60, 20,
    "Thunder Strike", 80, 100
)


# Warrior operations

print("===== Warrior Details =====")
w1.display_warrior_details()

print("\n===== Warrior Attack =====")
w1.attack()

print("\n===== Warrior Defense =====")
w1.defend(50)

print("\nIs Warrior alive?", w1.is_alive())


# SuperWarrior operations

print("\n===== SuperWarrior Details =====")
sw1.display_superwarrior_details()

print("\n===== Special Power =====")
sw1.use_special_power(w1)

print("\n===== Regenerate Energy =====")
sw1.regenerate_energy(40)

print("\n===== Heal =====")
sw1.heal(20)

print("\nIs Warrior alive?", w1.is_alive())
