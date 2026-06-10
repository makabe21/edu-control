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

  const nombre =
    document.getElementById("nombre").value;

  const descripcion =
    document.getElementById("descripcion").value;

  const cupo =
    parseInt(document.getElementById("cupo").value);

  const response = await fetch(
    `${API_URL}/api/cursos/`,
    {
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
    }
  );

  if (response.ok) {

    alert("✅ Curso creado correctamente");

    document.getElementById("nombre").value = "";
    document.getElementById("descripcion").value = "";
    document.getElementById("cupo").value = "";

    listarCursos();

  } else {

    const error = await response.text();

    console.log(error);

    alert("❌ Error al crear curso");
  }
}

async function listarCursos() {

  const response =
    await fetch(`${API_URL}/api/cursos/`);

  const cursos =
    await response.json();

  const lista =
    document.getElementById("listaCursos");

  const totalCursos =
    document.getElementById("totalCursos");

  if (!lista) return;

  lista.innerHTML = "";

  if (totalCursos) {
    totalCursos.innerText = cursos.length;
  }

  cursos.forEach(curso => {

    const item =
      document.createElement("li");

    item.className = "curso-item";

    item.innerHTML = `
      <div>
        <strong>${curso.nombre}</strong>

        <p>
          ${curso.descripcion}
        </p>

        <small>
          ID Curso: ${curso.id}
        </small>
      </div>

      <div class="curso-meta">
        <span>
          Cupo: ${curso.cupo}
        </span>

        <em>
          Disponible
        </em>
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

  const response = await fetch(
    `${API_URL}/graphql/`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        query
      })
    }
  );

  const data =
    await response.json();

  const lista =
    document.getElementById("listaGraphQL");

  if (!lista) return;

  lista.innerHTML = "";

  data.data.cursos.forEach(curso => {

    const item =
      document.createElement("li");

    item.className = "curso-item";

    item.innerHTML = `
      <div>
        <strong>${curso.nombre}</strong>

        <p>
          ${curso.descripcion}
        </p>
      </div>

      <div class="curso-meta">
        <em>
          GraphQL
        </em>
      </div>
    `;

    lista.appendChild(item);
  });
}