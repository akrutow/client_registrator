from nicegui import ui, app
import httpx

from dotenv import load_dotenv
import os


load_dotenv()
API_URL = f'http://{os.getenv('API_HOST')}:{os.getenv('API_PORT')}/api'


@ui.page('/registration')
def registration():
    with ui.column().classes('min-h-screen items-center justify-center w-full'):
        with ui.card().classes('w-full max-w-md p-8 shadow-xl'):
            ui.label('Регистрация').classes('text-2xl font-bold text-center mb-6')

            login_reg = ui.input('Email').classes('w-full')
            password_reg = ui.input('Пароль', password=True, password_toggle_button=True).classes('w-full')
            password_repeat = ui.input('Повторите пароль', password=True, password_toggle_button=True).classes('w-full')
            error_label = ui.label('').classes('text-red-500 text-sm')

            async def register():
                error_label.text = ''
                if not login_reg.value:
                    error_label.text = 'Поле email не заполнено'
                    return
                if not password_reg.value:
                    error_label.text = 'Поле пароль не заполнено'
                    return
                if password_reg.value != password_repeat.value:
                    error_label.text = 'Пароли не совпадают'
                    return

                async with httpx.AsyncClient() as client:
                    response = await client.post(
                        f'{API_URL}/users/',
                        json={'email': login_reg.value, 'password': password_reg.value}
                    )

                    data = response.json()

                    if data.get('id'):
                        ui.navigate.to('/login')
                    else:
                        error_label.text = data.get('error', 'Ошибка')

            ui.button('Зарегистрироваться', on_click=register).classes('w-full mt-4')