from flask import Flask, render_template, request, redirect, url_for
from models import ManejadorDeNotas, Nota

app = Flask(__name__)
manejador = ManejadorDeNotas()

@app.route('/')
def index():
    # Pasar el manejador al template para poder contar las notas
    total_notas = manejador.contar_notas()
    return render_template('index.html', total_notas=total_notas)

@app.route('/listar_notas')
def listar_notas():
    notas = manejador.obtener_todas_las_notas()
    return render_template('listar_notas.html', notas=notas)

@app.route('/crear_nota', methods=['GET', 'POST'])
def crear_nota():
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        contenido = request.form.get('contenido')
        
        if titulo and contenido:
            nueva_nota = Nota(titulo=titulo, contenido=contenido)
            manejador.crear_nota(nueva_nota)
            return redirect(url_for('listar_notas'))
    
    return render_template('crear_nota.html')

@app.route('/editar_nota/<int:id>', methods=['GET', 'POST'])
def editar_nota(id):
    nota = manejador.obtener_nota_por_id(id)
    
    if not nota:
        return redirect(url_for('listar_notas'))
    
    if request.method == 'POST':
        titulo = request.form.get('titulo')
        contenido = request.form.get('contenido')
        
        if titulo and contenido:
            nota_actualizada = Nota(id=id, titulo=titulo, contenido=contenido)
            manejador.actualizar_nota(nota_actualizada)
            return redirect(url_for('listar_notas'))
    
    return render_template('editar_nota.html', nota=nota)

@app.route('/eliminar_nota/<int:id>')
def eliminar_nota(id):
    manejador.eliminar_nota(id)
    return redirect(url_for('listar_notas'))

@app.route('/cancelar')
def cancelar():
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)