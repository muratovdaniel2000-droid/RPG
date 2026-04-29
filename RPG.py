import random

class Entity:
    def __init__(self, name, hp, damage):
        self.name = name
        self._hp = hp  
        self.damage = damage

    def is_alive(self):
        return self._hp > 0

class Hero(Entity):
    def __init__(self, name, job):
        if job == "1":
            super().__init__(name, hp=100, damage=20)
            self.job_name = "Рыцарь"
        else:
            super().__init__(name, hp=70, damage=35)
            self.job_name = "Маг"

class Enemy(Entity):
    def __init__(self, name, hp, damage):
        super().__init__(name, hp, damage)



print("--- ДОБРО ПОЖАЛОВАТЬ В РАЗРУШЕННЫЙ ЗАМОК ---")
print("Ваш остров парит среди облаков. Впереди - руины древней цитадели.")

name = input("Введите имя героя: ")
job = input("Выберите класс (1 - Рыцарь, 2 - Маг): ")
hero = Hero(name, job)


location = "ворота" 
playing = True

print(f"\nВы, {hero.name} ({hero.job_name}), стоите у ворот парящего замка.")

while playing and hero.is_alive():
    
    if location == "ворота":
        print("\n[ЛОКАЦИЯ: РАЗРУШЕННЫЕ ВОРОТА]")
        print("Перед вами два пути: 1 - Пойти во внутренний двор, 2 - Прыгнуть в пролом стены.")
        choice = input("> ")
        
        if choice == "1":
            location = "двор"
        elif choice == "2":
            print("Вы нашли тайник с зельем! HP восстановлено.")
            hero._hp += 20
            location = "двор"
        
    elif location == "двор":
        print("\n[ЛОКАЦИЯ: ВНУТРЕННИЙ ДВОР]")
        print("Здесь бродит Горгулья! Что сделаете? 1 - Сражаться, 2 - Попытаться убежать.")
        choice = input("> ")
        
        if choice == "1":
            enemy = Enemy("Горгулья", 50, 10)
            print(f"⚔️ Начался бой с {enemy.name}!")
            
            # Цикл боя
            while enemy.is_alive() and hero.is_alive():
                enemy._hp -= hero.damage
                print(f"Вы ударили монстра на {hero.damage}. У него осталось {max(0, enemy._hp)} HP.")
                
                if enemy.is_alive():
                    hero._hp -= enemy.damage
                    print(f"Монстр укусил вас на {enemy.damage}. У вас {max(0, hero._hp)} HP.")
            
            if hero.is_alive():
                print("Вы победили! Путь к тронному залу открыт.")
                location = "трон"
        else:
            print("Вы споткнулись при побеге и упали с острова...")
            hero._hp = 0

    elif location == "трон":
        print("\n[ЛОКАЦИЯ: ТРОННЫЙ ЗАЛ]")
        print("На троне сидит Теневой Лорд. Это финальный босс!")
        print("1 - Напасть, 2 - Сдаться.")
        choice = input("> ")
        
        if choice == "1":
            boss = Enemy("Теневой Лорд", 100, 15)
            while boss.is_alive() and hero.is_alive():
                boss._hp -= hero.damage
                if boss.is_alive():
                    hero._hp -= boss.damage
            
            if hero.is_alive():
                print("\n🏆 ПОБЕДА! Замок очищен от скверны. Вы — герой парящих островов!")
                playing = False
        else:
            print("Вы стали рабом Теневого Лорда, вам придется служить ему вечно...")
            playing = False
  

if not hero.is_alive():
    print("\n💀 ИГРА ОКОНЧЕНА. Вы погибли в руинах замка.")