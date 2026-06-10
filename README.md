# EduControl

## Descripción

EduControl es un sistema de gestión de cursos desarrollado bajo una arquitectura de microservicios utilizando FastAPI, GraphQL, MySQL, Docker y NGINX.

El sistema permite la autenticación mediante JWT, la gestión de cursos mediante una API REST, consultas mediante GraphQL y una interfaz web para la administración de cursos.

---

# Arquitectura

Frontend Web

↓

NGINX API Gateway

↓

Auth API | REST API | GraphQL API

↓

MySQL

---

# Tecnologías Utilizadas

* Python 3.12
* FastAPI
* GraphQL
* MySQL 8
* SQLAlchemy
* JWT
* Docker
* Docker Compose
* NGINX
* HTML
* CSS
* JavaScript
* Pytest

---

# Microservicios

## Auth API

Responsable de:

* Login de usuarios
* Generación de JWT
* Validación de tokens

Endpoint principal:

```http
POST /auth/login
```

---

## REST API

Responsable de:

* Crear cursos
* Consultar cursos
* Actualizar cursos
* Eliminar cursos

Endpoints:

```http
GET /api/cursos/
GET /api/cursos/{id}
POST /api/cursos/
PUT /api/cursos/{id}
DELETE /api/cursos/{id}
```

---

## GraphQL API

Permite consultar información mediante GraphQL.

Ejemplo:

```graphql
query {
  cursos {
    id
    nombre
    descripcion
  }
}
```

---

# Base de Datos

Motor:

```text
MySQL 8
```

Tabla principal:

```sql
cursos
```

Campos:

* id
* nombre
* descripcion
* cupo

---

# Frontend

El sistema posee:

* Inicio de sesión
* Dashboard administrativo
* Creación de cursos
* Consulta de cursos REST
* Consulta de cursos GraphQL

---

# Pruebas

Se implementaron pruebas utilizando Pytest.

Resultado:

```text
7 passed
```

Cobertura:

* Login
* JWT
* REST API
* GraphQL API
* Integración completa

---

# Docker

Para ejecutar el proyecto:

```bash
docker compose up --build -d
```

Servicios:

* MySQL
* phpMyAdmin
* Auth API
* REST API
* GraphQL API
* NGINX Gateway

---

# Usuario de Prueba

```text
Correo:
admin@educontrol.com

Contraseña:
123456
```

---

# Autores

Jefferson Perez

Universidad Panamericana

Proyecto Final – Programación III

2026
