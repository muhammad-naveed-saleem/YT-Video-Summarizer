const API_BASE_URL = "http://127.0.0.1:8000";

const form = document.getElementById("summarize-form");
const urlInput = document.getElementById("url-input");
const submitBtn = document.getElementById("submit-btn");
const submitLabel = submitBtn.querySelector(".button-label");
const statusEl = document.getElementById("status");
const errorEl = document.getElementById("error");
const summaryEl = document.getElementById("summary");

form.addEventListener("submit", async (event) => {
  event.preventDefault();

  const url = urlInput.value.trim();
  errorEl.textContent = "";
  statusEl.textContent = "";
  statusEl.classList.remove("loading");
  summaryEl.style.display = "none";
  summaryEl.innerHTML = "";

  if (!url) {
    errorEl.textContent = "Please enter a YouTube URL.";
    urlInput.focus();
    return;
  }

  submitBtn.disabled = true;
  submitLabel.textContent = "Summarizing";
  statusEl.classList.add("loading");
  statusEl.textContent = "Analyzing transcript and generating insights…";

  try {
    const response = await fetch(`${API_BASE_URL}/api/summarize`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ url, languages: ["en"] }),
    });

    const rawText = await response.text();
    let data = {};

    try {
      data = rawText ? JSON.parse(rawText) : {};
    } catch {
      data = { detail: rawText || "Unexpected server response." };
    }

    if (!response.ok) {
      throw new Error(data.detail || `Server error (${response.status}).`);
    }

    summaryEl.innerHTML = marked.parse(data.summary);
    summaryEl.style.display = "block";
    summaryEl.scrollIntoView({ behavior: "smooth", block: "start" });
  } catch (err) {
    errorEl.textContent = err.message || "Network error contacting backend.";
  } finally {
    submitBtn.disabled = false;
    submitLabel.textContent = "Summarize";
    statusEl.textContent = "";
    statusEl.classList.remove("loading");
  }
});

const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

if (!prefersReducedMotion.matches) {
  let pointerFrame;

  window.addEventListener("pointermove", (event) => {
    if (pointerFrame) return;

    pointerFrame = requestAnimationFrame(() => {
      const x = Math.round((event.clientX / window.innerWidth) * 100);
      const y = Math.round((event.clientY / window.innerHeight) * 100);
      document.documentElement.style.setProperty("--pointer-x", `${x}%`);
      document.documentElement.style.setProperty("--pointer-y", `${y}%`);
      pointerFrame = null;
    });
  }, { passive: true });
}

if (!prefersReducedMotion.matches && window.matchMedia("(pointer: fine)").matches) {
  const canvas = document.createElement("canvas");
  canvas.className = "cursor-trail";
  canvas.setAttribute("aria-hidden", "true");
  document.body.appendChild(canvas);

  const context = canvas.getContext("2d");
  const particles = [];
  const trailPalette = [
    [95, 220, 160],
    [255, 220, 95],
    [255, 145, 85],
    [240, 85, 95],
    [235, 120, 170],
  ];
  let trailProgress = 0;

  function interpolatedTrailColor(progress) {
    const position = ((progress % 1) + 1) % 1 * trailPalette.length;
    const index = Math.floor(position) % trailPalette.length;
    const nextIndex = (index + 1) % trailPalette.length;
    const mix = position - Math.floor(position);
    return trailPalette[index].map((channel, channelIndex) =>
      Math.round(channel + (trailPalette[nextIndex][channelIndex] - channel) * mix)
    );
  }

  let width = window.innerWidth;
  let height = window.innerHeight;
  let pointerX = width / 2;
  let pointerY = height / 2;
  let trailX = pointerX;
  let trailY = pointerY;
  let lastSpawn = 0;

  function resizeTrail() {
    const ratio = Math.min(window.devicePixelRatio || 1, 2);
    width = window.innerWidth;
    height = window.innerHeight;
    canvas.width = width * ratio;
    canvas.height = height * ratio;
    canvas.style.width = `${width}px`;
    canvas.style.height = `${height}px`;
    context.setTransform(ratio, 0, 0, ratio, 0, 0);
  }

  window.addEventListener("resize", resizeTrail, { passive: true });
  resizeTrail();

  window.addEventListener("pointermove", (event) => {
    pointerX = event.clientX;
    pointerY = event.clientY;

    const now = performance.now();
    if (now - lastSpawn > 28 && particles.length < 42) {
      trailProgress = (trailProgress + 0.045) % 1;
      particles.push({
        x: pointerX,
        y: pointerY,
        radius: 5 + Math.random() * 7,
        life: 1,
        driftX: (Math.random() - 0.5) * 0.35,
        driftY: (Math.random() - 0.5) * 0.35,
        color: interpolatedTrailColor(trailProgress),
      });
      lastSpawn = now;
    }
  }, { passive: true });

  function drawTrail() {
    trailX += (pointerX - trailX) * 0.18;
    trailY += (pointerY - trailY) * 0.18;

    context.clearRect(0, 0, width, height);

    for (let index = particles.length - 1; index >= 0; index -= 1) {
      const particle = particles[index];
      particle.x += particle.driftX;
      particle.y += particle.driftY;
      particle.radius += 0.08;
      particle.life -= 0.018;

      if (particle.life <= 0) {
        particles.splice(index, 1);
        continue;
      }

      context.beginPath();
      context.arc(particle.x, particle.y, particle.radius, 0, Math.PI * 2);
      context.fillStyle = `rgba(${particle.color.join(", ")}, ${particle.life * 0.22})`;
      context.fill();
    }

    context.beginPath();
    context.arc(trailX, trailY, 54, 0, Math.PI * 2);
    const glow = context.createRadialGradient(trailX, trailY, 0, trailX, trailY, 54);
    const glowColor = interpolatedTrailColor(trailProgress);
    glow.addColorStop(0, `rgba(${glowColor.join(", ")}, 0.13)`);
    glow.addColorStop(0.42, `rgba(${glowColor.join(", ")}, 0.055)`);
    glow.addColorStop(1, `rgba(${glowColor.join(", ")}, 0)`);
    context.fillStyle = glow;
    context.fill();

    requestAnimationFrame(drawTrail);
  }

  requestAnimationFrame(drawTrail);
}