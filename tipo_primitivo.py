# Identificador de informações de variável

a = input("digite algo:\n") 

print(f"A variável é do tipo: {type(a)}")

print(f'Tem espaços? \n{a.isspace()}')
print(f'É um número? \n{a.isnumeric()}')
print(f'É alfabético? \n{a.isalpha()}')
print(f'É alfanumérico? \n{a.isalnum()}')
print(f'Está em minúscula? \n{a.islower()}')
print(f'Está em maiúscula? \n{a.isupper()}')
print(f'Está capitalizada? \n{a.istitle()}')