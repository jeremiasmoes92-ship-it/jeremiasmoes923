<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta
    name="description"
    content="Infografía con ejercicios de programación: triángulo de Pascal, ley de Ohm y conversión de temperatura."
  >
  <title>Ejercicios de programación</title>

  <style>
    :root {
      color-scheme: dark;
      --fondo: #10131d;
      --superficie: #191e2b;
      --panel: #f0f5ff;
      --amarillo: #ffd84d;
      --amarillo-claro: #fff0ae;
      --texto: #172033;
      --texto-secundario: #aab4c8;
      --borde: rgba(255, 255, 255, 0.1);
      --sombra: 0 18px 45px rgba(0, 0, 0, 0.22);
    }

    * {
      box-sizing: border-box;
    }

    body {
      min-width: 320px;
      min-height: 100vh;
      margin: 0;
      padding: 48px 24px 64px;
      background:
        radial-gradient(ellipse at 50% 0%, rgba(86, 101, 160, 0.18), transparent 48%),
        var(--fondo);
      color: #fff;
      font-family: Arial, Helvetica, sans-serif;
    }

    .contenedor {
      width: min(1320px, 100%);
      margin: 0 auto;
    }

    .encabezado {
      margin-bottom: 38px;
      text-align: center;
    }

    .etiqueta {
      display: inline-block;
      margin-bottom: 14px;
      padding: 8px 13px;
      border: 1px solid var(--borde);
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.06);
      color: var(--amarillo);
      font-size: 0.8rem;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
    }

    h1 {
      margin: 0;
      font-size: clamp(2rem, 5vw, 3.6rem);
      letter-spacing: -0.045em;
    }

    .introduccion {
      max-width: 620px;
      margin: 14px auto 0;
      color: var(--texto-secundario);
      font-size: 1.05rem;
      line-height: 1.7;
    }

    .rejilla {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 22px;
      align-items: stretch;
    }

    .tarjeta {
      overflow: hidden;
      border: 1px solid var(--borde);
      border-radius: 22px;
      background: var(--superficie);
      box-shadow: var(--sombra);
    }

    .tarjeta-encabezado {
      min-height: 96px;
      display: flex;
      align-items: center;
      gap: 14px;
      padding: 20px 24px;
      background: var(--amarillo);
      color: var(--texto);
    }

    .icono {
      width: 46px;
      height: 46px;
      flex: 0 0 46px;
      display: grid;
      place-items: center;
      border-radius: 14px;
      background: rgba(23, 32, 51, 0.1);
      font-size: 1.4rem;
      font-weight: 800;
    }

    .tarjeta-encabezado h2 {
      margin: 0;
      font-size: clamp(1.15rem, 2vw, 1.55rem);
      letter-spacing: -0.03em;
    }

    .tarjeta-cuerpo {
      padding: 24px;
      color: var(--texto);
      background: var(--panel);
    }

    .descripcion {
      min-height: 48px;
      margin: 0 0 20px;
      color: #4a5870;
      line-height: 1.55;
    }

    .seccion-titulo {
      margin: 22px 0 12px;
      font-size: 1.05rem;
      font-weight: 800;
    }

    /* Triángulo de Pascal */
    .triangulo-pascal {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 7px;
      min-height: 206px;
      padding: 12px 0 18px;
    }

    .fila-pascal {
      display: flex;
      justify-content: center;
      gap: clamp(10px, 2vw, 22px);
    }

    .numero-pascal {
      min-width: 26px;
      color: #263650;
      font-size: 1.08rem;
      font-weight: 800;
      text-align: center;
    }

    .puntos {
      color: #69758a;
      font-size: 1.25rem;
      font-weight: 700;
      letter-spacing: 0.2em;
    }

    .formula {
      padding: 16px;
      border: 1px solid #e8c853;
      border-radius: 14px;
      background: var(--amarillo-claro);
      text-align: center;
    }

    .formula-etiqueta {
      display: block;
      margin-bottom: 10px;
      color: #65541d;
      font-size: 0.82rem;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-align: left;
      text-transform: uppercase;
    }

    .fraccion {
      display: inline-flex;
      flex-direction: column;
      align-items: center;
      color: #202b3e;
      font-family: Georgia, "Times New Roman", serif;
      font-size: 1.28rem;
      font-weight: 700;
    }

    .fraccion .numerador {
      padding: 0 12px 5px;
      border-bottom: 2px solid currentColor;
    }

    .fraccion .denominador {
      padding-top: 5px;
      font-size: 1rem;
    }

    /* Triángulo de la ley de Ohm */
    .ohm-figura {
      display: block;
      width: min(100%, 290px);
      height: auto;
      margin: 0 auto 18px;
    }

    .formulas-ohm {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 8px;
    }

    .formula-ohm {
      padding: 12px 6px;
      border: 1px solid #e8c853;
      border-radius: 12px;
      background: var(--amarillo-claro);
      color: #202b3e;
      font-size: clamp(0.82rem, 1.4vw, 1rem);
      font-weight: 800;
      text-align: center;
      white-space: nowrap;
    }

    /* Conversión de temperatura */
    .lista-temperaturas {
      display: grid;
      gap: 12px;
    }

    .formula-temperatura {
      padding: 18px 12px;
      border: 1px solid #e8c853;
      border-radius: 14px;
      background: var(--amarillo-claro);
      color: #202b3e;
      font-size: clamp(0.95rem, 1.6vw, 1.12rem);
      font-weight: 800;
      text-align: center;
    }

    .pasos {
      display: grid;
      gap: 11px;
      margin: 0;
      padding: 0;
      list-style: none;
      counter-reset: paso;
    }

    .pasos li {
      display: grid;
      grid-template-columns: 28px 1fr;
      gap: 10px;
      align-items: start;
      color: #33425a;
      line-height: 1.5;
      counter-increment: paso;
    }

    .pasos li::before {
      content: counter(paso);
      width: 26px;
      height: 26px;
      display: grid;
      place-items: center;
      border-radius: 50%;
      background: #202b3e;
      color: #fff;
      font-size: 0.8rem;
      font-weight: 800;
    }

    .pie {
      margin-top: 28px;
      color: var(--texto-secundario);
      font-size: 0.9rem;
      text-align: center;
    }

    @media (max-width: 980px) {
      .rejilla {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }

      .tarjeta:last-child {
        grid-column: 1 / -1;
      }

      .tarjeta:last-child .lista-temperaturas {
        grid-template-columns: repeat(3, minmax(0, 1fr));
      }
    }

    @media (max-width: 640px) {
      body {
        padding: 32px 16px 40px;
      }

      .encabezado {
        margin-bottom: 26px;
      }

      .rejilla {
        grid-template-columns: 1fr;
        gap: 16px;
      }

      .tarjeta:last-child {
        grid-column: auto;
      }

      .tarjeta:last-child .lista-temperaturas {
        grid-template-columns: 1fr;
      }

      .tarjeta-encabezado {
        min-height: 82px;
        padding: 16px 20px;
      }

      .tarjeta-cuerpo {
        padding: 20px;
      }

      .descripcion {
        min-height: auto;
      }
    }
  </style>
</head>

<body>
  <main class="contenedor">
    <header class="encabezado">
      <span class="etiqueta">Guía visual de conceptos</span>
      <h1>Ejercicios de programación</h1>
      <p class="introduccion">
        Tres conceptos matemáticos y científicos explicados con sus fórmulas
        y procedimientos.
      </p>
    </header>

    <section class="rejilla" aria-label="Ejercicios de programación">
      <article class="tarjeta">
        <header class="tarjeta-encabezado">
          <span class="icono" aria-hidden="true">△</span>
          <h2>Triángulo de Pascal</h2>
        </header>

        <div class="tarjeta-cuerpo">
          <p class="descripcion">
            Sirve para obtener los coeficientes binomiales.
          </p>

          <div class="triangulo-pascal" aria-label="Primeras filas del triángulo de Pascal">
            <div class="fila-pascal"><span class="numero-pascal">1</span></div>
            <div class="fila-pascal">
              <span class="numero-pascal">1</span><span class="numero-pascal">1</span>
            </div>
            <div class="fila-pascal">
              <span class="numero-pascal">1</span><span class="numero-pascal">2</span><span class="numero-pascal">1</span>
            </div>
            <div class="fila-pascal">
              <span class="numero-pascal">1</span><span class="numero-pascal">3</span><span class="numero-pascal">3</span><span class="numero-pascal">1</span>
            </div>
            <div class="fila-pascal">
              <span class="numero-pascal">1</span><span class="numero-pascal">4</span><span class="numero-pascal">6</span><span class="numero-pascal">4</span><span class="numero-pascal">1</span>
            </div>
            <div class="fila-pascal">
              <span class="numero-pascal">1</span><span class="numero-pascal">5</span><span class="numero-pascal">10</span><span class="numero-pascal">10</span><span class="numero-pascal">5</span><span class="numero-pascal">1</span>
            </div>
            <span class="puntos" aria-hidden="true">···</span>
          </div>

          <div class="formula">
            <span class="formula-etiqueta">Fórmula</span>
            <span class="fraccion" aria-label="n factorial dividido entre k factorial por n menos k factorial">
              <span class="numerador">n!</span>
              <span class="denominador">k!(n − k)!</span>
            </span>
          </div>

          <h3 class="seccion-titulo">Procedimiento</h3>
          <ol class="pasos">
            <li>Identifica <strong>n</strong> y <strong>k</strong>.</li>
            <li>Aplica la fórmula.</li>
            <li>Calcula el resultado.</li>
          </ol>
        </div>
      </article>

      <article class="tarjeta">
        <header class="tarjeta-encabezado">
          <span class="icono" aria-hidden="true">ϟ</span>
          <h2>Ley de Ohm</h2>
        </header>

        <div class="tarjeta-cuerpo">
          <p class="descripcion">
            Relaciona el voltaje, la corriente y la resistencia de un circuito.
          </p>

          <svg
            class="ohm-figura"
            viewBox="0 0 300 250"
            role="img"
            aria-labelledby="titulo-ohm descripcion-ohm"
          >
            <title id="titulo-ohm">Triángulo de la ley de Ohm</title>
            <desc id="descripcion-ohm">V ocupa la parte superior; I y R, la parte inferior.</desc>
            <path d="M150 14 L285 224 H15 Z" fill="#ffdf69" stroke="#202b3e" stroke-width="5" stroke-linejoin="round"/>
            <path d="M73 135 H227 M150 135 V224" fill="none" stroke="#202b3e" stroke-width="5"/>
            <text x="150" y="106" text-anchor="middle" fill="#202b3e" font-size="54" font-weight="700" font-family="Arial, sans-serif">V</text>
            <text x="105" y="195" text-anchor="middle" fill="#202b3e" font-size="48" font-weight="700" font-family="Arial, sans-serif">I</text>
            <text x="195" y="195" text-anchor="middle" fill="#202b3e" font-size="48" font-weight="700" font-family="Arial, sans-serif">R</text>
          </svg>

          <div class="formula">
            <span class="formula-etiqueta">Fórmulas</span>
            <div class="formulas-ohm">
              <span class="formula-ohm">V = I · R</span>
              <span class="formula-ohm">I = V / R</span>
              <span class="formula-ohm">R = V / I</span>
            </div>
          </div>

          <h3 class="seccion-titulo">Procedimiento</h3>
          <ol class="pasos">
            <li>Usa la fórmula según lo que busques.</li>
            <li>Sustituye los valores.</li>
            <li>Realiza el cálculo.</li>
          </ol>
        </div>
      </article>

      <article class="tarjeta">
        <header class="tarjeta-encabezado">
          <span class="icono" aria-hidden="true">°</span>
          <h2>Temperatura</h2>
        </header>

        <div class="tarjeta-cuerpo">
          <p class="descripcion">
            Convierte valores entre grados Celsius, Fahrenheit y Kelvin.
          </p>

          <div class="lista-temperaturas">
            <div class="formula-temperatura">°F = (°C × 9/5) + 32</div>
            <div class="formula-temperatura">°C = (°F − 32) × 5/9</div>
            <div class="formula-temperatura">K = °C + 273.15</div>
          </div>

          <h3 class="seccion-titulo">Procedimiento</h3>
          <ol class="pasos">
            <li>Usa la fórmula correcta según la conversión.</li>
            <li>Sustituye el valor.</li>
            <li>Calcula el resultado.</li>
          </ol>
        </div>
      </article>
    </section>

    <footer class="pie">
      Infografía educativa · Ejercicios de programación
    </footer>
  </main>
</body>
</html>
