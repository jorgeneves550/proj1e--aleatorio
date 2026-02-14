def on_button_pressed_a():
    global numero, contagem
    if len(list2) != 0:
        numero = list2._pick_random()
        radio.send_number(numero)
        contagem += 1
        basic.show_number(numero)
        list2.remove_at(list2.index_of(numero))
    else:
        basic.show_icon(IconNames.NO)
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_b():
    global list2, contagem
    list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    contagem = 0
    basic.show_number(contagem)
input.on_button_pressed(Button.B, on_button_pressed_b)

numero = 0
contagem = 0
list2: List[number] = []
radio.set_group(1)
list2 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
contagem = 0
basic.show_number(contagem)