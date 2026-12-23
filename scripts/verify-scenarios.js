#!/usr/bin/env node
/**
 * Verification Quality Gate: Validates Default Visibility Scenario Datasets.
 * Checks site/data/default-scenarios.json (and default-scenarios.en.json if present)
 * for enum validity, redline rules, and 100% referential integrity against items.json & incidents.json.
 */
const fs = require('fs');
const path = require('path');

const rootDir = path.join(__dirname, '..');
const items = JSON.parse(fs.readFileSync(path.join(rootDir, 'site/data/items.json'), 'utf-8'));
const incidents = JSON.parse(fs.readFileSync(path.join(rootDir, 'site/data/incidents.json'), 'utf-8'));

const validSkillIds = new Set(items.map((it) => it.id));
const validIncidentIds = new Set(incidents.map((inc) => inc.id));
const validModes = new Set(['speedbump', 'hybrid', 'redline']);

const targetFiles = ['site/data/default-scenarios.json'];
if (fs.existsSync(path.join(rootDir, 'site/data/default-scenarios.en.json'))) {
  targetFiles.push('site/data/default-scenarios.en.json');
}

let errors = 0;

for (const relFile of targetFiles) {
  const fullPath = path.join(rootDir, relFile);
  const data = JSON.parse(fs.readFileSync(fullPath, 'utf-8'));
  const scenarios = data.scenarios || [];

  if (!Array.isArray(scenarios) || scenarios.length === 0) {
    console.error(`❌ [${relFile}] scenarios array missing or empty`);
    errors++;
    continue;
  }

  const seenIds = new Set();
  for (const sc of scenarios) {
    if (!sc.id || seenIds.has(sc.id)) {
      console.error(`❌ [${relFile}] Missing or duplicate scenario id: ${sc.id}`);
      errors++;
    }
    seenIds.add(sc.id);

    if (!validModes.has(sc.defense_mode)) {
      console.error(`❌ [${relFile}:${sc.id}] Invalid defense_mode '${sc.defense_mode}'`);
      errors++;
    }

    if (sc.defense_mode === 'redline') {
      if (Array.isArray(sc.skill_groups) && sc.skill_groups.length > 0) {
        console.error(`❌ [${relFile}:${sc.id}] redline scenario must have empty skill_groups`);
        errors++;
      }
      if (!Array.isArray(sc.redline_rules) || sc.redline_rules.length === 0) {
        console.error(`❌ [${relFile}:${sc.id}] redline scenario must define redline_rules`);
        errors++;
      }
    }

    for (const drift of sc.drifts || []) {
      for (const iid of drift.incident_ids || []) {
        if (!validIncidentIds.has(iid)) {
          console.error(`❌ [${relFile}:${sc.id}] Unknown incident_id '${iid}'`);
          errors++;
        }
      }
    }

    for (const grp of sc.skill_groups || []) {
      for (const sid of grp.skill_ids || []) {
        if (!validSkillIds.has(sid)) {
          console.error(`❌ [${relFile}:${sc.id}] Unknown skill_id '${sid}'`);
          errors++;
        }
      }
    }
  }
  console.log(`✅ Verified ${scenarios.length} scenarios in ${relFile}`);
}

if (errors > 0) {
  console.error(`\n💥 Scenario verification failed with ${errors} error(s)!`);
  process.exit(1);
}
