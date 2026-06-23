/**
 * Calificacion estimada al estilo ICFES (escala 0-500).
 * 0 aciertos = ~50 | 50% aciertos = ~250 | 100% aciertos = ~480
 */

const ICFES_MEAN = 250;
const ICFES_SD = 50;
const SCORE_MIN = 50;
const SCORE_MAX = 480;

function proportionToScore(correct, total) {
  if (total === 0) return null;
  if (correct === 0) return SCORE_MIN;
  if (correct === total) return SCORE_MAX;

  const p = correct / total;
  const logit = Math.log(p / (1 - p));
  const z = logit / 2.5;
  const score = ICFES_MEAN + z * ICFES_SD;
  return Math.round(Math.max(SCORE_MIN, Math.min(SCORE_MAX, score)));
}

function scoreToPercentile(score) {
  const z = (score - ICFES_MEAN) / ICFES_SD;
  const percentile = normalCDF(z) * 100;
  return Math.round(Math.max(1, Math.min(99, percentile)));
}

function normalCDF(z) {
  const t = 1 / (1 + 0.2316419 * Math.abs(z));
  const d = 0.3989423 * Math.exp((-z * z) / 2);
  const p =
    d *
    t *
    (0.3193815 +
      t * (-0.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274))));
  return z > 0 ? 1 - p : p;
}

function englishLevel(score) {
  if (score === null) return null;
  if (score < 120) {
    return {
      level: "A\u2212",
      description: "Desempe\u00f1o m\u00ednimo. Manejo b\u00e1sico de vocabulario y estructuras elementales.",
    };
  }
  if (score < 180) {
    return {
      level: "A1",
      description: "Comprensi\u00f3n de frases y expresiones cotidianas de uso frecuente.",
    };
  }
  if (score < 250) {
    return {
      level: "A2",
      description: "Comprensi\u00f3n de textos simples sobre temas familiares y cotidianos.",
    };
  }
  if (score < 350) {
    return {
      level: "B1",
      description: "Comprensi\u00f3n de textos sobre temas conocidos en contextos laborales, acad\u00e9micos o de ocio.",
    };
  }
  return {
    level: "B+",
    description: "Comprensi\u00f3n de textos complejos y argumentativos con cierta fluidez.",
  };
}

function performanceLabel(score) {
  if (score >= 350) return "Superior";
  if (score >= 300) return "Alto";
  if (score >= 250) return "Medio";
  if (score >= 200) return "Bajo";
  return "M\u00ednimo";
}

function barColor(pct) {
  if (pct >= 80) return "#1a7f4b";
  if (pct >= 60) return "#f5a623";
  if (pct >= 40) return "#e67e22";
  return "#c0392b";
}

function evaluateExam(questions, answers) {
  const byArea = {};
  const byCompetency = {};

  questions.forEach((q) => {
    if (!byArea[q.area]) {
      byArea[q.area] = { correct: 0, total: 0 };
    }
    byArea[q.area].total += 1;

    const comp = q.competency;
    if (!byCompetency[comp]) {
      byCompetency[comp] = { correct: 0, total: 0, area: q.area };
    }
    byCompetency[comp].total += 1;

    if (answers[q.id] === q.answer) {
      byArea[q.area].correct += 1;
      byCompetency[comp].correct += 1;
    }
  });

  const areaResults = {};
  const areaScores = [];

  Object.entries(byArea).forEach(([area, data]) => {
    const aciertosPct = Math.round((data.correct / data.total) * 100);
    const score = proportionToScore(data.correct, data.total);
    const percentile = score !== null ? scoreToPercentile(score) : null;
    areaResults[area] = {
      name: AREAS[area].name,
      correct: data.correct,
      total: data.total,
      aciertosPct,
      score,
      percentile,
      label: score !== null ? performanceLabel(score) : "\u2014",
    };
    if (score !== null) areaScores.push(score);
  });

  const globalScore =
    areaScores.length > 0
      ? Math.round(areaScores.reduce((a, b) => a + b, 0) / areaScores.length)
      : null;

  const globalPercentile =
    globalScore !== null ? scoreToPercentile(globalScore) : null;

  const totalCorrect = Object.values(byArea).reduce((s, a) => s + a.correct, 0);
  const globalAciertosPct = Math.round((totalCorrect / questions.length) * 100);

  const competencyResults = Object.entries(byCompetency)
    .map(([name, data]) => ({
      name,
      area: data.area,
      areaName: AREAS[data.area].name,
      correct: data.correct,
      total: data.total,
      pct: Math.round((data.correct / data.total) * 100),
    }))
    .sort((a, b) => a.area.localeCompare(b.area) || a.name.localeCompare(b.name));

  const engScore = areaResults.ingles ? areaResults.ingles.score : null;
  const engLevel = engScore !== null ? englishLevel(engScore) : null;

  const review = questions.map((q) => ({
    id: q.id,
    area: q.area,
    areaName: AREAS[q.area].name,
    stem: q.stem,
    selected: answers[q.id] || null,
    correct: q.answer,
    isCorrect: answers[q.id] === q.answer,
    unanswered: !answers[q.id],
  }));

  return {
    globalScore,
    globalPercentile,
    globalAciertosPct,
    totalCorrect,
    totalQuestions: questions.length,
    areaResults,
    competencyResults,
    engLevel,
    review,
  };
}
