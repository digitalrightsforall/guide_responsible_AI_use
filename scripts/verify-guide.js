#!/usr/bin/env node
/**
 * Verification Quality Gate: Validates Markdown Guide Files, Embedded Component References & Encoding Hygiene.
 *
 * Checks:
 * 1. Completeness: metadata.json and all 12 chapter Markdown files exist.
 * 2. Referential Integrity: Extracts ALL skill & incident references via:
 *    - makePill('id'...), renderSkillCard('id'...), { id: 'id' }, [skill:id]
 *    - makeIncidentPill('id'...), [incident:id]
 *    and verifies 100% exist in site/data/items.json & site/data/incidents.json.
 * 3. Non-Zero Assertion: Fails if zero references are matched (prevents silent "false green").
 * 4. Encoding Hygiene: Fails if any U+FFFD replacement character (\uFFFD) appears in chapters or formal site/*.html.
 */

const fs = require('fs');
const path = require('path');

const rootDir = path.join(__dirname, '..');
const itemsPath = path.join(rootDir, 'site/data/items.json');
const incidentsPath = path.join(rootDir, 'site/data/incidents.json');
const guideDir = path.join(rootDir, 'content/guide');
const siteDir = path.join(rootDir, 'site');

console.log('🔍 Validating Guide Content, References & Encoding Hygiene...');

const items = JSON.parse(fs.readFileSync(itemsPath, 'utf-8'));
const incidents = JSON.parse(fs.readFileSync(incidentsPath, 'utf-8'));

const validSkillIds = new Set(items.map((it) => it.id));
const validIncidentIds = new Set(incidents.map((inc) => inc.id));

let errors = 0;
let totalSkillRefs = 0;
let totalIncidentRefs = 0;

// 1. Verify metadata
const metaFile = path.join(guideDir, 'metadata.json');
if (!fs.existsSync(metaFile)) {
  console.error('❌ Missing content/guide/metadata.json');
  errors++;
} else {
  const meta = JSON.parse(fs.readFileSync(metaFile, 'utf-8'));
  ['zh', 'en'].forEach((lang) => {
    if (!meta[lang] || !meta[lang].pageTitle || !meta[lang].heroTitle) {
      console.error(`❌ Incomplete metadata for language: ${lang}`);
      errors++;
    }
  });
}

// 2. Verify all chapter files, token references & encoding
['zh', 'en'].forEach((lang) => {
  for (let i = 1; i <= 6; i++) {
    const filename = `chapter-${i}.md`;
    const filePath = path.join(guideDir, lang, filename);

    if (!fs.existsSync(filePath)) {
      console.error(`❌ Missing file: ${path.relative(rootDir, filePath)}`);
      errors++;
      continue;
    }

    const content = fs.readFileSync(filePath, 'utf-8');

    if (content.includes('\uFFFD')) {
      console.error(`❌ [${lang.toUpperCase()}/${filename}] Found U+FFFD replacement character(s)!`);
      errors++;
    }

    const skillPatterns = [
      /\[skill:([\w-]+)\]/g,
      /makePill\(\s*['"]([a-z0-9-]+)['"]/g,
      /renderSkillCard\(\s*['"]([a-z0-9-]+)['"]/g,
      /\bid\s*:\s*['"]([a-z0-9-]+)['"]/g
    ];

    for (const pat of skillPatterns) {
      for (const m of content.matchAll(pat)) {
        const skillId = m[1];
        totalSkillRefs++;
        if (!validSkillIds.has(skillId)) {
          console.error(`❌ [${lang.toUpperCase()}/${filename}] Unknown skill ID: "${skillId}"`);
          errors++;
        }
      }
    }

    const incidentPatterns = [
      /\[incident:([\w-]+)\]/g,
      /makeIncidentPill\(\s*['"]([a-z0-9-]+)['"]/g
    ];

    for (const pat of incidentPatterns) {
      for (const m of content.matchAll(pat)) {
        const incidentId = m[1];
        totalIncidentRefs++;
        if (!validIncidentIds.has(incidentId)) {
          console.error(`❌ [${lang.toUpperCase()}/${filename}] Unknown incident ID: "${incidentId}"`);
          errors++;
        }
      }
    }
  }
});

// 3. Check formal site/*.html for U+FFFD replacement chars
for (const entry of fs.readdirSync(siteDir)) {
  if (!entry.endsWith('.html')) continue;
  const fullHtml = path.join(siteDir, entry);
  const text = fs.readFileSync(fullHtml, 'utf-8');
  if (text.includes('\uFFFD')) {
    console.error(`❌ [site/${entry}] Found U+FFFD replacement character(s)!`);
    errors++;
  }
}

if (totalSkillRefs === 0 || totalIncidentRefs === 0) {
  console.error(`❌ Reference extraction returned zero matches (skills=${totalSkillRefs}, incidents=${totalIncidentRefs}) — check parser patterns!`);
  errors++;
}

if (errors > 0) {
  console.error(`\n💥 Guide Verification failed with ${errors} error(s)!`);
  process.exit(1);
} else {
  console.log(`✅ Guide Verification passed! Checked ${totalSkillRefs} skill refs & ${totalIncidentRefs} incident refs across 12 chapters (0 U+FFFD).\n`);
}
