#!/usr/bin/env node
"use strict";

const crypto = require("crypto");
const { spawnSync } = require("child_process");
const fs = require("fs");
const path = require("path");

const rootDir = path.join(__dirname, "..");
const reqPath = path.join(rootDir, "requirements.txt");
const venvDir = path.join(rootDir, ".venv");
const isWin = process.platform === "win32";
const venvPy = path.join(venvDir, isWin ? "Scripts" : "bin", isWin ? "python.exe" : "python3");
const hashFile = path.join(venvDir, ".req-hash");

function run(cmd, args, opts = {}) {
  const res = spawnSync(cmd, args, { stdio: "inherit", cwd: rootDir, ...opts });
  if (res.error) {
    throw res.error;
  }
  return res.status ?? 1;
}

function getSystemPython() {
  for (const candidate of isWin ? ["python", "python3"] : ["python3", "python"]) {
    const res = spawnSync(candidate, ["--version"], { stdio: "ignore" });
    if (res.status === 0) return candidate;
  }
  throw new Error("python3 executable not found on PATH");
}

function setupVenv() {
  if (!fs.existsSync(reqPath)) {
    throw new Error(`Missing requirements.txt at ${reqPath}`);
  }
  const reqHash = crypto.createHash("sha256").update(fs.readFileSync(reqPath)).digest("hex");
  const currentHash = fs.existsSync(hashFile) ? fs.readFileSync(hashFile, "utf8").trim() : "";

  if (fs.existsSync(venvPy) && currentHash === reqHash) {
    return;
  }

  const sysPy = getSystemPython();
  if (!fs.existsSync(venvPy)) {
    const venvStatus = run(sysPy, ["-m", "venv", venvDir]);
    if (venvStatus !== 0) {
      console.warn("python3 -m venv failed; falling back to `pip install --user -r requirements.txt`");
      const pipStatus = run(sysPy, ["-m", "pip", "install", "--user", "-r", reqPath]);
      if (pipStatus !== 0) process.exit(pipStatus);
      return;
    }
  }

  const installStatus = run(venvPy, ["-m", "pip", "install", "--quiet", "-r", reqPath]);
  if (installStatus !== 0) process.exit(installStatus);
  fs.writeFileSync(hashFile, reqHash + "\n", "utf8");
}

const args = process.argv.slice(2);
if (args[0] === "--setup") {
  setupVenv();
  const py = fs.existsSync(venvPy) ? venvPy : getSystemPython();
  const verifyStatus = run(py, ["-c", "import yaml, jinja2, markdown; print('Python deps ready:', yaml.__version__, jinja2.__version__, markdown.__version__)"]);
  process.exit(verifyStatus);
}

if (args.length === 0) {
  console.error("Usage: node scripts/run-py.js [--setup | <script.py> [args...]]");
  process.exit(1);
}

const pyExec = fs.existsSync(venvPy) ? venvPy : getSystemPython();
const exitCode = run(pyExec, ["-B", ...args]);
process.exit(exitCode);
