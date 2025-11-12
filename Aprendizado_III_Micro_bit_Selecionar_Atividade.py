# Selecionar atividade aleatóriamente
random_number = 0
# variável número
# Função para apertar o botão  A

def on_button_pressed_a():
    global random_number
    # Rodar números de 1 à  6;
    random_number = randint(1, 6)
    if random_number == 1:
        # Se  sair o número 1;
        basic.show_string("ESTUDAR")
    elif random_number == 2:
        # Se  sair o número 2;
        basic.show_string("ASSISTIR UM FILME")
    elif random_number == 3:
        # Se  sair o número 3;
        basic.show_string("JOGAR FUTEBOL")
    elif random_number == 4:
        # Se  sair o número 4;
        basic.show_string("LER UM LIVRO")
    elif random_number == 5:
        # Se  sair o número 5;
        basic.show_string("ESCUTAR MUSICA")
    else:
        # Última atividade, que será o  número 6;
        basic.show_string("CORRER")
input.on_button_pressed(Button.A, on_button_pressed_a)
