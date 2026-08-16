import flet as ft 

def main(page: ft.Page):
    page.title = "Конвертор времени"

    page.window.width = 320
    page.window.height = 500
    page.window.resizable = True

    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    input_field = ft.TextField(
        label="Введите значение",
        width=280,
        keyboard_type=ft.KeyboardType.NUMBER,
        autofocus=True
    )

    unit_selector = ft.Dropdown(
        label="Выберите единицу измерения",
        width=280,
        value="Дни",
        options=[
            ft.dropdown.Option("Дни"),
            ft.dropdown.Option("Часы"),
            ft.dropdown.Option("Минуты"),
            ft.dropdown.Option("Секунды"),    
        ]
    )

    result_fields = {
        'Часы': ft.Text('0', size=16),
        'Минуты': ft.Text('0', size=16),
        'Секунды': ft.Text('0', size=16),
        'Милисекунды': ft.Text('0', size=16),
        'Недели': ft.Text('0', size=16),
    }

    def convert(e):
        try:

            number = float(input_field.value)
            unit = unit_selector.value

            if unit == "Дни":
                hours = number * 24
                minutes = hours * 60
                seconds = minutes * 60
                milliseconds = seconds * 1000
                weeks = number / 7
            
            elif unit == "Часы":
                hours = number
                minutes = hours * 60
                seconds = minutes * 60
                milliseconds = seconds * 1000
                weeks = hours / (24 * 7)

            elif unit == "Минуты":
                minutes = number
                hours = minutes / 60
                seconds = minutes * 60
                milliseconds = seconds * 1000
                weeks = hours / (24 * 7)

            elif unit == "Секунды":
                seconds = number
                minutes = seconds / 60
                hours = minutes / 60
                milliseconds = seconds * 1000
                weeks = hours / (24 * 7)

            elif unit == "Милисекунды":
                milliseconds = number
                seconds = milliseconds / 1000
                minutes = seconds / 60
                hours = minutes / 60
                weeks = hours / (24 * 7)

            result_fields["Часы"].value = f"{hours:.2f}"
            result_fields["Минуты"].value = f"{minutes:.2f}"
            result_fields["Секунды"].value = f"{seconds:.2f}"
            result_fields["Милисекунды"].value = f"{milliseconds:.2f}"
            result_fields["Недели"].value = f"{weeks:.2f}"
            input_field.error_text = None
  
        except ValueError:
            for key in result_fields:
                        result_fields[key].value = "0"
            input_field.error_text = "Еблан введи число.."
        finally:
             page.update()

    def reset(e):
        input_field.value = ""
        input_field.error_text = None
        for key in result_fields:
            result_fields[key].value = "0"

        page.update()
        

    page.add(
        ft.Column(
            [
                unit_selector,
                input_field,
                ft.Button(content="Конвертировать", on_click=convert),
                ft.Button(content="Сброс", on_click=reset),
                ft.Divider(),
                ft.Column(
                    [
                        ft.Row([ft.Text(f"{key}: ", size=14),result_fields[key]])
                        for key in result_fields
                    ],
                    spacing=5
                )

            ],
            spacing=15,
            alignment=ft.MainAxisAlignment.CENTER
        )
    )



if __name__ == "__main__":
    ft.run(main)