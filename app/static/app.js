const examples = [
  "wireless headphones",
  "दौड़ने के जूते",
  "प्रेशर कुकर",
  "college laptop bag",
  "चेहरे की सनस्क्रीन",
  "5g camera phone",
  "बासमती चावल",
  "yoga mat",
];

const form = document.querySelector("#search-form");
const input = document.querySelector("#query");
const chips = document.querySelector("#chips");
const results = document.querySelector("#results");
const statusNode = document.querySelector("#status");
const modelNode = document.querySelector("#model");
const template = document.querySelector("#product-card");
const currency = new Intl.NumberFormat("en-IN", {
  style: "currency",
  currency: "INR",
  maximumFractionDigits: 0,
});

function renderChips() {
  chips.innerHTML = "";
  for (const query of examples) {
    const button = document.createElement("button");
    button.className = "chip";
    button.type = "button";
    button.textContent = query;
    button.addEventListener("click", () => {
      input.value = query;
      runSearch(query);
    });
    chips.append(button);
  }
}

async function runSearch(query = "") {
  const trimmed = query.trim();
  statusNode.textContent = trimmed ? `Searching for “${trimmed}”...` : "Showing featured products...";
  modelNode.textContent = "";

  try {
    const response = await fetch("/api/search", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ query: trimmed || "popular products", limit: 9 }),
    });
    if (!response.ok) {
      throw new Error(`Search failed with ${response.status}`);
    }
    const payload = await response.json();
    renderResults(payload);
  } catch (error) {
    statusNode.textContent = "Search is unavailable. Please try again.";
    modelNode.textContent = error.message;
    results.innerHTML = "";
  }
}

function renderResults(payload) {
  const products = payload.products || [];
  results.innerHTML = "";
  statusNode.textContent = `${products.length} products retrieved`;
  modelNode.textContent = `${payload.language.toUpperCase()} · ${payload.model} · ${payload.latency_ms}ms`;

  if (!products.length) {
    const empty = document.createElement("div");
    empty.className = "empty";
    empty.textContent = "No products matched. Try a broader product name, category, or Hindi/English synonym.";
    results.append(empty);
    return;
  }

  for (const product of products) {
    const node = template.content.cloneNode(true);
    node.querySelector(".product-card__image").textContent = product.image;
    node.querySelector(".category").textContent = product.category;
    node.querySelector(".score").textContent = `score ${Math.round(product.score)}`;
    node.querySelector("h3").textContent = product.name_en;
    node.querySelector(".hindi-name").textContent = product.name_hi;
    node.querySelector(".description").textContent = product.description_en;
    node.querySelector(".price").textContent = currency.format(product.price);
    node.querySelector(".rating").textContent = `★ ${product.rating}`;

    const reasons = node.querySelector(".reasons");
    for (const reason of product.reasons || []) {
      const pill = document.createElement("span");
      pill.textContent = reason;
      reasons.append(pill);
    }
    results.append(node);
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  runSearch(input.value);
});

renderChips();
runSearch("popular products");

