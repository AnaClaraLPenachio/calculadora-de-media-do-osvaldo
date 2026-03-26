# Solicitando as notas ao usuário
# Usamos float() para permitir números decimais (ex: 70.5)
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))
nota3 = float(input("Digite a terceira nota: "))

# Calculando a média
media = (nota1 + nota2 + nota3) / 3

# Exibindo a média formatada com duas casas decimais
print(f"\nA média do aluno foi: {media:.2f}")

# Teste condicional para aprovação
if media >= 60:
    print("Resultado: Aluno APROVADO")
else:
    print("Resultado: Aluno REPROVADO")