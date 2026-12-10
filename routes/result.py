from flask import Blueprint, render_template, request, redirect, url_for
from models import Result

# Blueprintの作成
result_bp = Blueprint('result', __name__, url_prefix='/results')


@result_bp.route('/')
def list():
    results = Result.select()
    return render_template(
        'result_list.html',
        title='勝敗一覧',
        items=results
    )


@result_bp.route('/add', methods=['GET', 'POST'])
def add():

    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        name = request.form['name']
        result = request.form['result']

        Result.create(
            name=name,
            result=result
        )

        return redirect(url_for('result.list'))

    return render_template('result_add.html')


@result_bp.route('/edit/<int:result_id>', methods=['GET', 'POST'])
def edit(result_id):

    result = Result.get_or_none(Result.id == result_id)

    if not result:
        return redirect(url_for('result.list'))

    if request.method == 'POST':
        result.name = request.form['name']
        result.result = request.form['result']
        result.save()

        return redirect(url_for('result.list'))

    return render_template(
        'result_edit.html',
        result=result
    )