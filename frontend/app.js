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
    body: JSON.stringify({
      email,
      password
    })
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
    alert("Curso creado correctamente");
    listarCursos();
  } else {
    alert("Error al crear curso");
  }
}

async function listarCursos() {
  const response = await fetch(`${API_URL}/api/cursos/`);
  const cursos = await response.json();

  const lista = document.getElementById("listaCursos");

  if (!lista) return;

  lista.innerHTML = "";

  cursos.forEach(curso => {
    const item = document.createElement("li");
    item.innerText =
      `${curso.id} - ${curso.nombre}: ${curso.descripcion} | Cupo: ${curso.cupo}`;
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
    body: JSON.stringify({
      query
    })
  });

  const data = await response.json();

  const lista = document.getElementById("listaGraphQL");

  if (!lista) return;

  lista.innerHTML = "";

  data.data.cursos.forEach(curso => {
    const item = document.createElement("li");
    item.innerText =
      `${curso.id} - ${curso.nombre}: ${curso.descripcion}`;
    lista.appendChild(item);
  });
}