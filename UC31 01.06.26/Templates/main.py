@app.route('/cadastrar', methods=['GET', 'POST'])
def cadastrar():
    mensagem = ""

    if request.method == 'POST' :
        nome = request.form['nome']
        if not nome:
            usuarios.append(nome)
            mensagem = "O campo nome é obrigatório!"
        else:
            mensagem = f"Cdastro realizado com sucesso! Bem-vindo, {nome}!"

            return render_template('')
   