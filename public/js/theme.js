// Apply the saved theme before the first paint so the page never flashes the wrong one.
try {
  var t = new URLSearchParams(location.search).get("theme") || JSON.parse(localStorage.getItem("disclosure:theme") || '"light"');
  if (t === "dark") document.documentElement.classList.add("dark");
} catch (e) {}
