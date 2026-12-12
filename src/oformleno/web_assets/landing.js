// Links work without this script; it keeps the Streamlit session and browser history intact.
export default function ({ parentElement, setTriggerValue }) {
  document.documentElement.lang = "uk";
  const platformSkip = document.querySelector('[data-testid="stSkipToContent"]');
  if (platformSkip) {
    platformSkip.textContent = "Перейти до основного вмісту";
    platformSkip.setAttribute("aria-label", "Перейти до основного вмісту");
  }
  const root = parentElement.querySelector("#oformleno-landing");
  root.onclick = (event) => {
    const link = event.target.closest("a");
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    if (!link.hash) {
      setTriggerValue("open", true);
      return;
    }
    // A hash in the URL stops Streamlit from rerunning on the browser's Back button.
    const target = root.querySelector(link.hash);
    target.focus({ preventScroll: true });
    target.scrollIntoView({ behavior: "instant", block: "start" });
  };
  return () => window.scrollTo(0, 0);
}
