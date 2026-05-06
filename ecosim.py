class World:
    def __init__(self):
        self.creatures = []

    def pass_time(self):
        print("\n--- A Day Passes in the Jungle ---")
        for c in self.creatures[:]:
            c.act()
            if c._energy <= 0:
                print(f" {c.name} has died of hunger or was eaten.")
                self.creatures.remove(c)

class Organism:  
    def __init__(self, name):
        self.name = name
        self._energy = 60 
    def show_status(self):
        print(f" {self.name:12} | Energy: {self._energy}")

class Plant(Organism):
    def act(self):
        self._energy += 15
        print(f"[GROW] {self.name} grows in the tropical rain (+15).")

class Animal(Organism):
    def move(self):
        self._energy -= 10
        print(f"[MOVE] {self.name} travels through the brush (-10).")

class Herbivore(Animal):
    def act(self):
        self._energy -= 5
        print(f"[REST] {self.name} is resting in the shade (-5).")

    def eat_grass(self, plant_obj):
        print(f"[EAT] {self.name} grazes on {plant_obj.name}.")
        self._energy += 30
        plant_obj._energy -= 20 

class Carnivore(Animal):
    def act(self):
        self._energy -= 15 
        print(f"[HUNT] {self.name} is stalking prey (-15).")

    def attack(self, prey):
        if isinstance(prey, Herbivore):
            print(f"[KILL] {self.name} successfully hunted {prey.name}!")
            self._energy += prey._energy 
            prey._energy = 0             
        else:
            print(f"[FAIL] {self.name} can't eat that!")

def main():
    jungle_world = World()

    tall_grass = Plant("Tall Grass")
    deer = Herbivore("Musk Deer")
    tiger = Carnivore("Shere Singh")

    jungle_world.creatures.extend([tall_grass, deer, tiger])

    print("--- Jungle Initial State ---")
    for c in jungle_world.creatures: c.show_status()

    jungle_world.pass_time() 
    
    deer.move()
    deer.eat_grass(tall_grass) 

    tiger.move()
    tiger.attack(deer) 

    print("\n--- Jungle Final State ---")
    for c in jungle_world.creatures: c.show_status()

if __name__ == "__main__":
    main()