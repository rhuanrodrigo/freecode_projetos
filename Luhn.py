#Aqui definimos uma váriavel com número do cartão,
#fazemos um reverso nos números dele utilizando [::-1]
#criamos uma função para rodar qualquer cartão

def verify_card_number(card_number):
    card_number_reversed = card_number[::-1]
    print(card_number_reversed)

    #Vamos separar os números impares (de 2 em 2)
    odd_digits = card_number_reversed[::2]

    #Agora os números pares(de 2 em 2)
    even_digits = card_number_reversed[1::2]

    print(f'impares: {odd_digits}')
    print(f'pares: {even_digits}')

    #Vou criar um loop para passar por cada posição dos impares
    sum_of_odd_digits = 0
    for digit in odd_digits:
        sum_of_odd_digits += int(digit)
    #soma dos pares com o dobro
    sum_of_even_digits = 0
    for digit in even_digits:
        dobro = int(digit) * 2

    #Vamos dobrar as posições
        if dobro > 9:
    # vamos tomar como base o número 7 para a explicacão a seguir
    # dobro // 10 (divisão inteira) "Quantas vezes o 10 cabe dentro do 14? a respota é 1. ele pegou nesse caso o segundo digito)
    #dobro % 10 (Resto da divisão) "Quanto sobra se eu tirar 10 do 14? A resposta é 4. ele pegou o segundo digito( a unidade)
    # E realiza a somo 1+4 = 5
            dobro = (dobro // 10) + (dobro % 10)
        sum_of_even_digits += dobro

    total = sum_of_odd_digits + sum_of_even_digits

    return total % 10 == 0

meu_cartao = '4108633689447952'
if verify_card_number(meu_cartao):
    print("O cartão é legitimo")
else:
    print("Opa, esse cartão é falso")

