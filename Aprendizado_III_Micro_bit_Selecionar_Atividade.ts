// Selecionar atividade aleatóriamente
let random_number = 0 // variável número
// Função para apertar o botão  A
input.onButtonPressed(Button.A, function () {
 //  Rodar números de 1 à  6;
    random_number = randint(1, 6)
    if (random_number == 1) {
    // Se  sair o número 1;
        basic.showString("ESTUDAR")
    } else if (random_number == 2) {
        // Se  sair o número 2;
        basic.showString("ASSISTIR UM FILME")
    } else if (random_number == 3) {
    // Se  sair o número 3;
        basic.showString("JOGAR FUTEBOL")
    } else if (random_number == 4) {
    // Se  sair o número 4;
        basic.showString("LER UM LIVRO")
    } else if (random_number == 5) {
    // Se  sair o número 5;
        basic.showString("ESCUTAR MUSICA")
    } else {
    // Última atividade, que será o  número 6;
        basic.showString("CORRER")
    }
})
