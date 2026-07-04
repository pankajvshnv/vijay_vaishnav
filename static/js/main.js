document.addEventListener("DOMContentLoaded", () => {

  // ---- live clock ----
  const clockEl = document.getElementById("local-clock");
  function tick() {
    if (!clockEl) return;
    const now = new Date();
    clockEl.textContent = now.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" });
  }
  tick();
  setInterval(tick, 1000);

  // ---- scrollspy: sync tab bar + sidebar + breadcrumb with visible section ----
  const sections = document.querySelectorAll(".code-section");
  const tabs = document.querySelectorAll(".tab");
  const fileItems = document.querySelectorAll(".file-item");
  const breadcrumb = document.getElementById("breadcrumb-text");

  const labels = {
    about: "portfolio > about.py",
    projects: "portfolio > projects.py",
    skills: "portfolio > skills.py",
    experience: "portfolio > experience.py",
    contact: "portfolio > contact.sh",
  };

  function setActive(id) {
    tabs.forEach(t => t.classList.toggle("active", t.dataset.section === id));
    fileItems.forEach(f => f.classList.toggle("active", f.dataset.section === id));
    if (breadcrumb && labels[id]) breadcrumb.textContent = labels[id];
  }

  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) setActive(entry.target.id);
    });
  }, { rootMargin: "-40% 0px -50% 0px", threshold: 0 });

  sections.forEach(sec => observer.observe(sec));

  // ---- mobile sidebar toggle ----
  const sidebar = document.getElementById("sidebar");
  const toggleBtn = document.getElementById("sidebar-toggle");
  if (toggleBtn && sidebar) {
    toggleBtn.addEventListener("click", () => sidebar.classList.toggle("open"));
    document.querySelectorAll(".file-item").forEach(item => {
      item.addEventListener("click", () => sidebar.classList.remove("open"));
    });
  }
});
