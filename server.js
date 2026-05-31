const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { resumeKnowledge } = require("./resume-knowledge");

const port = Number(process.env.PORT || 4173);
const root = __dirname;
const model = process.env.OPENAI_MODEL || "gpt-4.1-mini";
let runtimeApiKey = process.env.OPENAI_API_KEY || "";

const mimeTypes = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".webp": "image/webp",
  ".pdf": "application/pdf"
};

function sendJson(res, status, data) {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8" });
  res.end(JSON.stringify(data));
}

function readBody(req) {
  return new Promise((resolve, reject) => {
    let body = "";
    req.on("data", (chunk) => {
      body += chunk;
      if (body.length > 1_000_000) {
        req.destroy();
        reject(new Error("Request body too large."));
      }
    });
    req.on("end", () => resolve(body));
    req.on("error", reject);
  });
}

function tokenize(text) {
  return String(text)
    .toLowerCase()
    .replace(/[^a-z0-9+#. ]/g, " ")
    .split(/\s+/)
    .filter((word) => word.length > 2);
}

function retrieveContext(question) {
  const queryWords = new Set(tokenize(question));
  const scored = resumeKnowledge.map((item) => {
    const text = `${item.title} ${item.content}`;
    const words = tokenize(text);
    const score = words.reduce((total, word) => total + (queryWords.has(word) ? 1 : 0), 0);
    return { ...item, score };
  });

  const matches = scored
    .sort((a, b) => b.score - a.score)
    .filter((item) => item.score > 0)
    .slice(0, 5);

  const selected = matches.length ? matches : resumeKnowledge.slice(0, 5);
  return selected.map((item) => `### ${item.title}\n${item.content}`).join("\n\n");
}

function extractOutputText(response) {
  if (typeof response.output_text === "string") return response.output_text;
  const output = response.output || [];
  return output
    .flatMap((item) => item.content || [])
    .filter((content) => content.type === "output_text" || content.type === "text")
    .map((content) => content.text)
    .join("\n")
    .trim();
}

async function handleChat(req, res) {
  const apiKey = runtimeApiKey || process.env.OPENAI_API_KEY;

  if (!apiKey) {
    sendJson(res, 500, {
      code: "missing_api_key",
      error:
        "OPENAI_API_KEY is not set. Use the chat widget's local key setup field or set it before starting server.js."
    });
    return;
  }

  try {
    const body = JSON.parse(await readBody(req));
    const messages = Array.isArray(body.messages) ? body.messages : [];
    const latest = messages.at(-1)?.content || "";

    if (!latest.trim()) {
      sendJson(res, 400, { error: "Please send a question." });
      return;
    }

    const context = retrieveContext(latest);
    const conversation = messages
      .slice(-8)
      .map((message) => `${message.role === "assistant" ? "Assistant" : "Visitor"}: ${message.content}`)
      .join("\n");

    const instructions = [
      "You are Arisha Dhuka's portfolio assistant.",
      "Answer questions based only on the provided resume/project context.",
      "Be professional, friendly, concise, and specific.",
      "If the answer is not in the context, say you do not have that detail and suggest contacting Arisha.",
      "Do not invent achievements, dates, employers, grades, or project details.",
      "For recruiting questions, emphasize aerospace engineering, AI/RAG exposure, spacecraft design, MATLAB/CATIA/Python/Java, leadership, and teamwork when relevant."
    ].join(" ");

    const input = `${instructions}\n\nRESUME AND PROJECT CONTEXT:\n${context}\n\nRECENT CHAT:\n${conversation}\n\nAnswer the visitor's latest question.`;

    const apiRes = await fetch("https://api.openai.com/v1/responses", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${apiKey}`
      },
      body: JSON.stringify({
        model,
        input,
        temperature: 0.35,
        max_output_tokens: 450
      })
    });

    const data = await apiRes.json();
    if (!apiRes.ok) {
      sendJson(res, apiRes.status, { error: data.error?.message || "OpenAI request failed." });
      return;
    }

    sendJson(res, 200, { answer: extractOutputText(data) || "I could not generate an answer." });
  } catch (error) {
    sendJson(res, 500, { error: error.message || "Chat request failed." });
  }
}

async function handleApiKey(req, res) {
  try {
    const body = JSON.parse(await readBody(req));
    const key = String(body.apiKey || "").trim();

    if (!key.startsWith("sk-")) {
      sendJson(res, 400, { error: "That does not look like an OpenAI API key." });
      return;
    }

    runtimeApiKey = key;
    sendJson(res, 200, { ok: true });
  } catch (error) {
    sendJson(res, 500, { error: error.message || "Could not set API key." });
  }
}

function serveStatic(req, res) {
  const url = new URL(req.url, `http://localhost:${port}`);
  let pathname = decodeURIComponent(url.pathname);
  if (pathname === "/") pathname = "/index.html";

  const filePath = path.normalize(path.join(root, pathname));
  if (!filePath.startsWith(root)) {
    res.writeHead(403);
    res.end("Forbidden");
    return;
  }

  fs.readFile(filePath, (error, content) => {
    if (error) {
      res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
      res.end("Not found");
      return;
    }

    res.writeHead(200, {
      "Content-Type": mimeTypes[path.extname(filePath).toLowerCase()] || "application/octet-stream"
    });
    res.end(content);
  });
}

const server = http.createServer((req, res) => {
  if (req.method === "POST" && req.url === "/api/chat") {
    handleChat(req, res);
    return;
  }

  if (req.method === "POST" && req.url === "/api/key") {
    handleApiKey(req, res);
    return;
  }

  if (req.method === "GET" || req.method === "HEAD") {
    serveStatic(req, res);
    return;
  }

  res.writeHead(405);
  res.end("Method not allowed");
});

server.listen(port, () => {
  console.log(`Arisha website running at http://localhost:${port}/`);
  console.log("Set OPENAI_API_KEY before starting this server to enable the chat widget.");
});
