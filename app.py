from flask import Flask, jsonify, request

app = Flask(__name__)

#Repositorio temporal de datos

libros = {
    101: {"id": 101, "Titulo": "Clean Code", "Autor": "Robert C. Martin", "disponible": True},
    102: {"id": 102, "Titulo": "Python Crash", "Autor": "Eric  Matthens", "disponible": True},
    103: {"id": 103, "Titulo": "Architecture Patterns", "Autor": "GoF", "disponible": False}
}

@app.get("/")
def inicio():
    return jsonify(
        {
            "mensaje": "API REST de bibblioteca universitaria",
            "version": "1.0",
            "endpoints": [
                "GET /libros" #muestra todos los libros
                "GET /libros/<id>", #Informacion de un libro
                "POST /libros", #crear un libro nuevo
                "PUT /libros", #Modificar la disponibilidad
                "DELETE /libros/<id>" #borrar un libro
            ]
        }
    )

if __name__ == "__main__":
    app.run(debug=True)