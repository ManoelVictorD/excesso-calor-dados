"use strict";
if (window.top !== window.self) { window.top.location = window.self.location; }

const NIVEL = { sem_alerta: 0, moderado: 0.5, severo: 1, extremo: 2 };
const ALERTA = { sem_alerta: 0, amarelo: 0.5, laranja: 1, vermelho: 2 };

function indice(m, pesoIdosos, referencia) {
  const fracIdosos = m.idosos_60_mais / m.populacao;
  const fracCriancas = m.criancas_0_4 / m.populacao;
  const escalaPop = Math.log1p(m.populacao) / Math.log1p(referencia);
  const bruto =
    40 * (NIVEL[m.nivel_calor] / 2) +
    20 * (ALERTA[m.alerta] / 2) +
    pesoIdosos * Math.min(fracIdosos / 0.35, 1) +
    10 * Math.min(fracCriancas / 0.12, 1) +
    10 * escalaPop;
  return Math.round((100 * bruto) / (80 + pesoIdosos) * 100) / 100;
}

function faixa(valor) {
  if (valor >= 75) return "critica";
  if (valor >= 55) return "alta";
  if (valor >= 35) return "moderada";
  return "baixa";
}

function iniciar() {
  const dados = window.DADOS_CALOR;
  const estado = document.getElementById("estado");
  if (!dados || !Array.isArray(dados.ranking_demo)) {
    estado.className = "erro";
    estado.removeAttribute("aria-busy");
    estado.textContent = "Erro: os dados da demonstração não carregaram. Recarregue a página para tentar de novo.";
    return;
  }
  const ranking = dados.ranking_demo;
  const referencia = Math.max(...ranking.map((m) => m.populacao));
  const selUf = document.getElementById("filtro-uf");
  [...new Set(ranking.map((m) => m.uf))].sort().forEach((uf) => {
    const opcao = document.createElement("option");
    opcao.value = uf;
    opcao.textContent = uf;
    selUf.appendChild(opcao);
  });
  const selNivel = document.getElementById("filtro-nivel");
  const busca = document.getElementById("busca");
  const peso = document.getElementById("peso-idosos");
  const pesoSaida = document.getElementById("peso-saida");
  const corpo = document.getElementById("corpo-tabela");
  const vazio = document.getElementById("vazio");
  const detalhe = document.getElementById("detalhe");
  const mercurio = document.getElementById("mercurio");

  function renderizar() {
    pesoSaida.textContent = peso.value;
    const termo = busca.value.trim().toLowerCase();
    const linhas = ranking
      .map((m) => ({ ...m, indice: indice(m, Number(peso.value), referencia) }))
      .filter((m) => !selUf.value || m.uf === selUf.value)
      .filter((m) => !selNivel.value || m.nivel_calor === selNivel.value)
      .filter((m) => !termo || (m.codigo + " " + m.municipio).toLowerCase().includes(termo))
      .sort((a, b) => b.indice - a.indice)
      .slice(0, 20);
    corpo.textContent = "";
    linhas.forEach((m, i) => {
      const tr = document.createElement("tr");
      tr.tabIndex = 0;
      const celulas = [
        String(i + 1), m.municipio, m.uf, m.nivel_calor, m.alerta,
        m.indice.toFixed(2), faixa(m.indice),
        m.pessoas_vulneraveis.toLocaleString("pt-BR"),
      ];
      celulas.forEach((texto, coluna) => {
        const td = document.createElement("td");
        td.textContent = texto;
        if (coluna === 5) {
          const barra = document.createElement("span");
          barra.className = "barra";
          barra.style.width = m.indice + "%";
          td.appendChild(barra);
        }
        tr.appendChild(td);
      });
      const abrir = () => {
        detalhe.hidden = false;
        detalhe.textContent =
          m.municipio + " (" + m.uf + "): população " +
          m.populacao.toLocaleString("pt-BR") + ", idosos de 60 anos ou mais " +
          m.idosos_60_mais.toLocaleString("pt-BR") + ", crianças de 0 a 4 anos " +
          m.criancas_0_4.toLocaleString("pt-BR") + ", umidade mínima demonstrativa " +
          m.umidade_minima_pct + "%. Origem: demonstração sintética rotulada.";
      };
      tr.addEventListener("click", abrir);
      tr.addEventListener("keydown", (evento) => {
        if (evento.key === "Enter" || evento.key === " ") { evento.preventDefault(); abrir(); }
      });
      corpo.appendChild(tr);
    });
    vazio.hidden = linhas.length > 0;
    estado.textContent = linhas.length
      ? "Mostrando " + linhas.length + " municípios da demonstração, do mais exposto ao menos."
      : "Nenhum resultado para esse filtro.";
    if (mercurio && linhas.length) mercurio.style.height = linhas[0].indice + "%";
  }

  [selUf, selNivel, busca, peso].forEach((el) =>
    el.addEventListener("input", renderizar));
  estado.className = "";
  estado.removeAttribute("aria-busy");
  renderizar();
}

document.addEventListener("DOMContentLoaded", iniciar);
