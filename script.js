const yearEl = document.getElementById("year");
const themeToggle = document.getElementById("theme-toggle");

if (yearEl) {
  yearEl.textContent = new Date().getFullYear();
}

const setTheme = (theme) => {
  const lightMode = theme === "light";
  document.body.classList.toggle("light", lightMode);
  if (themeToggle) {
    themeToggle.textContent = lightMode ? "Dark" : "Light";
  }
  localStorage.setItem("theme", theme);
};

const savedTheme = localStorage.getItem("theme");
const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
setTheme(savedTheme || (prefersDark ? "dark" : "light"));

if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    const current = document.body.classList.contains("light") ? "light" : "dark";
    setTheme(current === "light" ? "dark" : "light");
  });
}

// Safe JSON fetch helper: throws a clear error when response isn't JSON.
window.safeFetch = async function (input, init) {
  const res = await fetch(input, init);
  const ct = res.headers.get("content-type") || "";
  if (ct.includes("application/json")) {
    const data = await res.json();
    if (!res.ok) throw new Error(data && data.error ? data.error : JSON.stringify(data));
    return data;
  }
  const text = await res.text();
  throw new Error(`Non-JSON response (${res.status}): ${text}`);
};


/* Page transitions and lightweight section reveals */
document.body.classList.add("page-ready");
const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
if (!reduceMotion) {
  document.querySelectorAll("main .section").forEach((section, index) => {
    if (index > 0) section.classList.add("reveal-ready");
  });
  if ("IntersectionObserver" in window) {
    const revealObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    document.querySelectorAll(".reveal-ready").forEach(section => revealObserver.observe(section));
  } else {
    document.querySelectorAll(".reveal-ready").forEach(section => section.classList.add("is-visible"));
  }
}
document.querySelectorAll('.main-nav a[href]').forEach(link => {
  link.addEventListener("click", event => {
    const destination = new URL(link.href, window.location.href);
    if (reduceMotion || destination.origin !== window.location.origin || destination.pathname === window.location.pathname) return;
    event.preventDefault();
    document.body.classList.add("is-leaving");
    window.setTimeout(() => { window.location.href = destination.href; }, 180);
  });
});
