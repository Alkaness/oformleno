// Links work without this script; it keeps the Streamlit session and browser history intact.
export default function ({ parentElement, data, setTriggerValue }) {
  document.documentElement.lang = "uk";
  const platformSkip = document.querySelector('[data-testid="stSkipToContent"]');
  if (platformSkip) {
    platformSkip.textContent = "Перейти до основного вмісту";
    platformSkip.setAttribute("aria-label", "Перейти до основного вмісту");
  }
  const root = parentElement.querySelector("#oformleno-landing");
  const dialog = root.querySelector("dialog");
  const lead = root.querySelector(".lead");
  if (data.lead_form) {
    lead.href = data.lead_form;
    lead.hidden = false;
  }
  if (data.counter_script && !window.goatcounter) {
    // Streamlit Cloud shows the app in an iframe, where GoatCounter ignores hits by default.
    window.goatcounter = { no_onload: true, allow_frame: true, endpoint: data.counter_url, early: [] };
    const script = document.createElement("script");
    script.src = data.counter_script;
    script.onload = () => window.goatcounter.early.forEach((hit) => window.goatcounter.count(hit));
    document.head.append(script);
  }
  const count = (path, title) => {
    const counter = window.goatcounter;
    if (!counter) return;
    const hit = { path, title, event: true };
    if (counter.count) counter.count(hit);
    else counter.early.push(hit);
  };
  count("landing", "Лендинг");
  root.onclick = (event) => {
    const target = event.target.closest("a, button");
    if (!target) return;
    const name = target.dataset.count;
    if (name) count(name, target.getAttribute("aria-label") ?? target.textContent);
    if (target.tagName === "BUTTON") {
      if (name) dialog.showModal();
      return;
    }
    if (target === lead || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    if (!target.hash) {
      setTriggerValue("open", true);
      return;
    }
    // A hash in the URL stops Streamlit from rerunning on the browser's Back button.
    const section = root.querySelector(target.hash);
    section.focus({ preventScroll: true });
    section.scrollIntoView({ behavior: "instant", block: "start" });
  };
  return () => window.scrollTo(0, 0);
}
