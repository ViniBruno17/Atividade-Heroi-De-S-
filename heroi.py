import random

racas = ["Humano", "Elfo", "Anão", "Meio-Orc", "Gnomo"]
classes = ["Guerreiro(a)", "Mago(a)", "Ladino(a)", "Clérigo", "Barbaro"]

nomes_inicio = ["zil", "gro", "bel", "tor", "fim", "nig", "andeteg"]
nomes_fim = ["garr", "dorn", "fast", "wick", "bul", "ger", "mon"]

print("--- BEM VINDO A FORJA DE HEROIS---")
print("Estamos criando um novo aventureiro...")

raca_heroi = random.choice(racas)
classe_heroi = random.choice(classes)
nome_heroi = f"{random.choice(nomes_inicio)}{random.choice(nomes_fim)}"


itens_iniciais = ["Poção de Cura", "Adaga Enferrujada", "Escudo de Madeira",
                  "Maçã", "Mapa Antigo"]

loot = ["poção de cura", "adaga enferrujada", "escudo de madeira", "maçã",
        "mapa antigo"]
mochila_heroi = []
for i in range(3):
    mochila_heroi.append(random.choice(loot))

ficha_final = {
    "nome": nome_heroi,
    "raça": raca_heroi,
    "classe": classe_heroi,
    "Itens": mochila_heroi,

    "força": random.randint(3, 18),
    "inteligencia": random.randint(3, 18),
    "Destreza": random.randint(3, 18),
    "carisma": random.randint(3, 18)
}

print("\n--- FICHA PRONTA! ---")
print(f"Nome:{ficha_final['nome']}")
print(f"Itens:{ficha_final['Itens']}")
print(f"Raça: {ficha_final['raça']}")
print(f"classe: {ficha_final['classe']}")
print("--- Status ---")
print(f"Força: {ficha_final['força']}")
print(f"Inteligencia: {ficha_final['inteligencia']}")
print(f"destreza: {ficha_final['Destreza']}")
print(f"carisma: {ficha_final['carisma']}")
