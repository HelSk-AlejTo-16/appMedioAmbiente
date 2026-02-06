from flask import Flask,render_template
import os


base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app = Flask(
    __name__,
    static_folder=os.path.join(base_dir, 'static'),
    template_folder=os.path.join(base_dir, 'templates')
)

@app.route('/')
def index():
    return render_template(
        'index.html',
        breadcrumb=["Inicio"]
    )

@app.route('/sistema-ambiental')
def sistema():
    return render_template(
        'sistema.html',
        breadcrumb=["Inicio", "Sistema de Gestión Ambiental"]
    )

@app.route('/futuro')
def futuro():
    return render_template(
        'futuro.html',
        breadcrumb = ["Inicio", "Futuro del Planeta"
        ]
    )

@app.route('/tres-r')
def tres_r():
    return render_template(
        'tres_r.html',
        breadcrumb=["Inicio", "Las 3 R"]
    )
@app.route('/estadisticas')
def estadisticas():
    return render_template(
        'estadisticas.html',
        breadcrumb=["Inicio", "Estadísticas"]
    )
if __name__ == '__main__':
    app.run(debug=True)
