from abc import ABC, abstractmethod
class Champion(ABC):
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        pass

    def get_combat_power(self):
        return self.base_hp + self.calculate_skill_damage() * 1.5

    def __add__(self, other):
        if isinstance(other, Champion):
            return self.get_combat_power() + other.get_combat_power()
        elif isinstance(other, (int, float)):
            return self.get_combat_power() + other
        return NotImplemented

    def __radd__(self, other):
        return self.__add__(other)

    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()


class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, shield_bonus):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return self.base_atk * 2 + self.shield_bonus


class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk, ability_power):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power

champion_pool = [
    Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
    Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
    Mage("MAG01", "Rikkei Wizard", 800, 500, 2.0)
]


def display_pool():
    print("\n--- DANH SÁCH QUÂN CỜ ---")
    for c in champion_pool:
        if isinstance(c, Warrior):
            extra = f"Armor: {c.shield_bonus}"
            role = "Warrior"
        else:
            extra = f"Mana: {c.ability_power}"
            role = "Mage"

        print(f"{c.champion_id} | {c.name} | {role} | {c.base_hp} | {c.base_atk} | {extra} | {int(c.get_combat_power())}")


def add_champion():
    try:
        type_choice = int(input("Chọn hệ (1-Warrior, 2-Mage): "))
        cid = input("Mã: ")

        # check trùng ID
        if any(c.champion_id == cid for c in champion_pool):
            print("❌ Mã tướng đã tồn tại!")
            return

        name = input("Tên: ")
        hp = int(input("HP: "))
        atk = int(input("ATK: "))

        if type_choice == 1:
            armor = int(input("Armor: "))
            new_c = Warrior(cid, name, hp, atk, armor)
        else:
            ap = float(input("Ability Power: "))
            new_c = Mage(cid, name, hp, atk, ap)

        champion_pool.append(new_c)
        print(f"Thêm thành công! Chiến lực: {int(new_c.get_combat_power())}")

    except ValueError:
        print(" Dữ liệu nhập không hợp lệ!")


def find_by_id(cid):
    for c in champion_pool:
        if c.champion_id == cid:
            return c
    return None


def compare():
    id1 = input("ID 1: ")
    id2 = input("ID 2: ")

    c1 = find_by_id(id1)
    c2 = find_by_id(id2)

    if not c1:
        print(f"Mã {id1} không hợp lệ!")
        return
    if not c2:
        print(f"Mã {id2} không hợp lệ!")
        return

    print(f"{c1.name}: {int(c1.get_combat_power())}")
    print(f"{c2.name}: {int(c2.get_combat_power())}")

    if c1 > c2:
        print(f"{c1.name} mạnh hơn!")
    else:
        print(f"{c2.name} mạnh hơn hoặc bằng!")


def team_power():
    ids = input("Nhập list ID (phân cách ,): ").split(",")
    total = 0

    for cid in ids:
        c = find_by_id(cid.strip())
        if not c:
            print(f"Mã {cid} không hợp lệ, bỏ qua!")
            continue
        total += c

    print(f"Tổng chiến lực: {int(total)}")


def main():
    while True:
        print("\n1. Hiển thị")
        print("2. Thêm")
        print("3. So sánh")
        print("4. Team Power")
        print("5. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            display_pool()
        elif choice == "2":
            add_champion()
        elif choice == "3":
            compare()
        elif choice == "4":
            team_power()
        elif choice == "5":
            print("Bye!")
            break


if __name__ == "__main__":
    main()