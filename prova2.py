JORNADA_PADRAO = 44  

try:
    horas_trabalhadas = float(input("Digite o total de horas trabalhadas na semana: "))
except ValueError:
    print("Entrada inválida. Por favor, digite um número para as horas.")
    exit() 

if horas_trabalhadas > JORNADA_PADRAO:
    horas_extras = horas_trabalhadas - JORNADA_PADRAO
    print(f"\nATENÇÃO: Houve {horas_extras:.2f} horas extras nesta semana.")

    try:
        valor_hora_normal = float(input("Digite o valor da hora normal (R$): "))
    except ValueError:
        print("Entrada inválida para o valor da hora. Não será possível calcular o valor a pagar.")
    else:
        
        valor_hora_extra_unitaria = valor_hora_normal * 1.5
        
        
        total_a_pagar_extras = horas_extras * valor_hora_extra_unitaria
        
        print("-" * 30)
        print(f"Valor da Hora Normal: R$ {valor_hora_normal:.2f}")
        print(f"Valor da Hora Extra (1.5x): R$ {valor_hora_extra_unitaria:.2f}")
        print(f"Total a pagar por {horas_extras:.2f}h extras: R$ {total_a_pagar_extras:.2f}")
        print("-" * 30)

elif horas_trabalhadas == JORNADA_PADRAO:
   
    print("\nA jornada de trabalho foi cumprida exatamente (44 horas).")

else:
    
    print("\nA jornada de trabalho foi cumprida corretamente. Não há horas extras a pagar.")

