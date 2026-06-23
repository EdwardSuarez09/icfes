# -*- coding: utf-8 -*-
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "index.html")

HTML = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Simulacro Saber 11\u00b0 \u2014 ICFES</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Source+Serif+4:opsz,wght@8..60,400;8..60,600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css">
</head>
<body>
  <div id="app">
    <section id="screen-home" class="screen active">
      <header class="hero">
        <div class="hero-badge">Simulacro acad\u00e9mico</div>
        <h1>Examen Saber 11.\u00b0</h1>
        <p class="hero-sub">Practica con preguntas oficiales del ICFES y recibe una evaluaci\u00f3n estimada con la metodolog\u00eda de calificaci\u00f3n por competencias.</p>
      </header>

      <div class="info-grid">
        <article class="info-card">
          <h3>5 pruebas</h3>
          <p>Lectura Cr\u00edtica, Matem\u00e1ticas, Sociales y Ciudadanas, Ciencias Naturales e Ingl\u00e9s.</p>
        </article>
        <article class="info-card">
          <h3>Selecci\u00f3n m\u00faltiple</h3>
          <p>Una sola respuesta correcta por pregunta, como en el examen real.</p>
        </article>
        <article class="info-card">
          <h3>Calificaci\u00f3n ICFES</h3>
          <p>Puntaje estimado 0\u2013500, percentil y desempe\u00f1o por competencia (modelo TRI simplificado).</p>
        </article>
      </div>

      <form id="start-form" class="start-form">
        <label for="student-name">Tu nombre (opcional)</label>
        <input type="text" id="student-name" placeholder="Estudiante Saber 11\u00b0" maxlength="60">

        <label for="exam-mode">Modo de simulacro</label>
        <select id="exam-mode">
          <option value="completo">Simulacro completo (todas las \u00e1reas)</option>
          <option value="sesion1">Sesi\u00f3n I \u2014 Matem\u00e1ticas, Sociales, Ciencias, Lectura</option>
          <option value="sesion2">Sesi\u00f3n II \u2014 Matem\u00e1ticas, Sociales, Ciencias, Ingl\u00e9s</option>
          <option value="lectura">Solo Lectura Cr\u00edtica</option>
          <option value="matematicas">Solo Matem\u00e1ticas</option>
          <option value="sociales">Solo Sociales y Ciudadanas</option>
          <option value="ciencias">Solo Ciencias Naturales</option>
          <option value="ingles">Solo Ingl\u00e9s</option>
        </select>

        <button type="submit" class="btn btn-primary btn-lg">Iniciar simulacro</button>
      </form>

      <footer class="disclaimer">
        <p>Material basado en cuadernillos oficiales del ICFES (uso acad\u00e9mico). La calificaci\u00f3n es una <strong>estimaci\u00f3n</strong>; el ICFES utiliza Teor\u00eda de Respuesta al \u00cdtem (TRI) con par\u00e1metros calibrados que no est\u00e1n disponibles p\u00fablicamente.</p>
      </footer>
    </section>

    <section id="screen-exam" class="screen">
      <header class="exam-header">
        <div class="exam-brand">
          <span class="exam-logo">ICFES</span>
          <span class="exam-title">Saber 11.\u00b0 \u2014 Simulacro</span>
        </div>
        <div class="exam-meta">
          <span id="exam-area-label" class="area-badge"></span>
          <span id="exam-progress" class="progress-label"></span>
          <span id="exam-timer" class="timer">00:00:00</span>
        </div>
      </header>

      <div class="exam-layout">
        <aside class="question-nav">
          <h4>Preguntas</h4>
          <div id="question-dots" class="question-dots"></div>
          <div class="nav-actions">
            <button type="button" id="btn-finish" class="btn btn-danger btn-sm">Finalizar y calificar</button>
          </div>
        </aside>

        <main class="question-panel">
          <div id="question-context" class="question-context hidden"></div>
          <div class="question-number" id="question-number"></div>
          <div class="question-stem" id="question-stem"></div>
          <div id="question-options" class="question-options"></div>

          <div class="question-actions">
            <button type="button" id="btn-prev" class="btn btn-secondary">\u2190 Anterior</button>
            <button type="button" id="btn-next" class="btn btn-primary">Siguiente \u2192</button>
          </div>
        </main>
      </div>
    </section>

    <section id="screen-results" class="screen">
      <header class="results-header">
        <h2>Resultados del simulacro</h2>
        <p id="results-student"></p>
        <p id="results-meta" class="results-meta"></p>
      </header>

      <div class="global-score-card">
        <div class="score-circle">
          <span id="global-score" class="score-value">\u2014</span>
          <span class="score-label">Puntaje global estimado</span>
        </div>
        <div class="score-details">
          <div class="detail-item">
            <span class="detail-label">Percentil estimado</span>
            <span id="global-percentile" class="detail-value">\u2014</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Respuestas correctas</span>
            <span id="global-correct" class="detail-value">\u2014</span>
          </div>
          <div class="detail-item">
            <span class="detail-label">Tiempo empleado</span>
            <span id="global-time" class="detail-value">\u2014</span>
          </div>
        </div>
      </div>

      <h3 class="section-title">Puntaje por prueba (escala 0\u2013500)</h3>
      <div id="area-scores" class="area-scores"></div>

      <h3 class="section-title">Desempe\u00f1o por competencia</h3>
      <div id="competency-scores" class="competency-scores"></div>

      <div id="english-level" class="english-level hidden">
        <h3>Nivel de Ingl\u00e9s (MCER)</h3>
        <p id="english-level-text"></p>
      </div>

      <div class="results-interpretation">
        <h3>\u00bfC\u00f3mo interpretar estos resultados?</h3>
        <ul>
          <li><strong>% de aciertos:</strong> Porcentaje de preguntas que respondiste bien en cada \u00e1rea o competencia.</li>
          <li><strong>Escala 0\u2013500:</strong> Estimaci\u00f3n al estilo ICFES. 0 correctas \u2248 50 pts, 50% aciertos \u2248 250 pts, todas correctas \u2248 480 pts.</li>
          <li><strong>Percentil:</strong> Porcentaje de evaluados que obtendr\u00edan un puntaje igual o inferior al tuyo.</li>
          <li><strong>Competencias:</strong> Cada \u00e1rea eval\u00faa competencias distintas; aqu\u00ed ves cu\u00e1ntas acertaste por cada una.</li>
          <li><strong>Ingl\u00e9s:</strong> Niveles A\u2212, A1, A2, B1 y B+ seg\u00fan el Marco Com\u00fan Europeo de Referencia.</li>
        </ul>
      </div>

      <div id="review-section" class="review-section">
        <h3>Revisi\u00f3n de respuestas</h3>
        <div id="review-list"></div>
      </div>

      <div class="results-actions">
        <button type="button" id="btn-restart" class="btn btn-primary">Nuevo simulacro</button>
        <button type="button" id="btn-print" class="btn btn-secondary">Imprimir resultados</button>
      </div>
    </section>
  </div>

  <script src="js/questions.js"></script>
  <script src="js/scoring.js"></script>
  <script src="js/app.js"></script>
</body>
</html>
"""

open(OUT, "w", encoding="utf-8", newline="\n").write(HTML)
open(OUT, "rb").read().decode("utf-8")
print("index.html regenerado OK")
