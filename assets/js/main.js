(() => {
  const root = document.documentElement;
  const KEY = "bentofolio-theme";
  const mq = window.matchMedia("(prefers-color-scheme: dark)");
  const stored = () => { try { const v = localStorage.getItem(KEY); return v === "dark" || v === "light" ? v : null; } catch { return null; } };
  const apply = (t) => { root.dataset.theme = t; document.querySelectorAll("[data-theme-toggle]").forEach(b => { b.setAttribute("aria-checked", String(t === "dark")); b.setAttribute("aria-label", t === "dark" ? "Passer en mode clair" : "Passer en mode sombre"); }); window.dispatchEvent(new Event("themechange")); };
  apply(stored() || (mq.matches ? "dark" : "light"));
  mq.addEventListener?.("change", () => { if (!stored()) apply(mq.matches ? "dark" : "light"); });
  document.querySelectorAll("[data-theme-toggle]").forEach(b => b.addEventListener("click", () => {
    const next = root.dataset.theme === "dark" ? "light" : "dark";
    apply(next); try { localStorage.setItem(KEY, next); } catch {}
  }));

  // Menu mobile
  const burger = document.querySelector(".burger"), menu = document.querySelector(".menu");
  if (burger && menu) {
    const close = () => { menu.classList.remove("open"); burger.setAttribute("aria-expanded", "false"); };
    burger.addEventListener("click", () => { const o = menu.classList.toggle("open"); burger.setAttribute("aria-expanded", String(o)); });
    menu.querySelectorAll("a").forEach(a => a.addEventListener("click", close));
    document.addEventListener("keydown", e => { if (e.key === "Escape") close(); });
  }

  // Pastille « liquid glass » qui glisse entre les liens
  const group = document.querySelector(".nav-links");
  if (group) {
    const pill = document.createElement("span"); pill.className = "pill"; pill.setAttribute("aria-hidden", "true"); group.prepend(pill);
    const links = [...group.querySelectorAll("a")];
    let active = links.find(a => a.getAttribute("aria-current") === "page") || null;
    const moveTo = (a) => {
      if (!a) { pill.style.opacity = "0"; return; }
      const g = group.getBoundingClientRect(), r = a.getBoundingClientRect();
      pill.style.opacity = "1"; pill.style.width = r.width + "px"; pill.style.transform = `translateX(${r.left - g.left}px)`;
    };
    links.forEach(a => { a.addEventListener("mouseenter", () => moveTo(a)); a.addEventListener("focus", () => moveTo(a)); });
    group.addEventListener("mouseleave", () => moveTo(active));
    window.addEventListener("resize", () => moveTo(active));
    moveTo(active);
  }

  // Horloge
  const clock = document.querySelector("[data-clock]");
  if (clock) {
    const hh = clock.querySelector(".h"), mm = clock.querySelector(".m"), ss = clock.querySelector(".s"), txt = clock.querySelector("b");
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const fmt = new Intl.DateTimeFormat("en-GB", { timeZone: clock.dataset.tz || "Europe/Paris", hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false });
    const tick = () => {
      const p = fmt.formatToParts(new Date()), g = t => Number(p.find(x => x.type === t).value);
      const h = g("hour") % 24, m = g("minute"), s = g("second");
      hh.setAttribute("transform", `rotate(${(h % 12) * 30 + m * .5} 32 32)`);
      mm.setAttribute("transform", `rotate(${m * 6 + s * .1} 32 32)`);
      if (!reduce) ss.setAttribute("transform", `rotate(${s * 6} 32 32)`); else ss.remove?.();
      const pad = n => String(n).padStart(2, "0");
      txt.textContent = `${pad(h)}:${pad(m)}`;
      clock.setAttribute("aria-label", `Heure locale ${pad(h)}:${pad(m)}`);
    };
    tick(); setInterval(tick, 1000);
  }

  // Apparition au scroll
  const items = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((es) => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
    items.forEach(i => io.observe(i));
  } else items.forEach(i => i.classList.add("in"));
})();

/* filtres de la page Projets */
(function(){
  var g=document.getElementById("grid");if(!g)return;
  var chips=document.querySelectorAll(".fchip");
  chips.forEach(function(c){c.addEventListener("click",function(){
    var f=c.dataset.f;
    chips.forEach(function(x){var on=x===c;x.classList.toggle("on",on);x.setAttribute("aria-pressed",on)});
    g.querySelectorAll(".pc").forEach(function(p){p.hidden=!(f==="all"||p.dataset.cat.split(" ").indexOf(f)>-1)});
  })});
})();

/* mailto : si aucune messagerie ne s'ouvre, l'adresse est copiée */
document.querySelectorAll('a[href^="mailto:"]').forEach(function(a){
  a.addEventListener('click',function(){
    var addr=a.getAttribute('href').slice(7).split('?')[0],label=a.innerHTML;
    setTimeout(function(){
      if(document.visibilityState!=='visible'||!document.hasFocus())return;
      var done=function(){a.textContent='Adresse copiée';setTimeout(function(){a.innerHTML=label},2500)};
      try{navigator.clipboard.writeText(addr).then(done,function(){})}catch(e){}
    },900);
  });
});
