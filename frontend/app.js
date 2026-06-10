const API_URL = "";

let token = "";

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
    token = data.access_token;

    document.getElementById("loginMsg").innerText =
      "✅ Login correcto";

    console.log("TOKEN JWT:", token);

  } else {
    document.getElementById("loginMsg").innerText =
      "❌ Credenciales inválidas";
  }
}

async function crearCurso() {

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

    alert("Curso creado correctamente");

    listarCursos();

  } else {

    alert("Error al crear curso");
  }
}

async function listarCursos() {

  const response = await fetch(
    `${API_URL}/api/cursos/`
  );

  const cursos = await response.json();

  const lista =
    document.getElementById("listaCursos");

  lista.innerHTML = "";

  cursos.forEach(curso => {

    const item =
      document.createElement("li");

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

  const data = await response.json();

  const lista =
    document.getElementById("listaGraphQL");

  lista.innerHTML = "";

  data.data.cursos.forEach(curso => {

    const item =
      document.createElement("li");

    item.innerText =
      `${curso.id} - ${curso.nombre}: ${curso.descripcion}`;

    lista.appendChild(item);
  });
}