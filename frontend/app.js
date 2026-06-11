const API_URL = "";

function obtenerToken() {
  return localStorage.getItem("token");
}

async function login() {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  const response = await fetch(`${API_URL}/auth/login`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ email, password })
  });

  const data = await response.json();

  if (response.ok) {
    localStorage.setItem("token", data.access_token);
    window.location.href = "dashboard.html";
  } else {
    document.getElementById("loginMsg").innerText =
      "❌ Credenciales inválidas";
  }
}

function verificarSesion() {
  const token = obtenerToken();

  if (!token) {
    window.location.href = "index.html";
  }
}

function logout() {
  localStorage.removeItem("token");
  window.location.href = "index.html";
}

async function crearCurso() {
  const token = obtenerToken();

  const nombre = document.getElementById("nombre").value;
  const descripcion = document.getElementById("descripcion").value;
  const cupo = parseInt(document.getElementById("cupo").value);

  const response = await fetch(`${API_URL}/api/cursos/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${token}`
    },
    body: JSON.stringify({
      nombre,
      descripcion,
      cupo
    })
  });

  if (response.ok) {
    alert("✅ Curso creado correctamente");

    document.getElementById("nombre").value = "";
    document.getElementById("descripcion").value = "";
    document.getElementById("cupo").value = "";

    listarCursos();
    cargarCursosInscripcion();

  } else {
    const error = await response.text();
    console.log(error);
    alert("❌ Error al crear curso");
  }
}

async function listarCursos() {
  const response = await fetch(`${API_URL}/api/cursos/`);
  const cursos = await response.json();

  const lista = document.getElementById("listaCursos");
  const totalCursos = document.getElementById("totalCursos");

  if (!lista) return;

  lista.innerHTML = "";

  if (totalCursos) {
    totalCursos.innerText = cursos.length;
  }

  cursos.forEach(curso => {
    const item = document.createElement("li");
    item.className = "curso-item";

    item.innerHTML = `
      <div>
        <strong>${curso.nombre}</strong>
        <p>${curso.descripcion}</p>
        <small>ID Curso: ${curso.id}</small>
      </div>

      <div class="curso-meta">
        <span>Cupo: ${curso.cupo}</span>
        <em>${curso.cupo > 0 ? "Disponible" : "Sin cupos"}</em>
      </div>
    `;

    lista.appendChild(item);
  });
}

async function listarCursosGraphQL() {
  const query = `
    query {
      cursos {
        id
        nombre
        descripcion
      }
    }
  `;

  const response = await fetch(`${API_URL}/graphql/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ query })
  });

  const data = await response.json();

  const lista = document.getElementById("listaGraphQL");

  if (!lista) return;

  lista.innerHTML = "";

  data.data.cursos.forEach(curso => {
    const item = document.createElement("li");
    item.className = "curso-item";

    item.innerHTML = `
      <div>
        <strong>${curso.nombre}</strong>
        <p>${curso.descripcion}</p>
      </div>

      <div class="curso-meta">
        <em>GraphQL</em>
      </div>
    `;

    lista.appendChild(item);
  });
}

async function cargarUsuarios() {
  const response = await fetch(`${API_URL}/api/usuarios/`);
  const usuarios = await response.json();

  const select = document.getElementById("usuarioInscripcion");

  if (!select) return;

  select.innerHTML = "";

  usuarios.forEach(usuario => {
    const option = document.createElement("option");

    option.value = usuario.id;
    option.textContent = usuario.nombre;

    select.appendChild(option);
  });
}

async function cargarCursosInscripcion() {
  const response = await fetch(`${API_URL}/api/cursos/`);
  const cursos = await response.json();

  const select = document.getElementById("cursoInscripcion");

  if (!select) return;

  select.innerHTML = `
    <option value="">Seleccione un curso</option>
  `;

  cursos.forEach(curso => {
    const option = document.createElement("option");

    option.value = curso.id;
    option.textContent =
      `${curso.nombre} - Cupos disponibles: ${curso.cupo}`;

    if (curso.cupo <= 0) {
      option.disabled = true;
      option.textContent =
        `${curso.nombre} - Sin cupos`;
    }

    select.appendChild(option);
  });
}

async function inscribirAlumno() {
  const token = obtenerToken();

  const usuario_id =
    parseInt(document.getElementById("usuarioInscripcion").value);

  const curso_id =
    parseInt(document.getElementById("cursoInscripcion").value);

  if (!usuario_id || !curso_id) {
    alert("Seleccione un alumno y un curso");
    return;
  }

  const response = await fetch(`${API_URL}/api/inscripciones/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      "Authorization": `Bearer ${token}`
    },
    body: JSON.stringify({
      usuario_id,
      curso_id
    })
  });

  if (response.ok) {
    alert("✅ Alumno inscrito correctamente");

    listarCursos();
    cargarCursosInscripcion();
    listarInscripciones();

  } else {
    const error = await response.json();
    alert(error.detail || "Error al inscribir alumno");
  }
}

async function listarInscripciones() {
  const token = obtenerToken();

  const response = await fetch(`${API_URL}/api/inscripciones/resumen`, {
    headers: {
      "Authorization": `Bearer ${token}`
    }
  });

  const resumen = await response.json();

  const lista = document.getElementById("listaInscripciones");

  if (!lista) return;

  lista.innerHTML = "";

  if (resumen.length === 0) {
    const item = document.createElement("li");
    item.className = "curso-item";
    item.innerHTML = `
      <div>
        <strong>No hay inscripciones registradas</strong>
        <p>Cuando inscribas alumnos, aparecerán aquí agrupados por curso.</p>
      </div>
    `;
    lista.appendChild(item);
    return;
  }

  resumen.forEach(grupo => {
    const item = document.createElement("li");
    item.className = "curso-item inscripcion-grupo";

    const alumnosHTML = grupo.alumnos
      .map(alumno => `<li>👤 ${alumno.nombre}</li>`)
      .join("");

    item.innerHTML = `
      <div>
        <strong>📚 ${grupo.curso}</strong>
        <p>${grupo.alumnos.length} alumno(s) inscrito(s)</p>

        <ul class="alumnos-lista">
          ${alumnosHTML}
        </ul>
      </div>

      <div class="curso-meta">
        <em>Curso ID: ${grupo.curso_id}</em>
      </div>
    `;

    lista.appendChild(item);
  });
}

async function crearAlumno() {
  const nombre = document.getElementById("nombreAlumno").value;
  const email = document.getElementById("emailAlumno").value;
  const password = document.getElementById("passwordAlumno").value;

  const response = await fetch(`${API_URL}/api/usuarios/`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      nombre,
      email,
      password
    })
  });

  if (response.ok) {
    alert("✅ Alumno registrado correctamente");

    document.getElementById("nombreAlumno").value = "";
    document.getElementById("emailAlumno").value = "";
    document.getElementById("passwordAlumno").value = "";

    cargarUsuarios();

  } else {
    alert("❌ Error al registrar alumno");
  }
}