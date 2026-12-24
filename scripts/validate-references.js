// Validation script for reference/catalog.json
// Ensures schema conformity, enum validity, local file existence, cross-module integrity,
// and two-tier bidirectional consistency with guide/src/knowledge.py & evidence_meta.py.
const crypto = require("crypto");
const fs = require("fs");
const path = require("path");

const rootDir = path.join(__dirname, "..");
const refDir = path.join(rootDir, "reference");
const catalogPath = path.join(refDir, "catalog.json");
const manifestPath = path.join(rootDir, ".build/site-manifest.json");
const incidentsPath = path.join(rootDir, "site/data/incidents.json");
const itemsPath = path.join(rootDir, "site/data/items.json");
const scenariosPath = path.join(rootDir, "site/data/default-scenarios.json");

const catalog = JSON.parse(fs.readFileSync(catalogPath, "utf8"));
const hasLegacyData =
  fs.existsSync(incidentsPath) && fs.existsSync(itemsPath) && fs.existsSync(scenariosPath);
const incidents = hasLegacyData ? JSON.parse(fs.readFileSync(incidentsPath, "utf8")) : [];
const items = hasLegacyData ? JSON.parse(fs.readFileSync(itemsPath, "utf8")) : [];
const scenariosData = hasLegacyData ? JSON.parse(fs.readFileSync(scenariosPath, "utf8")) : {};

const validIncidentIds = new Set(incidents.map((x) => x.id));
const validSkillIds = new Set(items.map((x) => x.id));
const validScenarioIds = new Set((scenariosData.scenarios || []).map((x) => x.id));

const validSourceTiers = new Set(["peer_reviewed", "think_tank", "preprint", "policy_standard"]);
const validGuideStatus = new Set(["cited", "archived", "out_of_scope"]);
const NON_RESEARCH_EXCEPTIONS = new Set(["bmj", "frontiers"]);
const validEras = new Set(["recent", "foundational"]);
const validModelOrigins = new Set(["overseas_only", "cn_only", "both_cn_overseas", "model_agnostic"]);
const validCnTransfer = new Set([
  "direct_cn_empirical",
  "high_mechanism_transfer",
  "conditional_transfer",
  "low_or_product_specific"
]);
const validSocioLegal = new Set([
  "cross_cultural_human_factors",
  "cn_law_distinct_or_stricter",
  "western_norm_caveat",
  "cn_native_context"
]);
const validVerificationStatus = new Set(["primary_verified", "metadata_verified", "official_page_verified"]);
const validLinkTypes = new Set(["builds", "challenges"]);

const errors = [];
const warnings = [];

// Load build-emitted .build/site-manifest.json and verify source fingerprint freshness
const validFieldGuideRefKeys = new Set();
const fieldGuideRefCats = {};
const validGuideUnits = new Set();
const validEntities = new Set();
if (!fs.existsSync(manifestPath)) {
  errors.push("Missing .build/site-manifest.json. Run `npm run build` first.");
} else {
  const manifest = JSON.parse(fs.readFileSync(manifestPath, "utf8"));
  const hash = crypto.createHash("sha256");
  const files = Array.isArray(manifest.source_files) ? [...manifest.source_files].sort() : [];
  for (const rel of files) {
    const abs = path.join(rootDir, rel);
    if (!fs.existsSync(abs)) {
      errors.push(`Manifest source file missing: ${rel}`);
      continue;
    }
    hash.update(Buffer.from(rel, "utf8"));
    hash.update(Buffer.from([0]));
    hash.update(fs.readFileSync(abs));
    hash.update(Buffer.from([0]));
  }
  const actualFingerprint = hash.digest("hex");
  if (!manifest.source_fingerprint || actualFingerprint !== manifest.source_fingerprint) {
    errors.push("Stale .build/site-manifest.json detected (source fingerprint mismatch). Run `npm run build` to refresh.");
  }
  Object.entries(manifest.refs || {}).forEach(([k, meta]) => {
    validFieldGuideRefKeys.add(k);
    fieldGuideRefCats[k] = meta.cat;
  });
  (manifest.units || []).forEach((u) => validGuideUnits.add(u));
  validGuideUnits.add("about");
  validGuideUnits.add("finish");
  (manifest.entities || []).forEach((e) => validEntities.add(e));
  if (validFieldGuideRefKeys.size === 0) {
    errors.push("Manifest refs table is empty in .build/site-manifest.json");
  }
}

// Top-level structure checks
["version", "updated_at", "themes", "studies", "links", "threads", "evidence_gaps"].forEach((key) => {
  if (!(key in catalog)) errors.push(`Missing top-level key: ${key}`);
});

if (!Array.isArray(catalog.themes) || catalog.themes.length !== 7) {
  errors.push(`Expected exactly 7 themes, got ${Array.isArray(catalog.themes) ? catalog.themes.length : "non-array"}`);
}

const validThemeIds = new Set((catalog.themes || []).map((t) => t.id));
(catalog.themes || []).forEach((t, idx) => {
  if (!t.id || !t.name_zh || !t.name_en) {
    errors.push(`[Theme #${idx + 1}] missing id, name_zh, or name_en`);
  }
});

const seenStudyIds = new Set();
const seenSlugs = new Set();
const mappedSiteKeys = new Set();

(catalog.studies || []).forEach((s, idx) => {
  const pfx = `[Study #${idx + 1} - ${s.id || "NO_ID"}]`;

  if (!s.id || !/^REF-\d{3}$/.test(s.id)) errors.push(`${pfx} invalid id format (expected REF-XXX)`);
  if (seenStudyIds.has(s.id)) errors.push(`${pfx} duplicate id: ${s.id}`);
  seenStudyIds.add(s.id);

  if (!s.slug) errors.push(`${pfx} missing slug`);
  if (seenSlugs.has(s.slug)) errors.push(`${pfx} duplicate slug: ${s.slug}`);
  seenSlugs.add(s.slug);

  [
    "short_zh",
    "short_en",
    "title",
    "authors",
    "published",
    "venue",
    "url",
    "finding_zh",
    "finding_en"
  ].forEach((f) => {
    if (!s[f] || String(s[f]).trim() === "") errors.push(`${pfx} missing required field: ${f}`);
  });

  if (typeof s.year !== "number" || s.year < 1950 || s.year > 2030) {
    errors.push(`${pfx} invalid year: ${s.year}`);
  }
  if (!validEras.has(s.era)) errors.push(`${pfx} invalid era: ${s.era}`);
  if (!validSourceTiers.has(s.source_tier)) errors.push(`${pfx} invalid source_tier: ${s.source_tier}`);
  if (typeof s.vendor_affiliated !== "boolean") errors.push(`${pfx} vendor_affiliated must be boolean`);

  if (!validThemeIds.has(s.primary_theme)) errors.push(`${pfx} invalid primary_theme: ${s.primary_theme}`);
  if (!Array.isArray(s.secondary_themes)) {
    errors.push(`${pfx} secondary_themes must be an array`);
  } else {
    s.secondary_themes.forEach((st) => {
      if (!validThemeIds.has(st)) errors.push(`${pfx} invalid secondary_theme: ${st}`);
      if (st === s.primary_theme) warnings.push(`${pfx} secondary_theme duplicates primary_theme: ${st}`);
    });
  }

  // Dual-axis applicability checks
  const ma = s.model_applicability || {};
  if (!validModelOrigins.has(ma.tested_models_origin)) {
    errors.push(`${pfx} invalid model_applicability.tested_models_origin: ${ma.tested_models_origin}`);
  }
  if (!Array.isArray(ma.tested_models_list)) {
    errors.push(`${pfx} model_applicability.tested_models_list must be an array`);
  }
  if (!validCnTransfer.has(ma.cn_model_transferability)) {
    errors.push(`${pfx} invalid model_applicability.cn_model_transferability: ${ma.cn_model_transferability}`);
  }
  if (!ma.rationale_zh || !ma.rationale_en) {
    errors.push(`${pfx} missing model_applicability rationale_zh/rationale_en`);
  }

  const sla = s.socio_legal_applicability || {};
  if (!sla.study_geography) errors.push(`${pfx} missing socio_legal_applicability.study_geography`);
  if (!validSocioLegal.has(sla.alignment)) {
    errors.push(`${pfx} invalid socio_legal_applicability.alignment: ${sla.alignment}`);
  }
  if (!sla.rationale_zh || !sla.rationale_en) {
    errors.push(`${pfx} missing socio_legal_applicability rationale_zh/rationale_en`);
  }

  // Cross-module project_links checks (only when legacy v2.5 site/data exists)
  if (hasLegacyData) {
    const pl = s.project_links || {};
    (pl.incidents || []).forEach((id) => {
      if (!validIncidentIds.has(id)) errors.push(`${pfx} unknown incident id in project_links: ${id}`);
    });
    (pl.skills || []).forEach((id) => {
      if (!validSkillIds.has(id)) errors.push(`${pfx} unknown skill id in project_links: ${id}`);
    });
    (pl.default_scenarios || []).forEach((id) => {
      if (!validScenarioIds.has(id)) errors.push(`${pfx} unknown scenario id in project_links: ${id}`);
    });
  }

  // Optional alt_ids (preprint -> published DOI / alternate identifier mapping)
  if ("alt_ids" in s) {
    if (!Array.isArray(s.alt_ids) || !s.alt_ids.every((id) => typeof id === "string" && id.trim() !== "")) {
      errors.push(`${pfx} alt_ids must be an array of non-empty strings`);
    } else if (new Set(s.alt_ids).size !== s.alt_ids.length) {
      errors.push(`${pfx} alt_ids contains duplicate entries`);
    }
  }

  // guide_integration checks (guide/src + guide/content alignment)
  const gi = s.guide_integration;
  if (!gi || typeof gi !== "object") {
    errors.push(`${pfx} missing required guide_integration object`);
  } else {
    if (!validGuideStatus.has(gi.status)) {
      errors.push(`${pfx} invalid guide_integration.status: ${gi.status}`);
    }
    if (!Array.isArray(gi.site_keys) || !gi.site_keys.every((k) => typeof k === "string")) {
      errors.push(`${pfx} guide_integration.site_keys must be an array of strings`);
    }
    if (!Array.isArray(gi.guide_units) || !gi.guide_units.every((u) => typeof u === "string")) {
      errors.push(`${pfx} guide_integration.guide_units must be an array of strings`);
    }
    const hasCitedEntities = "cited_entities" in gi;
    if (hasCitedEntities && (!Array.isArray(gi.cited_entities) || !gi.cited_entities.every((e) => typeof e === "string" && /^[a-z0-9_-]+:[a-z0-9_-]+$/.test(e)))) {
      errors.push(`${pfx} guide_integration.cited_entities must be an array of 'type:id' strings`);
    }
    const citedEntities = Array.isArray(gi.cited_entities) ? gi.cited_entities : [];
    if (Array.isArray(gi.site_keys) && Array.isArray(gi.guide_units)) {
      if (gi.status === "cited") {
        if (gi.site_keys.length < 1) errors.push(`${pfx} cited study must have at least 1 entry in guide_integration.site_keys`);
        if (gi.guide_units.length + citedEntities.length < 1) {
          errors.push(`${pfx} cited study must have at least 1 entry in guide_integration.guide_units or guide_integration.cited_entities`);
        }
        gi.site_keys.forEach((k) => {
          if (!validFieldGuideRefKeys.has(k)) {
            errors.push(`${pfx} unknown site_key in guide_integration.site_keys: ${k}`);
          } else {
            mappedSiteKeys.add(k);
          }
        });
        if (validGuideUnits.size > 0) {
          gi.guide_units.forEach((u) => {
            if (!validGuideUnits.has(u)) {
              errors.push(`${pfx} unknown unit in guide_integration.guide_units: ${u}`);
            }
          });
        }
        if (validEntities.size > 0) {
          citedEntities.forEach((e) => {
            if (!validEntities.has(e)) {
              errors.push(`${pfx} unknown entity in guide_integration.cited_entities: ${e}`);
            }
          });
        }
      } else if (gi.site_keys.length !== 0) {
        errors.push(`${pfx} non-cited study (${gi.status}) must have empty guide_integration.site_keys`);
      }
    }
  }

  // Local file checks
  if (s.pdf_local) {
    const p = path.join(refDir, s.pdf_local);
    if (!fs.existsSync(p)) errors.push(`${pfx} pdf_local does not exist: ${s.pdf_local}`);
  }
  if (s.note_local) {
    const p = path.join(refDir, s.note_local);
    if (!fs.existsSync(p)) errors.push(`${pfx} note_local does not exist: ${s.note_local}`);
  }

  // Verification metadata checks
  const ver = s.verification || {};
  if (!validVerificationStatus.has(ver.status)) {
    errors.push(`${pfx} invalid verification.status: ${ver.status}`);
  }
  if (!ver.scope_read || !ver.verified_date) {
    errors.push(`${pfx} missing verification.scope_read or verified_date`);
  }
});

// Links integrity
(catalog.links || []).forEach((lnk, idx) => {
  const pfx = `[Link #${idx + 1}]`;
  if (!seenStudyIds.has(lnk.from)) errors.push(`${pfx} unknown 'from' id: ${lnk.from}`);
  if (!seenStudyIds.has(lnk.to)) errors.push(`${pfx} unknown 'to' id: ${lnk.to}`);
  if (lnk.from === lnk.to) errors.push(`${pfx} self-loop on ${lnk.from}`);
  if (!validLinkTypes.has(lnk.type)) errors.push(`${pfx} invalid type: ${lnk.type}`);
  if (!lnk.note_zh || !lnk.note_en) errors.push(`${pfx} missing note_zh/note_en`);
});

// Threads integrity
(catalog.threads || []).forEach((th, idx) => {
  const pfx = `[Thread #${idx + 1} - ${th.id || "NO_ID"}]`;
  if (!th.id || !th.title_zh || !th.title_en || !th.takeaway_zh || !th.takeaway_en) {
    errors.push(`${pfx} missing required thread fields`);
  }
  if (!Array.isArray(th.studies) || th.studies.length === 0) {
    errors.push(`${pfx} studies must be a non-empty array`);
  } else {
    th.studies.forEach((id) => {
      if (!seenStudyIds.has(id)) errors.push(`${pfx} unknown study id: ${id}`);
    });
  }
});

// Evidence gaps integrity
(catalog.evidence_gaps || []).forEach((eg, idx) => {
  const pfx = `[Gap #${idx + 1} - ${eg.id || "NO_ID"}]`;
  if (!eg.id || !eg.title_zh || !eg.title_en || !eg.detail_zh || !eg.detail_en) {
    errors.push(`${pfx} missing required evidence_gap fields`);
  }
});

// Two-tier reverse coverage check: all cited peer/preprint/law refs in guide/src must exist in catalog.json
Object.entries(fieldGuideRefCats).forEach(([k, cat]) => {
  if ((cat === "peer" || cat === "preprint" || cat === "law") && !NON_RESEARCH_EXCEPTIONS.has(k) && !mappedSiteKeys.has(k)) {
    errors.push(`Uncataloged field-guide ${cat} ref missing from reference/catalog.json: ${k}`);
  }
});

// Summary statistics
const countBy = (arr, fn) =>
  arr.reduce((acc, item) => {
    const k = fn(item);
    acc[k] = (acc[k] || 0) + 1;
    return acc;
  }, {});

console.log("=== Reference Catalog Validation ===");
console.log(`Studies: ${(catalog.studies || []).length} | Links: ${(catalog.links || []).length} | Threads: ${(catalog.threads || []).length} | Gaps: ${(catalog.evidence_gaps || []).length}`);
console.log("By source_tier:", countBy(catalog.studies || [], (s) => s.source_tier));
console.log("By era:", countBy(catalog.studies || [], (s) => s.era));
console.log("By primary_theme:", countBy(catalog.studies || [], (s) => s.primary_theme));
console.log("By CN transferability:", countBy(catalog.studies || [], (s) => s.model_applicability.cn_model_transferability));
console.log("By socio_legal alignment:", countBy(catalog.studies || [], (s) => s.socio_legal_applicability.alignment));
console.log("By guide_integration.status:", countBy(catalog.studies || [], (s) => (s.guide_integration || {}).status));
console.log("Vendor-affiliated:", (catalog.studies || []).filter((s) => s.vendor_affiliated).length);

if (warnings.length > 0) {
  console.warn("\nWarnings:");
  warnings.forEach((w) => console.warn("  WARN:", w));
}

if (errors.length > 0) {
  console.error("\nValidation FAILED with errors:");
  errors.forEach((e) => console.error("  ERR:", e));
  process.exit(1);
}

console.log("\nALL CHECKS PASSED (0 errors).");
