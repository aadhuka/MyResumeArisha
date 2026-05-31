const reveals = document.querySelectorAll(".reveal");
const counters = document.querySelectorAll("[data-count]");
const navToggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".site-nav");
const glow = document.querySelector(".cursor-glow");
const blogList = document.querySelector("#blogList");
const postCount = document.querySelector("#postCount");
const chatLauncher = document.querySelector("#chatLauncher");
const chatPanel = document.querySelector("#chatPanel");
const chatClose = document.querySelector("#chatClose");
const chatForm = document.querySelector("#chatForm");
const chatInput = document.querySelector("#chatInput");
const chatMessages = document.querySelector("#chatMessages");
const chatKeyForm = document.querySelector("#chatKeyForm");
const chatApiKey = document.querySelector("#chatApiKey");
const chatKeyStatus = document.querySelector("#chatKeyStatus");
const blogStorageKey = "arisha-blog-posts";
const chatHistory = [
  {
    role: "assistant",
    content: "Hi, I can answer questions about Arisha's resume, projects, skills, education, and leadership."
  }
];

const observer = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("visible");

      if (entry.target.classList.contains("stat")) {
        const counter = entry.target.querySelector("[data-count]");
        if (counter) animateCounter(counter);
      }

      observer.unobserve(entry.target);
    });
  },
  { threshold: 0.18 }
);

reveals.forEach((item) => observer.observe(item));

function animateCounter(element) {
  if (element.dataset.done) return;
  element.dataset.done = "true";

  const target = Number(element.dataset.count);
  const isDecimal = !Number.isInteger(target);
  const start = performance.now();
  const duration = 1200;

  function tick(now) {
    const progress = Math.min((now - start) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    const value = target * eased;
    element.textContent = isDecimal ? value.toFixed(2) : Math.round(value).toString();

    if (progress < 1) {
      requestAnimationFrame(tick);
    } else {
      element.textContent = isDecimal ? target.toFixed(2) : target.toString();
    }
  }

  requestAnimationFrame(tick);
}

navToggle?.addEventListener("click", () => {
  const isOpen = nav.classList.toggle("open");
  navToggle.setAttribute("aria-expanded", String(isOpen));
  navToggle.setAttribute("aria-label", isOpen ? "Close navigation" : "Open navigation");
});

nav?.addEventListener("click", (event) => {
  if (!(event.target instanceof HTMLAnchorElement)) return;
  nav.classList.remove("open");
  navToggle?.setAttribute("aria-expanded", "false");
  navToggle?.setAttribute("aria-label", "Open navigation");
});

window.addEventListener("pointermove", (event) => {
  if (!glow) return;
  glow.style.opacity = "1";
  glow.style.left = `${event.clientX}px`;
  glow.style.top = `${event.clientY}px`;
});

counters.forEach((counter) => {
  if (!counter.closest(".stat")) animateCounter(counter);
});

function getPosts() {
  try {
    return JSON.parse(localStorage.getItem(blogStorageKey)) ?? [];
  } catch {
    return [];
  }
}

function formatDate(value) {
  return new Intl.DateTimeFormat("en", {
    month: "short",
    day: "numeric",
    year: "numeric"
  }).format(new Date(value));
}

function sanitizeHtml(html) {
  const template = document.createElement("template");
  template.innerHTML = html;

  template.content.querySelectorAll("script, iframe, object, embed, style, link").forEach((node) => node.remove());
  template.content.querySelectorAll("*").forEach((node) => {
    [...node.attributes].forEach((attribute) => {
      const name = attribute.name.toLowerCase();
      const value = attribute.value.trim().toLowerCase();
      const isUnsafeUrl = (name === "href" || name === "src") && value.startsWith("javascript:");

      if (name.startsWith("on") || isUnsafeUrl) {
        node.removeAttribute(attribute.name);
      }
    });
  });

  return template.innerHTML;
}

function renderPosts() {
  if (!blogList || !postCount) return;

  const posts = getPosts().sort((a, b) => new Date(b.createdAt) - new Date(a.createdAt));
  blogList.textContent = "";
  postCount.textContent = `${posts.length} ${posts.length === 1 ? "post" : "posts"}`;

  if (!posts.length) {
    const empty = document.createElement("p");
    empty.className = "empty-posts";
    empty.textContent = "No posts published yet. New writing will appear here after Arisha signs in and publishes from the blog dashboard.";
    blogList.append(empty);
    return;
  }

  posts.forEach((post) => {
    const article = document.createElement("article");
    article.className = "blog-post";

    const meta = document.createElement("div");
    meta.className = "post-meta";

    const category = document.createElement("span");
    category.className = "post-category";
    category.textContent = post.category;

    const date = document.createElement("span");
    date.textContent = formatDate(post.updatedAt || post.createdAt);
    meta.append(category, date);

    const title = document.createElement("h3");
    title.textContent = post.title;

    const summary = document.createElement("p");
    summary.className = "post-summary";
    summary.textContent = post.summary;

    const body = document.createElement("div");
    body.className = "post-body rich-content";
    body.innerHTML = sanitizeHtml(post.bodyHtml || post.body || "");

    article.append(meta, title, summary, body);
    blogList.append(article);
  });
}

renderPosts();

function toggleChat(open) {
  if (!chatPanel || !chatLauncher) return;
  chatPanel.hidden = !open;
  chatLauncher.setAttribute("aria-expanded", String(open));
  if (open) chatInput?.focus();
}

function addChatMessage(role, content) {
  if (!chatMessages) return null;

  const message = document.createElement("div");
  message.className = `chat-message ${role}`;
  message.textContent = content;
  chatMessages.append(message);
  chatMessages.scrollTop = chatMessages.scrollHeight;
  return message;
}

function showKeyForm(message = "") {
  if (!chatKeyForm) return;
  chatKeyForm.hidden = false;
  if (chatKeyStatus) chatKeyStatus.textContent = message;
  chatApiKey?.focus();
}

chatLauncher?.addEventListener("click", () => {
  toggleChat(chatPanel?.hidden ?? true);
});

chatClose?.addEventListener("click", () => toggleChat(false));

chatKeyForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const apiKey = chatApiKey.value.trim();

  if (!apiKey) {
    chatKeyStatus.textContent = "Paste your OpenAI API key first.";
    return;
  }

  chatKeyStatus.textContent = "Saving key for this local session...";

  try {
    const response = await fetch("/api/key", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ apiKey })
    });
    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.error || "Could not save API key.");
    }

    chatApiKey.value = "";
    chatKeyStatus.textContent = "Key set. You can chat now.";
    setTimeout(() => {
      chatKeyForm.hidden = true;
      chatKeyStatus.textContent = "";
      chatInput?.focus();
    }, 900);
  } catch (error) {
    chatKeyStatus.textContent = error.message || "Could not save API key.";
  }
});

chatForm?.addEventListener("submit", async (event) => {
  event.preventDefault();
  const question = chatInput.value.trim();
  if (!question) return;

  chatInput.value = "";
  addChatMessage("user", question);
  chatHistory.push({ role: "user", content: question });

  const pending = addChatMessage("assistant", "Thinking...");

  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ messages: chatHistory.slice(-10) })
    });
    const data = await response.json();

    if (!response.ok) {
      if (data.code === "missing_api_key") {
        showKeyForm("Set your key here since the terminal is not available.");
      }
      throw new Error(data.error || "Chat request failed.");
    }

    pending.textContent = data.answer;
    chatHistory.push({ role: "assistant", content: data.answer });
  } catch (error) {
    pending.textContent =
      error.message ||
      "I could not reach the resume chat service. Make sure the Node server is running with OPENAI_API_KEY set.";
  }
});
