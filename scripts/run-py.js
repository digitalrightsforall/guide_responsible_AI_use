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
const IMPORT_CHECK = "import yaml, jinja2, markdown";

function run(cmd, args, opts = {}) {
  const res = spawnSync(cmd, args, { stdio: "inherit", cwd: rootDir, ...opts });
  if (res.error) {
    throw res.error;
  }
  return res.status ?? 1;
}

function commandExists(cmd) {
  const res = spawnSync(cmd, ["--version"], { stdio: "ignore" });
  return !res.error && res.status === 0;
}

function canImportDeps(pyExec) {
  if (!fs.existsSync(pyExec) && pyExec.includes(path.sep)) return false;
  const res = spawnSync(pyExec, ["-c", IMPORT_CHECK], { stdio: "ignore", cwd: rootDir });
  return !res.error && res.status === 0;
}

function getSystemPython() {
  for (const candidate of isWin ? ["python", "python3"] : ["python3", "python"]) {
    if (commandExists(candidate)) return candidate;
  }
  throw new Error("python3 executable not found on PATH");
}

function installWithUv(reqHash) {
  console.warn("Falling back to `uv` for Python environment setup...");
  if (!fs.existsSync(venvPy)) {
    const uvVenvStatus = run("uv", ["venv", venvDir]);
    if (uvVenvStatus !== 0) return false;
  }
  const uvInstallStatus = run("uv", ["pip", "install", "--python", venvPy, "-r", reqPath]);
  if (uvInstallStatus !== 0) return false;
  if (!canImportDeps(venvPy)) return false;
  fs.writeFileSync(hashFile, reqHash + "\n", "utf8");
  return true;
}

function installWithSystemPip(sysPy) {
  console.warn("Falling back to `pip install --user -r requirements.txt`...");
  let status = run(sysPy, ["-m", "pip", "install", "--user", "--quiet", "-r", reqPath]);
  if (status === 0 && canImportDeps(sysPy)) return true;

  console.warn("Retrying system pip install with `--break-system-packages` (PEP 668 container)...");
  status = run(sysPy, ["-m", "pip", "install", "--user", "--break-system-packages", "--quiet", "-r", reqPath]);
  if (status === 0 && canImportDeps(sysPy)) return true;

  status = run(sysPy, ["-m", "pip", "install", "--break-system-packages", "--quiet", "-r", reqPath]);
  return status === 0 && canImportDeps(sysPy);
}

function setupVenv() {
  if (!fs.existsSync(reqPath)) {
    throw new Error(`Missing requirements.txt at ${reqPath}`);
  }
  const reqHash = crypto.createHash("sha256").update(fs.readFileSync(reqPath)).digest("hex");
  const currentHash = fs.existsSync(hashFile) ? fs.readFileSync(hashFile, "utf8").trim() : "";

  if (fs.existsSync(venvPy) && currentHash === reqHash && canImportDeps(venvPy)) {
    return;
  }

  const sysPy = getSystemPython();

  // Primary path: stdlib venv + pip
  let venvReady = fs.existsSync(venvPy);
  if (!venvReady) {
    venvReady = run(sysPy, ["-m", "venv", venvDir]) === 0 && fs.existsSync(venvPy);
  }
  if (venvReady) {
    const installStatus = run(venvPy, ["-m", "pip", "install", "--quiet", "-r", reqPath]);
    if (installStatus === 0 && canImportDeps(venvPy)) {
      fs.writeFileSync(hashFile, reqHash + "\n", "utf8");
      return;
    }
  }

  // Fallback 1: uv (available on Vercel AL2023 build containers)
  if (commandExists("uv") && installWithUv(reqHash)) {
    return;
  }

  // Fallback 2: system pip (--user, then --break-system-packages for PEP 668)
  if (installWithSystemPip(sysPy)) {
    return;
  }

  process.exit(1);
}

const args = process.argv.slice(2);
if (args[0] === "--setup") {
  setupVenv();
  const py = fs.existsSync(venvPy) && canImportDeps(venvPy) ? venvPy : getSystemPython();
  const verifyStatus = run(py, [
    "-c",
    "import yaml, jinja2, markdown; print('Python deps ready:', yaml.__version__, jinja2.__version__, markdown.__version__)",
  ]);
  process.exit(verifyStatus);
}

if (args.length === 0) {
  console.error("Usage: node scripts/run-py.js [--setup | <script.py> [args...]]");
  process.exit(1);
}

const pyExec = fs.existsSync(venvPy) && canImportDeps(venvPy) ? venvPy : getSystemPython();
const exitCode = run(pyExec, ["-B", ...args]);
process.exit(exitCode);
