import random


tipo_monstros = ["Goblin", "Esqueleto", "Lobo Gigante", "Slime"]
locais_encontro = ["Caverna Escura", "Floresta Assombrada", "Ruínas"]

tipo = random.choice(tipo_monstros)
local = random.choice(locais_encontro)

monstro_dict = {
    "Vida": random.randint(10, 50),
    "Ataque": random.randint(1, 8),
}
print(f"Tipo:{tipo}")
print(f"Local:{local}")
print(f"Vida::{monstro_dict['Vida']}")
print(f"Dano: {monstro_dict['Ataque']}")
