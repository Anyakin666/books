from flask import Flask, render_template, request, redirect, url_for, abort

app = Flask(__name__)

books = [
    {'id': 1, 'title': 'Безнадёга', 'author': 'Стивен Кинг', 'year': 1996, 'status': 'прочитано'},
    {'id': 2, 'title': 'Демиан', 'author': 'Герман Гессе', 'year': 1919, 'status': 'прочитано'},
    {'id': 3, 'title': 'Путешествие в страну Востока', 'author': 'Герман Гессе', 'year': 1932, 'status': 'прочитано'},
    {'id': 4, 'title': 'Зверобой', 'author': 'Фенимор Купер', 'year': 1841, 'status': 'прочитано'},
    {'id': 5, 'title': 'Бог как иллюзия', 'author': 'Ричард Докинз', 'year': 2006, 'status': 'прочитано'},
    {'id': 6, 'title': 'Эгоистичный ген', 'author': 'Ричард Докинз', 'year': 1976, 'status': 'прочитано'},
    {'id': 7, 'title': 'Гарри Поттер и Дары Смерти', 'author': 'Дж. К. Роулинг', 'year': 2007, 'status': 'прочитано'},
    {'id': 8, 'title': 'Долорес Клейборн', 'author': 'Стивен Кинг', 'year': 1992, 'status': 'хочу прочитать'},
    {'id': 9, 'title': 'Хоббит, или Туда и обратно', 'author': 'Дж. Р. Р. Толкин', 'year': 1937, 'status': 'хочу прочитать'},
    {'id': 10, 'title': 'Ангелы и демоны', 'author': 'Дэн Браун', 'year': 2000, 'status': 'читаю'},
]
next_id = 11

@app.route("/")
def index():
    query = request.args.get('q', '')
    if query:
        filtered = [b for b in books if query.lower() in b['title'].lower()]
    else:
        filtered = books
    return render_template('index.html', books=filtered, query=query)


@app.route("/books/<int:book_id>")
def show(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        abort(404)
    return render_template('show.html', book=book)


@app.route("/add", methods=["GET", "POST"])
def add():
    global next_id
    if request.method == "POST":
        book = {
            'id': next_id,
            'title': request.form['title'],
            'author': request.form['author'],
            'year': request.form['year'],
            'status': request.form['status'],
        }
        books.append(book)
        next_id += 1
        return redirect(url_for('index'))
    return render_template('add.html')


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit(book_id):
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        abort(404)

    if request.method == "POST":
        book['title'] = request.form['title']
        book['author'] = request.form['author']
        book['year'] = request.form['year']
        book['status'] = request.form['status']
        return redirect(url_for('index'))

    return render_template('edit.html', book=book)


@app.route("/delete/<int:book_id>", methods=["POST"])
def delete(book_id):
    global books
    book = next((b for b in books if b['id'] == book_id), None)
    if book is None:
        abort(404)
    books = [b for b in books if b['id'] != book_id]
    return redirect(url_for('index'))


if __name__ == "__main__":
    app.run(debug=True)