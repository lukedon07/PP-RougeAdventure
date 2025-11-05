

class Player:

    def __init__(self, start_name, start_hp, start_ad, start_dn):
        self.health_points = start_hp
        self.attack_damage = start_ad
        self.damage_negation = start_dn
        self.name = start_name

    #returns amount of damage to be dealt to the target
    def attack(self, target_dn):
        return self.attack_damage - target_dn

    #player takes damage, check to see if damage kills player
    def take_damage(self, damage_amount):
        self.health_points -= damage_amount
        if self.health_points <= 0:
            print("Player Has Died")