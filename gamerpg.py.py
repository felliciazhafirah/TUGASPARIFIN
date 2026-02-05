# class Hero:
#  # Constructor: Dijalankan saat Hero baru dibuat
#  def __init__(self, name, hp, attack_power):
#     self.name = name # Nama Hero
#     self.hp = hp # Nyawa (Health Point)
#     self.attack_power = attack_power # Kekuatan Serangan
#  # Method untuk menampilkan info hero
#  def info(self):
#     print(f"Hero: {self.name} | HP: {self.hp} | Power: {self.attack_power}")


  
# # -- Main Program Baru --
# print("\n--- Update Class Hero ---")
# eudora = Mage("Eudora", 80, 30, 100)
# balmond = Hero("Balmond", 200, 10)
# eudora.info()
# eudora.serang(balmond) # Serangan biasa (warisan dari Hero)
# eudora.skill_fireball(balmond) # Skill khusus Mage
   
# # -- Main Program --
# # Membuat Object (Instansiasi)
# hero1 = Hero("Layla", 100, 15)
# hero2 = Hero("Zilong", 120, 20)

# # Memanggil Method
# hero1.info()
# hero2.info()
#  # Method menyerang: Objek ini (self) menyerang objek lain (lawan)
# def serang(self, lawan):
#     print(f"{self.name} menyerang {lawan.name}!")
#     lawan.diserang(self.attack_power)
# # Method diserang: Menerima damage
#     def diserang(self, damage):
#         self.hp -= damage
#         print(f"{self.name} terkena damage {damage}. Sisa HP: {self.hp}")
#  # Tambah kode Output di akhir program
# print("\n--- Pertarungan Dimulai ---")
# hero1.serang(hero2) # Layla menyerang Zilong
# hero2.serang(hero1) # Zilong membalas


class Hero:
    def __init__(self, name, hp_awal, attack_power):
        self.name = name
        self.__hp = hp_awal          # PRIVATE
        self.attack_power = attack_power

    # ===== GETTER =====
    def get_hp(self):
        return self.__hp

    # ===== SETTER =====
    def set_hp(self, nilai_baru):
        if nilai_baru < 0:
            self.__hp = 0
        elif nilai_baru > 1000:
            print("Cheat terdeteksi! HP dimaksimalkan ke 1000 saja.")
            self.__hp = 1000
        else:
            self.__hp = nilai_baru

    def info(self):
        print(f"Hero: {self.name} | HP: {self.get_hp()} | Power: {self.attack_power}")

    def serang(self, lawan):
        print(f"{self.name} menyerang {lawan.name}!")
        lawan.diserang(self.attack_power)

    def diserang(self, damage):
        sisa_hp = self.get_hp() - damage
        self.set_hp(sisa_hp)
        print(f"{self.name} terkena damage {damage}. Sisa HP: {self.get_hp()}")

class Mage(Hero):
    def __init__(self, name, hp_awal, attack_power, mana):
        super().__init__(name, hp_awal, attack_power)
        self.mana = mana

    def skill_fireball(self, lawan):
        if self.mana >= 20:
            print(f"{self.name} menggunakan Fireball!")
            lawan.diserang(self.attack_power * 2)
            self.mana -= 20
        else:
            print(f"{self.name} kehabisan mana!")

print("\n--- Update Class Hero + Enkapsulasi ---")

eudora = Mage("Eudora", 80, 30, 100)
balmond = Hero("Balmond", 200, 10)

eudora.info()
balmond.info()

eudora.serang(balmond)
eudora.skill_fireball(balmond)

print("\n--- Uji Setter Getter ---")
balmond.set_hp(-50)      # HP tidak boleh negatif
print(balmond.get_hp())  # Output: 0
print("\n--- Percobaan Hacking Enkapsulasi ---")
print(f"Mencoba akses paksa HP Balmond: {balmond._Hero__hp}")