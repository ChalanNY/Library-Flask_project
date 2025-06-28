from flask import Flask, request, render_template

app = Flask(__name__)

authors = []
books = []
read_status = []

@app.route('/details', methods=['GET', 'POST'])
def details():
    if request.method == 'POST':
        author = request.form.get('author')
        book = request.form.get('book')
        read = request.form.get('read')

        authors.append(author)
        books.append(book)
        read_status.append(read)

        return render_template('success.html', author=author, book=book, read=read)
    else:
        return render_template('reg.html')

@app.route('/view')
def view():
    data = zip(authors, books, read_status)
    return render_template('view.html', data=data)

if __name__ == '__main__':
    app.run(debug=True)

