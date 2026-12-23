#!/usr/bin/env node
/**
 * Per-file JavaScript syntax check across site/js/*.js and scripts/*.js.
 * Fixes `node -c a.js b.js` only checking the first file argument.
 */
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const rootDir = path.join(__dirname, '..');
const targetDirs = ['site/js', 'scripts'];

const jsFiles = [];
for (const dir of targetDirs) {
  const fullDir = path.join(rootDir, dir);
  if (!fs.existsSync(fullDir)) continue;
  for (const entry of fs.readdirSync(fullDir).sort()) {
    if (entry.endsWith('.js')) {
      jsFiles.push(path.join(dir, entry));
    }
  }
}

if (jsFiles.length === 0) {
  console.error('❌ No JS files found to syntax-check.');
  process.exit(1);
}

let errors = 0;
for (const relPath of jsFiles) {
  const fullPath = path.join(rootDir, relPath);
  try {
    execFileSync(process.execPath, ['--check', fullPath], { stdio: 'pipe' });
  } catch (err) {
    errors++;
    console.error(`❌ Syntax error in ${relPath}:`);
    if (err.stderr) console.error(err.stderr.toString());
  }
}

if (errors > 0) {
  console.error(`\n💥 Syntax check failed on ${errors} of ${jsFiles.length} JS file(s).`);
  process.exit(1);
}

console.log(`✅ Syntax check passed for all ${jsFiles.length} JS files (site/js + scripts).`);
