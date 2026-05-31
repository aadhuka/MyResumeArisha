const allowedEmail = "aadhuka@googlemail.com";
const testOtp = "786110";
const blogStorageKey = "arisha-blog-posts";
const authStorageKey = "arisha-blog-authenticated";

const loginScreen = document.querySelector("#loginScreen");
const dashboardScreen = document.querySelector("#dashboardScreen");
const otpForm = document.querySelector("#otpForm");
const loginStatus = document.querySelector("#loginStatus");
const logoutButton = document.querySelector("#logoutButton");
const createPostButton = document.querySelector("#createPostButton");
const closeEditorButton = document.querySelector("#closeEditorButton");
const clearEditorButton = document.querySelector("#clearEditorButton");
const editorPanel = document.querySelector("#editorPanel");
const postForm = document.querySelector("#postForm");
const postStatus = document.querySelector("#postStatus");
const adminPostList = document.querySelector("#adminPostList");
const adminPostCount = document.querySelector("#adminPostCount");
const editorMode = document.querySelector("#editorMode");
const editorTitle = document.querySelector("#editorTitle");
const editingPostId = document.querySelector("#editingPostId");
const postTitle = document.querySelector("#postTitle");
const postCategory = document.querySelector("#postCategory");
const postSummary = document.querySelector("#postSummary");
const postBody = document.querySelector("#postBody");
const postBodyEditor = document.querySelector("#postBodyEditor");
const postImageUpload = document.querySelector("#postImageUpload");
const addImageButton = document.querySelector("#addImageButton");
const addLinkButton = document.querySelector("#addLinkButton");

function getPosts() {
  try {
    return JSON.parse(localStorage.getItem(blogStorageKey)) ?? [];
  } catch {
    return [];
  }
}

function savePosts(posts) {
  localStorage.setItem(blogStorageKey, JSON.stringify(posts));
}

function isAuthenticated() {
  return sessionStorage.getItem(authStorageKey) === "true";
}

function setStatus(element, message, type) {
  if (!element) return;
  element.textContent = message;
  element.classList.remove("success", "error");
  if (type) element.classList.add(type);
}

function formatDate(value) {
  return new Intl.DateTimeFormat("en", {
    month: "short",
    day: "numeric",
    year: "numeric"
  }).format(new Date(value));
}

function updateScreens() {
  const signedIn = isAuthenticated();
  loginScreen.hidden = signedIn;
  dashboardScreen.hidden = !signedIn;
  if (signedIn) renderAdminPosts();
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

function renderAdminPosts() {
  const posts = getPosts().sort((a, b) => new Date(b.updatedAt || b.createdAt) - new Date(a.updatedAt || a.createdAt));
  adminPostList.textContent = "";
  adminPostCount.textContent = `${posts.length} ${posts.length === 1 ? "post" : "posts"}`;

  if (!posts.length) {
    const empty = document.createElement("div");
    empty.className = "empty-posts";
    empty.textContent = "No posts yet. Use Create Blog to open the editor and publish the first post.";
    adminPostList.append(empty);
    return;
  }

  posts.forEach((post) => {
    const item = document.createElement("article");
    item.className = "admin-post-item";

    const content = document.createElement("div");
    const meta = document.createElement("span");
    meta.className = "post-meta-line";
    meta.textContent = `${post.category} | ${formatDate(post.updatedAt || post.createdAt)}`;

    const title = document.createElement("h3");
    title.textContent = post.title;

    const summary = document.createElement("p");
    summary.textContent = post.summary;

    content.append(meta, title, summary);

    const actions = document.createElement("div");
    actions.className = "post-row-actions";

    const edit = document.createElement("button");
    edit.className = "button secondary compact-button";
    edit.type = "button";
    edit.textContent = "Edit";
    edit.addEventListener("click", () => openEditor(post));

    const remove = document.createElement("button");
    remove.className = "button delete-post compact-button";
    remove.type = "button";
    remove.textContent = "Delete";
    remove.addEventListener("click", () => {
      savePosts(getPosts().filter((itemPost) => itemPost.id !== post.id));
      renderAdminPosts();
      if (editingPostId.value === post.id) closeEditor();
    });

    actions.append(edit, remove);
    item.append(content, actions);
    adminPostList.append(item);
  });
}

function openEditor(post = null) {
  postForm.reset();
  postBodyEditor.innerHTML = "";
  setStatus(postStatus, "", null);
  editorPanel.hidden = false;

  if (post) {
    editorMode.textContent = "Editing";
    editorTitle.textContent = "Edit Blog";
    editingPostId.value = post.id;
    postTitle.value = post.title;
    postCategory.value = post.category;
    postSummary.value = post.summary;
    postBodyEditor.innerHTML = sanitizeHtml(post.bodyHtml || post.body || "");
  } else {
    editorMode.textContent = "Create";
    editorTitle.textContent = "Create Blog";
    editingPostId.value = "";
  }

  postBodyEditor.focus();
}

function closeEditor() {
  editorPanel.hidden = true;
  postForm.reset();
  postBodyEditor.innerHTML = "";
  editingPostId.value = "";
  setStatus(postStatus, "", null);
}

function insertHtml(html) {
  postBodyEditor.focus();
  document.execCommand("insertHTML", false, html);
}

otpForm.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(otpForm);
  const email = String(data.get("adminEmail") ?? "").trim().toLowerCase();
  const otp = String(data.get("adminOtp") ?? "").trim();

  if (email !== allowedEmail) {
    setStatus(loginStatus, "Only Arisha's email can access the blog dashboard.", "error");
    return;
  }

  if (otp !== testOtp) {
    setStatus(loginStatus, "Invalid OTP. Use the current test OTP.", "error");
    return;
  }

  sessionStorage.setItem(authStorageKey, "true");
  otpForm.reset();
  document.querySelector("#adminEmail").value = allowedEmail;
  setStatus(loginStatus, "", null);
  updateScreens();
});

logoutButton.addEventListener("click", () => {
  sessionStorage.removeItem(authStorageKey);
  closeEditor();
  updateScreens();
});

createPostButton.addEventListener("click", () => openEditor());
closeEditorButton.addEventListener("click", closeEditor);
clearEditorButton.addEventListener("click", () => {
  postForm.reset();
  postBodyEditor.innerHTML = "";
  editingPostId.value = "";
  setStatus(postStatus, "", null);
});

document.querySelectorAll("[data-command]").forEach((button) => {
  button.addEventListener("click", () => {
    const command = button.dataset.command;
    const value = button.dataset.value || null;
    postBodyEditor.focus();
    document.execCommand(command, false, value);
  });
});

addLinkButton.addEventListener("click", () => {
  const url = window.prompt("Paste the link URL");
  if (!url) return;
  postBodyEditor.focus();
  document.execCommand("createLink", false, url);
});

addImageButton.addEventListener("click", () => {
  const url = window.prompt("Paste an image URL");
  if (!url) return;
  insertHtml(`<figure><img src="${url}" alt=""><figcaption>Image</figcaption></figure>`);
});

postImageUpload.addEventListener("change", () => {
  const file = postImageUpload.files?.[0];
  if (!file) return;

  const reader = new FileReader();
  reader.addEventListener("load", () => {
    insertHtml(`<figure><img src="${reader.result}" alt=""><figcaption>${file.name}</figcaption></figure>`);
    postImageUpload.value = "";
  });
  reader.readAsDataURL(file);
});

postForm.addEventListener("submit", (event) => {
  event.preventDefault();

  const bodyHtml = sanitizeHtml(postBodyEditor.innerHTML.trim());
  postBody.value = bodyHtml;

  const title = postTitle.value.trim();
  const category = postCategory.value.trim();
  const summary = postSummary.value.trim();

  if (!title || !category || !summary || !bodyHtml || bodyHtml === "<br>") {
    setStatus(postStatus, "Please complete the title, category, summary, and body before saving.", "error");
    return;
  }

  const posts = getPosts();
  const existingId = editingPostId.value;
  const now = new Date().toISOString();

  if (existingId) {
    const updatedPosts = posts.map((post) => {
      if (post.id !== existingId) return post;
      return {
        ...post,
        title,
        category,
        summary,
        bodyHtml,
        body: bodyHtml,
        updatedAt: now
      };
    });
    savePosts(updatedPosts);
    setStatus(postStatus, "Post updated.", "success");
  } else {
    const post = {
      id: crypto.randomUUID ? crypto.randomUUID() : String(Date.now()),
      title,
      category,
      summary,
      bodyHtml,
      body: bodyHtml,
      createdAt: now,
      updatedAt: now
    };
    savePosts([post, ...posts]);
    setStatus(postStatus, "Post published.", "success");
    editingPostId.value = post.id;
    editorMode.textContent = "Editing";
    editorTitle.textContent = "Edit Blog";
  }

  renderAdminPosts();
});

updateScreens();
