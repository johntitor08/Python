async function search() {
  const q = document.getElementById("query").value;
  const res = await fetch(`/search?q=${encodeURIComponent(q)}`);
  const data = await res.json();
  const ul = document.getElementById("results");
  ul.innerHTML = "";

  if (data.length === 0) {
    ul.innerHTML = "<li>No results found</li>";
    return;
  }

  data.forEach((r) => {
    const li = document.createElement("li");
    li.textContent = `${r.text} (score: ${r.score.toFixed(3)})`;
    ul.appendChild(li);
  });
}
