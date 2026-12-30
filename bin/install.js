#!/usr/bin/env node
"use strict";

const fs = require("node:fs");
const path = require("node:path");

const target = process.argv[2];
if (process.argv.length > 3 || (target !== undefined && target !== "claude" && target !== "codex")) {
  console.error("Usage: npx @thanhnguyxn/agent-method-kit [claude|codex]");
  process.exit(1);
}

const destinationRoot = path.join(
  process.cwd(),
  target === "codex" ? ".agents/skills" : ".claude/skills"
);
const sourceRoot = path.join(__dirname, "..", "skills");
const skills = fs
  .readdirSync(sourceRoot, { withFileTypes: true })
  .filter((entry) => entry.isDirectory())
  .map((entry) => entry.name)
  .sort();

fs.mkdirSync(destinationRoot, { recursive: true });
for (const skill of skills) {
  const destination = path.join(destinationRoot, skill);
  fs.rmSync(destination, { recursive: true, force: true });
  fs.cpSync(path.join(sourceRoot, skill), destination, { recursive: true });
  console.log(`Installed ${skill} -> ${path.relative(process.cwd(), destination)}`);
}
console.log(`Installed ${skills.length} skills.`);
