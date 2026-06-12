# EduControl

## Descripción

EduControl es un sistema de gestión de cursos desarrollado bajo una arquitectura de microservicios utilizando FastAPI, GraphQL, MySQL, Docker, NGINX y JWT.

El sistema permite la administración de cursos, registro de alumnos, inscripción de estudiantes, autenticación segura mediante tokens JWT y consultas tanto mediante REST como GraphQL.

El proyecto fue desarrollado como parte del Proyecto Final del curso de Programación III de la Universidad Panamericana.

---

# Arquitectura General

```text
Frontend Web (HTML + CSS + JavaScript)
                │
                ▼
        NGINX API Gateway
                │
 ┌──────────────┼──────────────┐
 │              │              │
 ▼              ▼              ▼
Auth API     REST API     GraphQL API
                │
                ▼
              MySQL
```

---

# Tecnologías Utilizadas

* Python 3.12
* FastAPI
* Strawberry GraphQL
* SQLAlchemy
* MySQL 8
* JWT (JSON Web Tokens)
* Docker
* Docker Compose
* NGINX
* HTML5
* CSS3
* JavaScript
* Pytest

---

# Funcionalidades del Sistema

El sistema permite:

* Inicio de sesión mediante JWT.
* Registro de alumnos.
* Creación de cursos.
* Consulta de cursos mediante REST.
* Consulta de cursos mediante GraphQL.
* Inscripción de alumnos en cursos.
* Control automático de cupos disponibles.
* Visualización de inscripciones agrupadas por curso.
* Administración desde interfaz web.
* Protección de endpoints mediante autenticación.

---

# Microservicios

## Auth API

Responsable de:

* Login de usuarios.
* Generación de tokens JWT.
* Validación de credenciales.

Endpoint principal:

```http
POST /auth/login
```

---

## REST API

Responsable de:

* Crear cursos.
* Consultar cursos.
* Actualizar cursos.
* Eliminar cursos.
* Registrar alumnos.
* Gestionar inscripciones.

### Endpoints de Cursos

```http
GET    /api/cursos/
GET    /api/cursos/{id}
POST   /api/cursos/
PUT    /api/cursos/{id}
DELETE /api/cursos/{id}
```

### Endpoints de Usuarios

```http
GET  /api/usuarios/
POST /api/usuarios/
```

### Endpoints de Inscripciones

```http
GET  /api/inscripciones/
GET  /api/inscripciones/resumen
POST /api/inscripciones/
```

---

## GraphQL API

Permite realizar consultas y mutaciones mediante GraphQL.

### Query: Cursos

```graphql
query {
  cursos {
    id
    nombre
    descripcion
  }
}
```

### Query: Curso por ID

```graphql
query {
  curso(id: 1) {
    id
    nombre
    descripcion
  }
}
```

### Mutation: Crear Curso

```graphql
mutation {
  crearCurso(
    nombre: "Programación"
    descripcion: "Curso de Python"
  ) {
    id
    nombre
  }
}
```

### Mutation: Actualizar Curso

```graphql
mutation {
  actualizarCurso(
    id: 1
    nombre: "Programación Avanzada"
    descripcion: "Python Avanzado"
  ) {
    id
    nombre
  }
}
```

---

# Seguridad JWT

Los siguientes endpoints están protegidos mediante JWT:

```http
POST   /api/cursos/
PUT    /api/cursos/{id}
DELETE /api/cursos/{id}

POST   /api/inscripciones/
GET    /api/inscripciones/
GET    /api/inscripciones/resumen
```

Para acceder a ellos es necesario enviar:

```http
Authorization: Bearer TOKEN
```

---

# Base de Datos

Motor utilizado:

```text
MySQL 8
```

## Tabla usuarios

Campos:

* id
* nombre
* email
* password
* rol

---

## Tabla cursos

Campos:

* id
* nombre
* descripcion
* cupo
* creador_id

---

## Tabla inscripciones

Campos:

* id
* usuario_id
* curso_id
* fecha

---

## Relaciones

```text
Usuarios (1)
      │
      │
      ▼
Inscripciones (N)
      ▲
      │
      │
Cursos (1)
```

La tabla inscripciones implementa una relación N:N entre usuarios y cursos.

---

# Frontend

El sistema cuenta con una interfaz web que incluye:

* Pantalla de Login.
* Dashboard Administrativo.
* Registro de alumnos.
* Creación de cursos.
* Consulta de cursos REST.
* Consulta de cursos GraphQL.
* Inscripción de alumnos.
* Visualización de inscripciones agrupadas por curso.

---

# Docker

Para ejecutar el sistema:

```bash
docker compose up --build -d
```

Servicios incluidos:

* MySQL
* phpMyAdmin
* Auth API
* REST API
* GraphQL API
* Frontend Web
* NGINX API Gateway

---

# Acceso al Sistema

## Frontend

```text
http://localhost:3000
```

## REST API

```text
http://localhost/api
```

## GraphQL

```text
http://localhost/graphql
```

## Swagger

```text
http://localhost/api/docs
```

## phpMyAdmin

```text
http://localhost:8080
```

---

# Pruebas

Se implementaron pruebas utilizando Pytest.

Resultado:

```text
7 passed
```

Cobertura:

* Login correcto.
* Validación JWT.
* Consulta REST.
* Creación de cursos REST.
* Consulta GraphQL.
* Mutaciones GraphQL.
* Integración completa entre autenticación y cursos.

---

# Estructura del Proyecto

```text
edu-control/
│
├── frontend/
│
├── services/
│   ├── auth-api/
│   ├── rest-api/
│   ├── graphql-api/
│   ├── gateway/
│   └── db/
│
├── tests/
│   ├── test_auth.py
│   ├── test_rest.py
│   ├── test_graphql.py
│   └── test_integration.py
│
├── docker-compose.yml
│
└── README.md
```

---

# Usuario de Prueba

```text
Correo:
admin@educontrol.com

Contraseña:
123456
```

---

# Autor

Jefferson Perez
Anthony Sub

Universidad Panamericana

Programación III

Proyecto Final de Microservicios

2026
