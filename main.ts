input.onButtonPressed(Button.A, function on_button_pressed_a() {
    
    if (list2.length != 0) {
        numero = list2._pickRandom()
        radio.sendNumber(numero)
        contagem += 1
        basic.showNumber(numero)
        list2.removeAt(list2.indexOf(numero))
    } else {
        basic.showIcon(IconNames.No)
    }
    
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    
    list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    contagem = 0
    basic.showNumber(contagem)
})
let numero = 0
let contagem = 0
let list2 : number[] = []
radio.setGroup(1)
list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
contagem = 0
basic.showNumber(contagem)
