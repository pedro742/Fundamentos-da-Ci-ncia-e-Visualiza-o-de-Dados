from matplotlib import pyplot as plt
dados = [
["América do Sul", "Bolívia", "Mato Grosso do Sul", "Terrestre", "dezembro", 10195], 
["América do Sul", "Argentina", "Bahia", "Aérea", "dezembro", 5903], 
["América do Norte", "Estados Unidos", "Paraná", "Terrestre", "novembro", 3606], 
["Oceania", "Austrália", "São Paulo", "Aérea", "outubro", 2451], 
["América do Sul", "Argentina", "Distrito Federal", "Aérea", "agosto", 2398], 
["Europa", "Suíça", "São Paulo", "Aérea", "agosto", 1705], 
["América do Sul", "Argentina", "Santa Catarina", "Aérea", "outubro", 1657], 
["América do Sul", "Argentina", "Distrito Federal", "Aérea", "novembro", 1624], 
["América do Norte", "Estados Unidos", "Distrito Federal", "Aérea", "novembro", 1560], 
["Europa", "Portugal", "Ceará", "Aérea", "agosto", 1534], 
["Oceania", "Austrália", "São Paulo", "Aérea", "maio", 1482], 
["América do Sul", "Peru", "Paraná", "Aérea", "agosto", 1468], 
["América do Norte", "Estados Unidos", "Distrito Federal", "Aérea", "agosto", 1445], 
["América do Sul", "Paraguai", "Mato Grosso do Sul", "Terrestre", "maio", 1441], 
["América do Norte", "Estados Unidos", "Ceará", "Aérea", "setembro", 1038], 
["Europa", "Portugal", "Pernambuco", "Aérea", "outubro", 945], 
["Oceania", "Austrália", "Rio de Janeiro", "Aérea", "outubro", 945], 
["América do Norte", "Estados Unidos", "Ceará", "Aérea", "maio", 872], 
["América do Norte", "Canadá", "Paraná", "Terrestre", "novembro", 864], 
["Oceania", "Nova Zelândia", "São Paulo", "Aérea", "outubro", 811], 
["América do Sul", "Uruguai", "Paraná", "Terrestre", "maio", 802], 
["América do Norte", "Estados Unidos", "Amazonas", "Aérea", "agosto", 755], 
["América do Sul", "Suriname", "Pará", "Aérea", "março", 755], 
["Europa", "Portugal", "Rio Grande do Norte", "Aérea", "abril", 728], 
["Europa", "Suíça", "Ceará", "Aérea", "novembro", 718], 
["Europa", "Suécia", "São Paulo", "Aérea", "agosto", 625], 
["América do Sul", "Venezuela", "Roraima", "Terrestre", "outubro", 616], 
["América do Norte", "Estados Unidos", "Ceará", "Aérea", "dezembro", 412], 
["Oceania", "Nova Zelândia", "São Paulo", "Aérea", "maio", 369], 
["América do Sul", "Suriname", "Pará", "Aérea", "novembro", 331], 
["América do Norte", "Estados Unidos", "Minas Gerais", "Aérea", "setembro", 315], 
["Europa", "Portugal", "Pará", "Aérea", "dezembro", 300], 
["América do Sul", "Chile", "Bahia", "Aérea", "setembro", 216], 
["América do Norte", "Estados Unidos", "Bahia", "Aérea", "dezembro", 203], 
["Oceania", "Austrália", "São Paulo", "Marítima", "fevereiro", 201], 
["África", "Marrocos", "Rio de Janeiro", "Aérea", "junho", 182], 
["América do Norte", "México", "Mato Grosso do Sul", "Terrestre", "setembro", 172], 
["América do Sul", "Paraguai", "Rio Grande do Sul", "Terrestre", "junho", 166], 
["Europa", "Alemanha", "Rio Grande do Norte", "Aérea", "outubro", 156], 
["Europa", "Reino Unido", "Ceará", "Aérea", "agosto", 155], 
["América do Norte", "Canadá", "Amapá", "Fluvial", "janeiro", 150], 
["América do Sul", "Chile", "Rio Grande do Sul", "Terrestre", "outubro", 138], 
["Europa", "Alemanha", "Minas Gerais", "Aérea", "novembro", 137], 
["Europa", "Ucrânia", "Rio de Janeiro", "Aérea", "outubro", 133], 
["América do Sul", "Colômbia", "Minas Gerais", "Aérea", "julho", 126], 
["Oceania", "Nova Zelândia", "Rio de Janeiro", "Aérea", "outubro", 121], 
["América do Sul", "Paraguai", "Paraná", "Aérea", "agosto", 114], 
["América do Norte", "Estados Unidos", "Paraná", "Aérea", "setembro", 105], 
["América do Sul", "Colômbia", "Distrito Federal", "Aérea", "março", 103], 
["Europa", "Turquia", "Ceará", "Aérea", "novembro", 102], 
["Europa", "Bélgica", "Bahia", "Aérea", "julho", 97], 
["Europa", "Noruega", "Rio Grande do Norte", "Aérea", "junho", 93], 
["América do Sul", "Argentina", "Mato Grosso do Sul", "Terrestre", "dezembro", 88], 
["América do Norte", "Estados Unidos", "Rio de Janeiro", "Marítima", "abril", 84], 
["Europa", "Reino Unido", "Pernambuco", "Aérea", "outubro", 79], 
["América do Sul", "Argentina", "Mato Grosso do Sul", "Terrestre", "setembro", 78], 
["Europa", "Alemanha", "Pará", "Aérea", "julho", 75], 
["América do Norte", "Canadá", "Ceará", "Aérea", "dezembro", 71], 
["América do Sul", "Colômbia", "Rio Grande do Sul", "Terrestre", "outubro", 71], 
["Europa", "Suécia", "Ceará", "Aérea", "novembro", 66], 
["América do Sul", "Colômbia", "Bahia", "Aérea", "setembro", 65], 
["América do Norte", "México", "Distrito Federal", "Aérea", "novembro", 58], 
["Europa", "Reino Unido", "Pará", "Aérea", "dezembro", 54], 
["América do Norte", "Canadá", "Amazonas", "Aérea", "agosto", 53], 
["América do Norte", "México", "Distrito Federal", "Aérea", "agosto", 51], 
["Oceania", "Austrália", "Rio Grande do Sul", "Aérea", "abril", 36], 
["América do Norte", "México", "Minas Gerais", "Aérea", "setembro", 35], 
["América do Sul", "Uruguai", "Bahia", "Aérea", "novembro", 32], 
["América do Norte", "Canadá", "Ceará", "Aérea", "setembro", 31], 
["Europa", "Reino Unido", "Rio Grande do Norte", "Aérea", "abril", 31], 
["Europa", "Rússia", "São Paulo", "Marítima", "fevereiro", 29], 
["América do Sul", "Chile", "Santa Catarina", "Aérea", "outubro", 27], 
["África", "Moçambique", "Rio de Janeiro", "Aérea", "junho", 24], 
["América do Norte", "México", "Paraná", "Aérea", "setembro", 22], 
["Europa", "Bélgica", "Rio Grande do Norte", "Aérea", "outubro", 22], 
["América do Norte", "México", "Bahia", "Aérea", "dezembro", 21], 
["Oceania", "Nova Zelândia", "Rio Grande do Sul", "Aérea", "abril", 21], 
["Europa", "Espanha", "Paraná", "Aérea", "março", 20], 
["Europa", "Bélgica", "Distrito Federal", "Aérea", "maio", 17], 
["Europa", "Suécia", "São Paulo", "Marítima", "fevereiro", 17], 
["América do Sul", "Chile", "Distrito Federal", "Aérea", "março", 16], 
["América do Sul", "Venezuela", "Bahia", "Aérea", "novembro", 13], 
["América do Sul", "Equador", "Mato Grosso do Sul", "Terrestre", "maio", 13], 
["América do Sul", "Venezuela", "Pará", "Aérea", "novembro", 13], 
["Europa", "Bélgica", "Amapá", "Fluvial", "janeiro", 12], 
["Ásia", "Índia", "Ceará", "Aérea", "março", 12], 
["América do Sul", "Equador", "Minas Gerais", "Aérea", "julho", 12], 
["Europa", "Áustria", "Pará", "Aérea", "julho", 12], 
["Europa", "Áustria", "Distrito Federal", "Aérea", "maio", 11], 
["Europa", "Áustria", "Rio Grande do Norte", "Aérea", "outubro", 11], 
["Europa", "França", "Paraná", "Aérea", "março", 10], 
["Oceania", "Austrália", "Minas Gerais", "Aérea", "maio", 9], 
["América do Sul", "Peru", "Acre", "Fluvial", "janeiro", 8], 
["Europa", "Ucrânia", "São Paulo", "Marítima", "fevereiro", 8], 
["América do Sul", "Bolívia", "Amapá", "Fluvial", "agosto", 7], 
["Europa", "Espanha", "Amapá", "Fluvial", "janeiro", 7], 
["Oceania", "Nova Zelândia", "São Paulo", "Marítima", "fevereiro", 7], 
["Oceania", "Nova Zelândia", "Minas Gerais", "Aérea", "maio", 6], 
["América do Sul", "Suriname", "Paraná", "Terrestre", "maio", 6]
]

# 1) Quantos turistas de cada continente visitaram o Brasil?
continentes = []
for dado in dados:
    if dado[0] not in continentes:
        continentes.append(dado[0])

visitas = []
for continente in continentes:
    total = 0
    for dado in dados:
        if dado[0] == continente:
            total += dado[5]
    visitas.append(total)
print(continentes)
print(visitas)


plt.figure(figsize=(10,5))
plt.bar(continentes, visitas)

plt.show()

# 2) Quantos turistas de cada país visitaram o Brasil?

paises = []
for dado in dados:
    if dado[1] not in paises:
        paises.append(dado[1])

visitas = []
for pais in paises:
    total = 0
    for dado in dados:
        if dado[1] == pais:
            total += dado[5]
    visitas.append(total)

print(paises)
print(visitas)

plt.figure(figsize=(10,5))
plt.barh(paises, visitas)
plt.show()

# 3) Quantos turistas cada estado brasileiro recebeu?
estados = []
for dado in dados:
    if dado[2] not in estados:
        estados.append(dado[2])

visitas = []
for estado in estados:
    total = 0
    for dado in dados:
        if dado[2] == estado:
            total += dado[5]
    visitas.append(total)

print(estados)
print(visitas)

plt.figure(figsize=(15,10))
plt.barh(estados, visitas)
plt.show()




# 4) Qual a proporção dos modais de transporte utilizados pelos turistas?
modais = []
for dado in dados:
    if dado[3] not in modais:
        modais.append(dado[3])

visitas = []
for modal in modais:
    total = 0
    for dado in dados:
        if modal == dado[3]:
            total += dado[5]
    visitas.append(total)

print(modais)
print(visitas)

plt.figure(figsize=(5,5))
plt.pie(visitas, labels=modais, autopct='1.1f%%')
plt.title('Proporção de modais de transporte')
plt.show()


# 5) Qual a distribuição do números de turistas pelos meses do ano?
meses = ['janeiro', 'fevereiro', 'março', 'abril', 'maio', 'junho', 'julho', 'agosto', 'setembro', 'outubro', 'novembro', 'dezembro']

visitas = []
for mes in meses:
    total = 0
    for dado in dados:
        if mes == dado[4]:
            total += dado[5]
    visitas.append(total)

print(meses)
print(visitas)

meses_abrev = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ']

plt.figure(figsize=(10,5))
plt.plot(meses_abrev, visitas, color="black", marker='o', linestyle= "solid")
plt.title("Distribuição dos números de turistas pelos meses do ano")
plt.xlabel("Meses do ano")
plt.ylabel("Número de turistas")
plt.show()
