const API_URL = "http://127.0.0.1:5000";

const NUMERIC_FIELDS = ["age", "sex", "rest_bp", "chol", "fbs", "rest_ecg", "max_hr", "ex_ang", "oldpeak", "slope", "ca"];

const EXAMPLES = {
  low: {
    age: 45, sex: 0, chest_pain: "nonanginal", rest_bp: 120, chol: 210, fbs: 0,
    rest_ecg: 0, max_hr: 175, ex_ang: 0, oldpeak: 0, slope: 1, ca: 0, thal: "normal",
  },
  high: {
    age: 62, sex: 1, chest_pain: "asymptomatic", rest_bp: 145, chol: 280, fbs: 1,
    rest_ecg: 2, max_hr: 115, ex_ang: 1, oldpeak: 2.6, slope: 2, ca: 2, thal: "reversable",
  },
};

const form = document.getElementById("patient-form");
const resultBox = document.getElementById("result");
const submitButton = document.getElementById("submit-button");
const apiStatus = document.getElementById("api-status");

/** Consulta a rota /health e mostra se a API está disponível. */
async function checkApi() {
  try {
    const response = await fetch(`${API_URL}/health`);
    if (!response.ok) throw new Error(response.statusText);
    const data = await response.json();
    apiStatus.textContent = `API online · ${data.model}`;
    apiStatus.className = "status status-online";
  } catch {
    apiStatus.textContent = "API offline";
    apiStatus.className = "status status-offline";
  }
}

/** Preenche o formulário com um dos pacientes de exemplo. */
function fillExample(name) {
  Object.entries(EXAMPLES[name]).forEach(([field, value]) => {
    form.elements[field].value = value;
    form.elements[field].classList.remove("invalid");
  });
}

/** Lê o formulário, convertendo os campos numéricos. Devolve null se algum campo for inválido. */
function readPatient() {
  const patient = {};
  let valid = true;
  for (const element of form.elements) {
    if (!element.name) continue;
    const ok = element.checkValidity() && element.value !== "";
    element.classList.toggle("invalid", !ok);
    valid = valid && ok;
    patient[element.name] = NUMERIC_FIELDS.includes(element.name) ? Number(element.value) : element.value;
  }
  return valid ? patient : null;
}

/** Cria um parágrafo com texto seguro (sem interpretar HTML). */
function paragraph(className, text) {
  const element = document.createElement("p");
  element.className = className;
  element.textContent = text;
  return element;
}

function showResult({ prediction, label, probability }) {
  const percent = Math.round(probability * 100);
  resultBox.className = `result ${prediction === 1 ? "result-positive" : "result-negative"}`;
  resultBox.replaceChildren(
    paragraph("result-label", label),
    paragraph("result-probability", `Probabilidade estimada de doença: ${percent}%`),
  );
  const bar = document.createElement("div");
  bar.className = "bar";
  const fill = document.createElement("div");
  fill.className = "bar-fill";
  fill.style.width = `${percent}%`;
  bar.appendChild(fill);
  resultBox.appendChild(bar);
}

function showMessage(text, isError = false) {
  resultBox.className = `result ${isError ? "result-error" : "result-empty"}`;
  resultBox.replaceChildren(paragraph("", text));
}

/** Envia os dados para a API e mostra a predição. */
async function handleSubmit(event) {
  event.preventDefault();
  const patient = readPatient();
  if (!patient) {
    showMessage("Revise os campos destacados: há valores vazios ou fora da faixa permitida.", true);
    return;
  }

  submitButton.disabled = true;
  showMessage("Consultando o modelo…");
  try {
    const response = await fetch(`${API_URL}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(patient),
    });
    if (response.status === 422) {
      showMessage("A API recusou os dados: algum valor está fora da faixa aceita.", true);
      return;
    }
    if (!response.ok) throw new Error(response.statusText);
    showResult(await response.json());
  } catch {
    showMessage("Não foi possível conectar à API. Verifique se o back-end está rodando em " + API_URL + ".", true);
  } finally {
    submitButton.disabled = false;
  }
}

form.addEventListener("submit", handleSubmit);
form.addEventListener("reset", () => {
  form.querySelectorAll(".invalid").forEach((element) => element.classList.remove("invalid"));
  showMessage("Preencha os dados do paciente e clique em Fazer predição.");
});
document.querySelectorAll("[data-example]").forEach((button) => {
  button.addEventListener("click", () => fillExample(button.dataset.example));
});

checkApi();
