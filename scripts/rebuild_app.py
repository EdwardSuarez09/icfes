# -*- coding: utf-8 -*-
"""Regenera app.js con UTF-8 correcto y resultados mejorados."""
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "js", "app.js")

APP = r'''(function () {
  "use strict";

  let state = {
    questions: [],
    answers: {},
    currentIndex: 0,
    studentName: "",
    mode: "completo",
    startTime: null,
    timerInterval: null,
    elapsedSeconds: 0,
  };

  const $ = (sel) => document.querySelector(sel);
  const EM = "\u2014";
  const MID = "\u00b7";
  const ARR = "\u2192";
  const ARR_L = "\u2190";

  const screens = {
    home: $("#screen-home"),
    exam: $("#screen-exam"),
    results: $("#screen-results"),
  };

  function showScreen(name) {
    Object.values(screens).forEach((s) => s.classList.remove("active"));
    screens[name].classList.add("active");
    window.scrollTo(0, 0);
  }

  function formatTime(seconds) {
    const h = Math.floor(seconds / 3600);
    const m = Math.floor((seconds % 3600) / 60);
    const s = seconds % 60;
    return [h, m, s].map((n) => String(n).padStart(2, "0")).join(":");
  }

  function startTimer() {
    state.startTime = Date.now();
    state.elapsedSeconds = 0;
    clearInterval(state.timerInterval);
    state.timerInterval = setInterval(() => {
      state.elapsedSeconds = Math.floor((Date.now() - state.startTime) / 1000);
      $("#exam-timer").textContent = formatTime(state.elapsedSeconds);
    }, 1000);
  }

  function stopTimer() {
    clearInterval(state.timerInterval);
  }

  function renderQuestionNav() {
    const container = $("#question-dots");
    container.innerHTML = "";
    state.questions.forEach((q, i) => {
      const btn = document.createElement("button");
      btn.type = "button";
      btn.className = "dot";
      btn.textContent = i + 1;
      btn.title = AREAS[q.area].name;
      if (state.answers[q.id]) btn.classList.add("answered");
      if (i === state.currentIndex) btn.classList.add("current");
      btn.addEventListener("click", () => {
        state.currentIndex = i;
        renderQuestion();
      });
      container.appendChild(btn);
    });
  }

  function renderQuestion() {
    const q = state.questions[state.currentIndex];
    if (!q) return;

    $("#exam-area-label").textContent = AREAS[q.area].name;
    $("#exam-progress").textContent = `Pregunta ${state.currentIndex + 1} de ${state.questions.length}`;

    const ctx = $("#question-context");
    if (q.context && !q.context.includes("Consulta el")) {
      ctx.textContent = q.context;
      ctx.classList.remove("hidden");
    } else {
      ctx.classList.add("hidden");
    }

    $("#question-number").textContent = `Pregunta ${state.currentIndex + 1} ${EM} ${AREAS[q.area].name}`;
    $("#question-stem").textContent = q.stem;

    const optsContainer = $("#question-options");
    optsContainer.innerHTML = "";

    ["A", "B", "C", "D"].forEach((letter) => {
      const div = document.createElement("div");
      div.className = "option";
      if (state.answers[q.id] === letter) div.classList.add("selected");
      div.innerHTML = `<span class="option-bubble">${letter}</span><span class="option-text">${q.options[letter]}</span>`;
      div.addEventListener("click", () => {
        state.answers[q.id] = letter;
        renderQuestion();
        renderQuestionNav();
      });
      optsContainer.appendChild(div);
    });

    $("#btn-prev").disabled = state.currentIndex === 0;
    $("#btn-next").textContent =
      state.currentIndex === state.questions.length - 1 ? `Finalizar ${ARR}` : `Siguiente ${ARR}`;
    renderQuestionNav();
  }

  function startExam(mode, name) {
    state.mode = mode;
    state.studentName = name || "Estudiante";
    state.questions = getQuestionsForMode(mode);
    state.answers = {};
    state.currentIndex = 0;
    if (state.questions.length === 0) {
      alert("No hay preguntas disponibles para este modo.");
      return;
    }
    showScreen("exam");
    startTimer();
    renderQuestion();
  }

  function finishExam() {
    const unanswered = state.questions.filter((q) => !state.answers[q.id]).length;
    if (unanswered > 0) {
      const ok = confirm(
        `Tienes ${unanswered} pregunta(s) sin responder. \u00bfDeseas finalizar y calificar de todos modos?`
      );
      if (!ok) return;
    }
    stopTimer();
    showResults();
  }

  function showResults() {
    const results = evaluateExam(state.questions, state.answers);
    showScreen("results");

    $("#results-student").textContent = state.studentName;
    $("#results-meta").textContent =
      `Modo: ${modeLabel(state.mode)} ${MID} ${results.totalCorrect}/${results.totalQuestions} aciertos (${results.globalAciertosPct}%) ${MID} ${new Date().toLocaleDateString("es-CO", { dateStyle: "long" })}`;

    $("#global-score").textContent = results.globalScore ?? EM;
    $("#global-percentile").textContent =
      results.globalPercentile !== null ? `Percentil ${results.globalPercentile}` : EM;
    $("#global-correct").textContent = `${results.totalCorrect} / ${results.totalQuestions} (${results.globalAciertosPct}%)`;
    $("#global-time").textContent = formatTime(state.elapsedSeconds);

    const areaContainer = $("#area-scores");
    areaContainer.innerHTML = "";

    Object.entries(results.areaResults).forEach(([area, data]) => {
      const card = document.createElement("div");
      card.className = "area-card";
      card.style.borderTopColor = AREAS[area].color;
      const barPct = Math.round(((data.score ?? 0) / 500) * 100);
      card.innerHTML = `
        <h4>${data.name}</h4>
        <div class="area-score">${data.score ?? EM}</div>
        <div class="area-meta">${data.correct}/${data.total} correctas (${data.aciertosPct}%) ${MID} ${data.label} ${MID} Percentil ${data.percentile ?? EM}</div>
        <div class="area-bar" title="Puntaje ${data.score}/500 (${barPct}% de la escala)"><div class="area-bar-fill" style="width:0%"></div></div>
      `;
      areaContainer.appendChild(card);
      requestAnimationFrame(() => {
        card.querySelector(".area-bar-fill").style.width = `${barPct}%`;
      });
    });

    const compContainer = $("#competency-scores");
    compContainer.innerHTML = "";

    results.competencyResults.forEach((c) => {
      const row = document.createElement("div");
      row.className = "competency-row";
      row.innerHTML = `
        <span class="competency-name"><strong>${c.areaName}</strong> ${EM} ${c.name}</span>
        <span class="competency-pct">${c.correct}/${c.total} (${c.pct}%)</span>
        <div class="competency-bar-wrap">
          <div class="competency-bar" style="width:0%; background:${barColor(c.pct)}"></div>
        </div>
      `;
      compContainer.appendChild(row);
      requestAnimationFrame(() => {
        row.querySelector(".competency-bar").style.width = `${c.pct}%`;
      });
    });

    const engSection = $("#english-level");
    if (results.engLevel) {
      engSection.classList.remove("hidden");
      $("#english-level-text").innerHTML =
        `<strong>Nivel ${results.engLevel.level}</strong> ${EM} ${results.engLevel.description}`;
    } else {
      engSection.classList.add("hidden");
    }

    const reviewList = $("#review-list");
    reviewList.innerHTML = "";

    results.review.forEach((r, i) => {
      const item = document.createElement("div");
      item.className = "review-item";
      if (r.unanswered) item.classList.add("unanswered");
      else if (r.isCorrect) item.classList.add("correct");
      else item.classList.add("incorrect");

      const statusClass = r.unanswered ? "skip" : r.isCorrect ? "ok" : "fail";
      const statusText = r.unanswered
        ? "Sin responder"
        : r.isCorrect
          ? "\u2713 Correcta"
          : "\u2717 Incorrecta";

      item.innerHTML = `
        <div class="review-header">
          <span>${i + 1}. ${r.areaName}</span>
          <span class="review-status ${statusClass}">${statusText}</span>
        </div>
        <div class="review-stem">${truncate(r.stem, 180)}</div>
        <div class="review-answer">
          Tu respuesta: <strong>${r.selected ?? EM}</strong> ${MID} Correcta: <strong>${r.correct}</strong>
        </div>
      `;
      reviewList.appendChild(item);
    });
  }

  function truncate(str, len) {
    const clean = str.replace(/\n/g, " ");
    return clean.length > len ? clean.slice(0, len) + "\u2026" : clean;
  }

  function modeLabel(mode) {
    const labels = {
      completo: "Simulacro completo",
      sesion1: "Sesi\u00f3n I",
      sesion2: "Sesi\u00f3n II",
      lectura: "Lectura Cr\u00edtica",
      matematicas: "Matem\u00e1ticas",
      sociales: "Sociales y Ciudadanas",
      ciencias: "Ciencias Naturales",
      ingles: "Ingl\u00e9s",
    };
    return labels[mode] || mode;
  }

  $("#start-form").addEventListener("submit", (e) => {
    e.preventDefault();
    startExam($("#exam-mode").value, $("#student-name").value.trim());
  });

  $("#btn-prev").addEventListener("click", () => {
    if (state.currentIndex > 0) {
      state.currentIndex--;
      renderQuestion();
    }
  });

  $("#btn-next").addEventListener("click", () => {
    if (state.currentIndex < state.questions.length - 1) {
      state.currentIndex++;
      renderQuestion();
    } else {
      finishExam();
    }
  });

  $("#btn-finish").addEventListener("click", finishExam);
  $("#btn-restart").addEventListener("click", () => showScreen("home"));
  $("#btn-print").addEventListener("click", () => window.print());
})();
'''

open(OUT, "w", encoding="utf-8", newline="\n").write(APP)
print("app.js regenerado")
