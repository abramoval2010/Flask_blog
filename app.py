from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def blog():
    # Данные для таблицы
    disciplines = [
        {
            'name': 'Python основы',
            'progress': '85%',
            'homework': '90%',
            'comments': 'Уверенное владение синтаксисом, функциями, ООП'
        },
        {
            'name': 'Flask фреймворк',
            'progress': '75%',
            'homework': '80%',
            'comments': 'Создание маршрутов, шаблонов, работа с формами'
        },
        {
            'name': 'HTML/CSS',
            'progress': '70%',
            'homework': '65%',
            'comments': 'В процессе изучения'
        },
        {
            'name': 'Базы данных (SQL)',
            'progress': '50%',
            'homework': '45%',
            'comments': 'Базовые запросы, JOIN'
        },
        #{
        #    'name': 'JavaScript',
        #    'progress': '40%',
        #    'homework': '35%',
        #    'comments': 'Начальный уровень'
        #},
        {
            'name': 'Git и GitHub',
            'progress': '60%',
            'homework': '55%',
            'comments': 'Основные команды'
        },
        {
            'name': 'REST API',
            'progress': '0%',
            'homework': '0%',
            'comments': 'Планирую изучить'
        },
        {
            'name': 'Docker',
            'progress': '20%',
            'homework': '15%',
            'comments': 'Планирую изучить'
        }
    ]

    return render_template('index.html', disciplines=disciplines)


if __name__ == '__main__':
    app.run(debug=True)