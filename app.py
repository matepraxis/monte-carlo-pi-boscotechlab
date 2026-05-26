import streamlit as st
import streamlit.components.v1 as components


# ============================================================
# CONFIGURACIÓN GENERAL
# ============================================================

st.set_page_config(
    page_title="Monte Carlo Lab | Aproximando π",
    page_icon="π",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ============================================================
# CONFIGURACIÓN VISUAL DE STREAMLIT
# ============================================================

st.markdown(
    """
    <style>
    .block-container {
        max-width: 100vw !important;
        padding-top: 0.25rem !important;
        padding-left: 0.35rem !important;
        padding-right: 0.35rem !important;
        padding-bottom: 0rem !important;
    }

    header[data-testid="stHeader"] {
        display: none;
    }

    footer {
        display: none;
    }

    iframe {
        width: 100% !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# ALTURA DEL COMPONENTE
# ============================================================

COMPONENT_HEIGHT = 860


# ============================================================
# HTML + CSS + JAVASCRIPT
# ============================================================

APP_HTML = r"""
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">

<style>
    :root {
        --azul: #0B1F3A;
        --azul2: #123B6D;
        --verde: #1B8A3A;
        --rojo: #E53935;
        --rojo2: #C62828;
        --gris: #667085;
        --borde: #E4E7EC;
        --fondo: #F5F7FB;
        --texto: #111827;
    }

    * {
        box-sizing: border-box;
    }

    html, body {
        width: 100%;
        height: 100%;
        margin: 0;
        padding: 0;
        overflow: hidden;
        font-family: Arial, Helvetica, sans-serif;
        background: var(--fondo);
        color: var(--texto);
    }

    .app {
        width: 100vw;
        height: 100vh;
        padding: 10px 12px;
        display: grid;
        grid-template-rows: 70px 52px minmax(0, 1fr) 42px;
        gap: 8px;
        overflow: hidden;
        background: var(--fondo);
    }

    .hero {
        background: linear-gradient(135deg, #0B1F3A 0%, #123B6D 52%, #1B5E20 100%);
        color: white;
        border-radius: 20px;
        padding: 10px 20px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        box-shadow: 0 8px 20px rgba(0,0,0,0.18);
        min-height: 0;
    }

    .hero-title {
        font-size: clamp(26px, 2.05vw, 40px);
        font-weight: 950;
        line-height: 1;
        letter-spacing: 0.2px;
    }

    .hero-subtitle {
        font-size: clamp(13px, 0.9vw, 18px);
        opacity: 0.94;
        margin-top: 5px;
    }

    .hero-badge {
        background: rgba(255,255,255,0.15);
        border: 1px solid rgba(255,255,255,0.30);
        padding: 9px 15px;
        border-radius: 16px;
        font-size: clamp(12px, 0.8vw, 15px);
        font-weight: 800;
        text-align: right;
        min-width: 220px;
        line-height: 1.15;
    }

    .controls {
        display: grid;
        grid-template-columns: repeat(6, minmax(90px, 1fr)) minmax(150px, 0.95fr) minmax(150px, 0.95fr) minmax(140px, 0.85fr);
        gap: 10px;
        align-items: stretch;
        min-height: 0;
    }

    button {
        width: 100%;
        height: 100%;
        border: none;
        border-radius: 15px;
        background: white;
        color: #0B1F3A;
        font-size: clamp(13px, 0.85vw, 16px);
        font-weight: 900;
        cursor: pointer;
        box-shadow: 0 3px 10px rgba(0,0,0,0.08);
        border: 1px solid var(--borde);
        transition: transform 0.12s ease, border 0.12s ease, color 0.12s ease;
    }

    button:hover {
        transform: translateY(-1px);
        border-color: var(--rojo2);
        color: var(--rojo2);
    }

    button.primary {
        background: var(--rojo2);
        color: white;
        border-color: var(--rojo2);
    }

    button.primary:hover {
        color: white;
        filter: brightness(0.95);
    }

    .control-box {
        background: white;
        border: 1px solid var(--borde);
        border-radius: 15px;
        padding: 6px 10px;
        box-shadow: 0 3px 10px rgba(0,0,0,0.06);
        display: flex;
        flex-direction: column;
        justify-content: center;
        min-width: 0;
    }

    .control-box label {
        font-size: 11px;
        color: var(--gris);
        font-weight: 800;
        margin-bottom: 3px;
    }

    select, input[type="range"] {
        width: 100%;
    }

    .main {
        min-height: 0;
        display: grid;
        grid-template-columns: minmax(0, 1.42fr) minmax(410px, 1fr);
        gap: 10px;
        overflow: hidden;
    }

    .card {
        background: white;
        border: 1px solid var(--borde);
        border-radius: 22px;
        box-shadow: 0 4px 16px rgba(0,0,0,0.08);
        overflow: hidden;
        min-height: 0;
    }

    .simulation-card {
        padding: 12px;
        display: grid;
        grid-template-rows: 34px minmax(0, 1fr);
        min-height: 0;
    }

    .canvas-title {
        text-align: center;
        font-size: clamp(16px, 1.12vw, 22px);
        font-weight: 900;
        color: #111827;
        line-height: 1.2;
    }

    .sim-wrap {
        min-height: 0;
        overflow: hidden;
    }

    #simCanvas {
        width: 100%;
        height: 100%;
        display: block;
        border-radius: 16px;
        background: #FFFFFF;
    }

    .right-panel {
        min-height: 0;
        display: grid;
        grid-template-rows: 205px minmax(0, 1fr);
        gap: 10px;
        overflow: hidden;
    }

    .metrics-card {
        padding: 10px;
        display: grid;
        grid-template-rows: 72px 52px 42px;
        gap: 8px;
        min-height: 0;
    }

    .pi-main {
        background: #FFFFFF;
        border: 1px solid var(--borde);
        border-radius: 18px;
        padding: 8px 13px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        min-height: 0;
    }

    .metric-label {
        font-size: clamp(11px, 0.75vw, 13px);
        color: var(--gris);
        font-weight: 850;
        margin-bottom: 2px;
    }

    .pi-value {
        font-size: clamp(32px, 2.6vw, 52px);
        color: var(--rojo2);
        font-weight: 950;
        line-height: 1;
    }

    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 8px;
        min-height: 0;
    }

    .metric-mini {
        background: #F8FAFC;
        border: 1px solid var(--borde);
        border-radius: 15px;
        padding: 7px 9px;
        min-width: 0;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    .metric-mini .value {
        font-size: clamp(17px, 1.25vw, 26px);
        font-weight: 950;
        color: var(--azul);
        line-height: 1.05;
        white-space: nowrap;
    }

    .formula {
        background: #F8FAFC;
        border: 1px solid var(--borde);
        border-radius: 15px;
        padding: 4px 10px;
        font-size: clamp(13px, 0.9vw, 17px);
        font-weight: 900;
        text-align: center;
        color: #0B1F3A;
        display: flex;
        align-items: center;
        justify-content: center;
        overflow: hidden;
        white-space: nowrap;
    }

    .formula span {
        color: var(--rojo2);
    }

    .charts {
        min-height: 0;
        display: grid;
        grid-template-rows: 1fr 1fr;
        gap: 10px;
        overflow: hidden;
    }

    .chart-card {
        padding: 8px 10px;
        display: grid;
        grid-template-rows: 22px minmax(0, 1fr);
        min-height: 0;
    }

    .chart-title {
        text-align: center;
        font-size: clamp(12px, 0.82vw, 16px);
        font-weight: 900;
        color: #111827;
        line-height: 1.15;
    }

    canvas.chart {
        width: 100%;
        height: 100%;
        display: block;
        background: #FFFFFF;
        border-radius: 12px;
        min-height: 0;
    }

    .bottom-note {
        background: white;
        border: 1px solid var(--borde);
        border-radius: 18px;
        padding: 8px 16px;
        box-shadow: 0 4px 14px rgba(0,0,0,0.06);
        font-size: clamp(12px, 0.82vw, 15px);
        color: #344054;
        line-height: 1.25;
        overflow: hidden;
        display: flex;
        align-items: center;
    }

    .red {
        color: var(--rojo);
        font-weight: 900;
    }

    .green {
        color: var(--verde);
        font-weight: 900;
    }

    @media (max-width: 1200px) {
        .app {
            height: auto;
            min-height: 100vh;
            overflow: auto;
            grid-template-rows: auto auto auto auto;
        }

        .hero {
            min-height: 78px;
        }

        .controls {
            grid-template-columns: repeat(3, 1fr);
            grid-auto-rows: 52px;
        }

        .main {
            grid-template-columns: 1fr;
            overflow: visible;
        }

        .simulation-card {
            height: 640px;
        }

        .right-panel {
            grid-template-rows: auto 520px;
            overflow: visible;
        }

        .hero-badge {
            display: none;
        }

        .bottom-note {
            height: auto;
        }

        html, body {
            overflow: auto;
        }
    }
</style>
</head>

<body>
<div class="app">

    <div class="hero">
        <div>
            <div class="hero-title">Monte Carlo Lab: aproximando π</div>
            <div class="hero-subtitle">BoscoTechLab | Azar, geometría, arroz y programación</div>
        </div>
        <div class="hero-badge">
            Experiencia interactiva<br>
            Método de Monte Carlo
        </div>
    </div>

    <div class="controls">
        <button onclick="lanzar(50)">Lanzar 50</button>
        <button onclick="lanzar(100)">Lanzar 100</button>
        <button onclick="lanzar(500)">Lanzar 500</button>
        <button onclick="lanzar(1000)">Lanzar 1000</button>
        <button class="primary" onclick="lanzar(3000)">Modo automático</button>
        <button onclick="reiniciar()">Reiniciar</button>

        <div class="control-box">
            <label>Puntos por paso</label>
            <select id="paso">
                <option value="5">5</option>
                <option value="10">10</option>
                <option value="20" selected>20</option>
                <option value="25">25</option>
                <option value="50">50</option>
                <option value="100">100</option>
            </select>
        </div>

        <div class="control-box">
            <label>Velocidad</label>
            <input id="velocidad" type="range" min="5" max="90" value="22">
        </div>

        <div class="control-box">
            <label>Tamaño punto</label>
            <input id="tamano" type="range" min="3" max="12" value="6">
        </div>
    </div>

    <div class="main">
        <div class="card simulation-card">
            <div class="canvas-title">Lanzamientos aleatorios dentro del cuadrado</div>
            <div class="sim-wrap">
                <canvas id="simCanvas"></canvas>
            </div>
        </div>

        <div class="right-panel">
            <div class="card metrics-card">
                <div class="pi-main">
                    <div class="metric-label">π aproximado</div>
                    <div class="pi-value" id="piValue">—</div>
                </div>

                <div class="metrics-grid">
                    <div class="metric-mini">
                        <div class="metric-label">Total</div>
                        <div class="value" id="totalValue">0</div>
                    </div>

                    <div class="metric-mini">
                        <div class="metric-label">Dentro</div>
                        <div class="value" id="dentroValue">0</div>
                    </div>

                    <div class="metric-mini">
                        <div class="metric-label">Fuera</div>
                        <div class="value" id="fueraValue">0</div>
                    </div>

                    <div class="metric-mini">
                        <div class="metric-label">Error</div>
                        <div class="value" id="errorValue">—</div>
                    </div>
                </div>

                <div class="formula">
                    π ≈ <span>&nbsp;4&nbsp;</span> ×
                    <span>&nbsp;N<sub>dentro</sub>&nbsp;</span> /
                    <span>&nbsp;N<sub>total</sub>&nbsp;</span>
                </div>
            </div>

            <div class="charts">
                <div class="card chart-card">
                    <div class="chart-title">Error absoluto frente al valor real de π</div>
                    <canvas class="chart" id="errorCanvas"></canvas>
                </div>

                <div class="card chart-card">
                    <div class="chart-title">Convergencia de la aproximación</div>
                    <canvas class="chart" id="piCanvas"></canvas>
                </div>
            </div>
        </div>
    </div>

    <div class="bottom-note">
        <strong>Lectura para el visitante:&nbsp;</strong>
        los puntos <span class="red">&nbsp;rojos&nbsp;</span> caen dentro de la circunferencia;
        los puntos <span class="green">&nbsp;verdes&nbsp;</span> caen fuera de ella, pero dentro del cuadrado.
        Al aumentar los puntos, la proporción permite aproximar el valor de π.
    </div>

</div>

<script>
    const PI_REAL = Math.PI;

    const state = {
        r: 1,
        puntos: [],
        dentro: 0,
        fuera: 0,
        historialTotal: [],
        historialPi: [],
        historialError: [],
        animando: false
    };

    const simCanvas = document.getElementById("simCanvas");
    const errorCanvas = document.getElementById("errorCanvas");
    const piCanvas = document.getElementById("piCanvas");

    const piValue = document.getElementById("piValue");
    const totalValue = document.getElementById("totalValue");
    const dentroValue = document.getElementById("dentroValue");
    const fueraValue = document.getElementById("fueraValue");
    const errorValue = document.getElementById("errorValue");

    function prepararCanvas(canvas) {
        const rect = canvas.getBoundingClientRect();
        const dpr = window.devicePixelRatio || 1;

        canvas.width = Math.max(10, Math.floor(rect.width * dpr));
        canvas.height = Math.max(10, Math.floor(rect.height * dpr));

        const ctx = canvas.getContext("2d");
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

        return {
            ctx: ctx,
            w: rect.width,
            h: rect.height
        };
    }

    function numeroAleatorio(min, max) {
        return Math.random() * (max - min) + min;
    }

    function agregarPuntos(cantidad) {
        for (let i = 0; i < cantidad; i++) {
            const x = numeroAleatorio(-state.r, state.r);
            const y = numeroAleatorio(-state.r, state.r);
            const dentro = (x * x + y * y) <= state.r * state.r;

            state.puntos.push({
                x: x,
                y: y,
                dentro: dentro
            });

            if (dentro) {
                state.dentro += 1;
            } else {
                state.fuera += 1;
            }
        }

        registrarHistorial();
    }

    function calcularPi() {
        const total = state.puntos.length;

        if (total === 0) {
            return null;
        }

        return 4 * state.dentro / total;
    }

    function registrarHistorial() {
        const total = state.puntos.length;
        const piAprox = calcularPi();

        if (piAprox === null) {
            return;
        }

        state.historialTotal.push(total);
        state.historialPi.push(piAprox);
        state.historialError.push(Math.abs(PI_REAL - piAprox));
    }

    function actualizarMetricas() {
        const total = state.puntos.length;
        const piAprox = calcularPi();

        totalValue.textContent = total.toString();
        dentroValue.textContent = state.dentro.toString();
        fueraValue.textContent = state.fuera.toString();

        if (piAprox === null) {
            piValue.textContent = "—";
            errorValue.textContent = "—";
        } else {
            piValue.textContent = piAprox.toFixed(6);
            errorValue.textContent = Math.abs(PI_REAL - piAprox).toFixed(6);
        }
    }

    function dibujarSimulacion() {
        const data = prepararCanvas(simCanvas);
        const ctx = data.ctx;
        const w = data.w;
        const h = data.h;

        ctx.clearRect(0, 0, w, h);
        ctx.fillStyle = "#FFFFFF";
        ctx.fillRect(0, 0, w, h);

        const margen = Math.max(24, Math.min(w, h) * 0.045);
        const lado = Math.min(w, h) - 2 * margen;
        const left = (w - lado) / 2;
        const top = (h - lado) / 2;
        const centroX = left + lado / 2;
        const centroY = top + lado / 2;
        const radioPx = lado / 2;

        dibujarCuadricula(ctx, left, top, lado);

        ctx.strokeStyle = "#111111";
        ctx.lineWidth = 2.5;
        ctx.strokeRect(left, top, lado, lado);

        ctx.beginPath();
        ctx.arc(centroX, centroY, radioPx, 0, 2 * Math.PI);
        ctx.strokeStyle = "#111111";
        ctx.lineWidth = 2.5;
        ctx.stroke();

        const tamano = parseInt(document.getElementById("tamano").value);

        for (const p of state.puntos) {
            const px = left + ((p.x + state.r) / (2 * state.r)) * lado;
            const py = top + ((state.r - p.y) / (2 * state.r)) * lado;

            ctx.beginPath();
            ctx.arc(px, py, tamano, 0, 2 * Math.PI);
            ctx.fillStyle = p.dentro ? "rgba(229,57,53,0.78)" : "rgba(27,138,58,0.78)";
            ctx.fill();
        }

        dibujarLeyenda(ctx, left, top, lado);
    }

    function dibujarCuadricula(ctx, left, top, lado) {
        ctx.save();

        ctx.strokeStyle = "rgba(152,162,179,0.22)";
        ctx.lineWidth = 1;

        for (let i = 1; i < 4; i++) {
            const posX = left + (lado / 4) * i;
            const posY = top + (lado / 4) * i;

            ctx.beginPath();
            ctx.moveTo(posX, top);
            ctx.lineTo(posX, top + lado);
            ctx.stroke();

            ctx.beginPath();
            ctx.moveTo(left, posY);
            ctx.lineTo(left + lado, posY);
            ctx.stroke();
        }

        ctx.strokeStyle = "rgba(102,112,133,0.55)";
        ctx.lineWidth = 1.2;

        ctx.beginPath();
        ctx.moveTo(left, top + lado / 2);
        ctx.lineTo(left + lado, top + lado / 2);
        ctx.stroke();

        ctx.beginPath();
        ctx.moveTo(left + lado / 2, top);
        ctx.lineTo(left + lado / 2, top + lado);
        ctx.stroke();

        ctx.restore();
    }

    function dibujarLeyenda(ctx, left, top, lado) {
        const ancho = 230;
        const alto = 48;
        const x = left + lado - ancho - 10;
        const y = top + lado - alto - 10;

        ctx.save();

        ctx.fillStyle = "rgba(255,255,255,0.88)";
        ctx.strokeStyle = "#D0D5DD";
        ctx.lineWidth = 1;

        redondearRect(ctx, x, y, ancho, alto, 10);
        ctx.fill();
        ctx.stroke();

        ctx.fillStyle = "#E53935";
        ctx.beginPath();
        ctx.arc(x + 16, y + 16, 6, 0, 2 * Math.PI);
        ctx.fill();

        ctx.fillStyle = "#111827";
        ctx.font = "12px Arial";
        ctx.fillText("Dentro de la circunferencia", x + 30, y + 20);

        ctx.fillStyle = "#1B8A3A";
        ctx.beginPath();
        ctx.arc(x + 16, y + 34, 6, 0, 2 * Math.PI);
        ctx.fill();

        ctx.fillStyle = "#111827";
        ctx.fillText("Fuera de la circunferencia", x + 30, y + 38);

        ctx.restore();
    }

    function redondearRect(ctx, x, y, w, h, r) {
        ctx.beginPath();
        ctx.moveTo(x + r, y);
        ctx.lineTo(x + w - r, y);
        ctx.quadraticCurveTo(x + w, y, x + w, y + r);
        ctx.lineTo(x + w, y + h - r);
        ctx.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
        ctx.lineTo(x + r, y + h);
        ctx.quadraticCurveTo(x, y + h, x, y + h - r);
        ctx.lineTo(x, y + r);
        ctx.quadraticCurveTo(x, y, x + r, y);
        ctx.closePath();
    }

    function dibujarGrafica(canvas, datosY, tituloY, color, modoPi) {
        const data = prepararCanvas(canvas);
        const ctx = data.ctx;
        const w = data.w;
        const h = data.h;

        ctx.clearRect(0, 0, w, h);
        ctx.fillStyle = "#FFFFFF";
        ctx.fillRect(0, 0, w, h);

        const margenIzq = 50;
        const margenDer = 14;
        const margenSup = 10;
        const margenInf = 30;

        const gx = margenIzq;
        const gy = margenSup;
        const gw = w - margenIzq - margenDer;
        const gh = h - margenSup - margenInf;

        ctx.strokeStyle = "#E4E7EC";
        ctx.lineWidth = 1;

        for (let i = 0; i <= 4; i++) {
            const y = gy + (gh / 4) * i;

            ctx.beginPath();
            ctx.moveTo(gx, y);
            ctx.lineTo(gx + gw, y);
            ctx.stroke();
        }

        ctx.strokeStyle = "#98A2B3";
        ctx.lineWidth = 1.2;

        ctx.beginPath();
        ctx.moveTo(gx, gy);
        ctx.lineTo(gx, gy + gh);
        ctx.lineTo(gx + gw, gy + gh);
        ctx.stroke();

        if (datosY.length === 0) {
            ctx.fillStyle = "#667085";
            ctx.font = "13px Arial";
            ctx.textAlign = "center";
            ctx.fillText("La gráfica aparecerá durante la simulación", w / 2, h / 2);
            return;
        }

        const xs = state.historialTotal;
        const maxX = xs[xs.length - 1];

        let minY = Math.min(...datosY);
        let maxY = Math.max(...datosY);

        if (modoPi) {
            minY = Math.min(minY, PI_REAL);
            maxY = Math.max(maxY, PI_REAL);
        } else {
            minY = 0;
        }

        if (Math.abs(maxY - minY) < 0.000001) {
            maxY = minY + 0.1;
        }

        const margenY = (maxY - minY) * 0.12;

        if (modoPi) {
            minY = minY - margenY;
            maxY = maxY + margenY;
        } else {
            minY = 0;
            maxY = maxY + margenY;
        }

        function mapX(valor) {
            if (maxX === 0) {
                return gx;
            }

            return gx + (valor / maxX) * gw;
        }

        function mapY(valor) {
            return gy + gh - ((valor - minY) / (maxY - minY)) * gh;
        }

        if (modoPi) {
            const yPi = mapY(PI_REAL);

            ctx.strokeStyle = "#111111";
            ctx.setLineDash([6, 5]);
            ctx.lineWidth = 1.6;

            ctx.beginPath();
            ctx.moveTo(gx, yPi);
            ctx.lineTo(gx + gw, yPi);
            ctx.stroke();

            ctx.setLineDash([]);

            ctx.fillStyle = "#111111";
            ctx.font = "11px Arial";
            ctx.textAlign = "right";
            ctx.fillText("π real", gx + gw - 4, yPi - 5);
        }

        ctx.strokeStyle = color;
        ctx.lineWidth = 2.4;
        ctx.beginPath();

        for (let i = 0; i < datosY.length; i++) {
            const px = mapX(xs[i]);
            const py = mapY(datosY[i]);

            if (i === 0) {
                ctx.moveTo(px, py);
            } else {
                ctx.lineTo(px, py);
            }
        }

        ctx.stroke();

        const ultimoX = mapX(xs[xs.length - 1]);
        const ultimoY = mapY(datosY[datosY.length - 1]);

        ctx.fillStyle = color;
        ctx.beginPath();
        ctx.arc(ultimoX, ultimoY, 4.5, 0, 2 * Math.PI);
        ctx.fill();

        ctx.fillStyle = "#667085";
        ctx.font = "11px Arial";
        ctx.textAlign = "right";
        ctx.fillText(maxY.toFixed(modoPi ? 3 : 4), gx - 6, gy + 5);
        ctx.fillText(minY.toFixed(modoPi ? 3 : 4), gx - 6, gy + gh);

        ctx.textAlign = "center";
        ctx.fillText("Puntos", gx + gw / 2, h - 8);

        ctx.save();
        ctx.translate(14, gy + gh / 2);
        ctx.rotate(-Math.PI / 2);
        ctx.fillText(tituloY, 0, 0);
        ctx.restore();
    }

    function dibujarTodo() {
        actualizarMetricas();
        dibujarSimulacion();
        dibujarGrafica(errorCanvas, state.historialError, "Error", "#C62828", false);
        dibujarGrafica(piCanvas, state.historialPi, "π estimado", "#1565C0", true);
    }

    function lanzar(cantidadTotal) {
        if (state.animando) {
            return;
        }

        state.animando = true;

        let restantes = cantidadTotal;

        const pasoControl = document.getElementById("paso");
        const velocidadControl = document.getElementById("velocidad");

        function ciclo() {
            const paso = parseInt(pasoControl.value);
            const velocidad = parseInt(velocidadControl.value);
            const cantidadActual = Math.min(paso, restantes);

            agregarPuntos(cantidadActual);
            dibujarTodo();

            restantes -= cantidadActual;

            if (restantes > 0) {
                setTimeout(ciclo, velocidad);
            } else {
                state.animando = false;
            }
        }

        ciclo();
    }

    function reiniciar() {
        if (state.animando) {
            return;
        }

        state.puntos = [];
        state.dentro = 0;
        state.fuera = 0;
        state.historialTotal = [];
        state.historialPi = [];
        state.historialError = [];

        dibujarTodo();
    }

    window.addEventListener("resize", dibujarTodo);
    document.getElementById("tamano").addEventListener("input", dibujarTodo);

    setTimeout(dibujarTodo, 50);
    setTimeout(dibujarTodo, 250);
</script>

</body>
</html>
"""


components.html(APP_HTML, height=COMPONENT_HEIGHT, scrolling=False)