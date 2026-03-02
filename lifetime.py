from flask import Flask
from sqlalchemy import sql 
app = Flask(__name__)

#DIC
my_dic = {'KEY_1': 45, 'KEY_2':"Delivery", 'KEY_3': 'casa'}

# Fase de configuracao
app.config['FOO'] = 'bar'
app.config['NAME_APP'] = 'delivery'
app.config['EXEMPLO'] = 'meu exemplo'

# Registro de rotas
app.route('/')
app.add_url_rule('/', args[])

# Registro dos blueprints
app.register_blueprint('name_blueprint')

# Registro de metodos de autentificacao
admin.init_app(app)
db.init_app(app)

# Registro de hooks
@app.before_request
def before():
    pass

@app.errorhandler(404)
def not_found(error):
    return 'NAO ENCONTRADO', 404

# Registro de factories secundarias
views.init_app(app)
extension.init_app(app)

# Contexto de aplicacao
current_app

# Criar uma extensao
from flask import current_app

def exemplo():
    valor = current_app.config['FOO']
    return valor 


## Contexto de request
# cabecalhos HTTP
# parametros URL
# validar dados de formularios
# sessoes (db, cliente)
# objeto request 

from flask import request

@app.route('/')
def hello():
    name = request.args.get("nome")
    return f'Ola {nome}'
