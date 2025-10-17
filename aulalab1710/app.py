from flask import Flask, render_template, request, jsonify, abort
import math

app = Flask(__name__)

PRODUTOS = [
    {"id": 1, "nome": "Notebook gamer X", "preço": 5200.00},
    {"id": 2, "nome": "Mouse sem fio", "preço": 150.00},
    {"id": 3, "nome": "Teclado Mecânico RGD", "preço": 350.00},
    {"id": 4, "nome": "Monitor 27 polegadas", "preço": 1800.00},
    {"id": 5, "nome": "Fone gamer", "preço": 120.00},
    {"id": 6, "nome": "Suporte para notebook", "preço": 60.00},
]

@app.route('/produtos')
def listar_produtos():
    return render_template('produtos.html', produtos=PRODUTOS)

@app.route('/produtos_paginados')
def listar_produtos_paginados():
    page = request.args.get('page', 1, type=int)
    per_page = 5

    start = (page - 1) * per_page
    end = start + per_page
    total_pages = math.ceil(len(PRODUTOS) / per_page)

    produtos_da_pagina = PRODUTOS[start:end]
    return render_template('produtos_paginados.html', produtos=produtos_da_pagina, page=page, total_pages=total_pages)

@app.route('/produto/<int:produto_id>')
def detalhe_produto(produto_id):
    produto_encontrado = None
    for produto in PRODUTOS:
        if produto['id'] == produto_id:
            produto_encontrado = produto
            break
    if produto_encontrado is None:
        abort(404)
    return render_template('detalhe_produto.html', produto=produto_encontrado)

@app.route('/api/buscar-produto', methods=['POST'])
def buscar_produto():
    dados = request.get_json()
    nome_produto = dados.get('nome', '').lower()

    resultado = [p for p in PRODUTOS if nome_produto in p['nome'].lower()]
    return jsonify({'produtos_encontrados': resultado})

if __name__ == '__main__':
    app.run(debug=True)
