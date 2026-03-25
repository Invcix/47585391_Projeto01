import subprocess
from datetime import datetime, timedelta

subprocess.run ('cls', shell=True)

def formata_valor(valor):
    return f'R$ {valor:.2f}'.replace('.', ',').replace(',', '.')
try:
    investimento = input("Escolha o tipo de investimento (CDB ou LCI): ")
    valor_capital = float(input("Digite o valor do capital: "))
    taxaJuros = float(input("Digite a taxa de juros mensal (em %): "))
    prazo = int(input("Digite o número de meses: "))
    input("\nDigite enter para calcular o montante...")
    montante = valor_capital*(1+taxaJuros/100)**prazo
    hoje = datetime.now()
    vencimento = hoje + timedelta(days=30*prazo)

except ValueError: 
    print("Entrada inválida! \nInsira valores numéricos para o capita, taxa de juros e meses.")
else: 
    print("\nResumo do invetimento: ")
    print(f'Tipo de investimento: {investimento}')
    print(f'Capital inicial: R${formata_valor(valor_capital)}')
    print(f'Taxa de juros: {formata_valor(taxaJuros)}%')
    print(f'Prazo: {prazo}')
    print(f'Montante: R${formata_valor(montante)}')

    print("\nDatas:")
    print(f"Aplicação {hoje.strftime('%d/%m/%Y')}")
    print(f"Vencimento: {vencimento.strftime('%d/%m/%Y')}")

(input("Pressione Enter para sair..."))


    